#!/usr/bin/env python3
"""
gedcom_to_frontmatter_one.py

Generate your YAML front matter block (people page) for ONE person from a GEDCOM file.

Key behaviors requested:
- One person at a time (--xref or --name).
- id format: prefer call_surname_YYYY, else firstgiven_surname_YYYY. (Never uses YYYY-MM-DD in id.)
- Child names in a family: daughters inherit family surname from father (HUSB) of that family
  (i.e., do NOT show married surname for daughters in the children list).
- Children are ordered by date of birth (oldest -> youngest).
- Dates:
    * If GEDCOM gives a full date (e.g. "24 JUN 1633") -> "1633-06-24"
    * If GEDCOM gives month+year (e.g. "JUN 1633") -> "1633-06"
    * If GEDCOM gives only year (e.g. "1633") -> "1633"
    * If not parseable, keep original string.
  (No fake "YYYY-01-01" defaults.)
- Outputs YAML front matter only.

Usage:
  python3 gedcom_to_frontmatter_one.py export.ged --xref "@I3560@"
  python3 gedcom_to_frontmatter_one.py export.ged --name "Adrianus Johannes Springorum" --out out.md
"""

from __future__ import annotations

import argparse
import re
import unicodedata
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


# -----------------------------
# Models
# -----------------------------

@dataclass
class Event:
    date_raw: str = ""
    place: str = ""

@dataclass
class Indi:
    xref: str
    name_raw: str = ""
    givn: str = ""
    surn: str = ""
    nick: str = ""      # call name
    sex: str = ""       # M/F
    occu: List[str] = field(default_factory=list)

    birt: Event = field(default_factory=Event)
    deat: Event = field(default_factory=Event)

    famc: List[str] = field(default_factory=list)  # family where child
    fams: List[str] = field(default_factory=list)  # families where spouse/parent

@dataclass
class Fam:
    xref: str
    husb: Optional[str] = None
    wife: Optional[str] = None
    chil: List[str] = field(default_factory=list)


# -----------------------------
# Helpers
# -----------------------------

MONTHS = {
    "JAN": "01", "FEB": "02", "MAR": "03", "APR": "04", "MAY": "05", "JUN": "06",
    "JUL": "07", "AUG": "08", "SEP": "09", "OCT": "10", "NOV": "11", "DEC": "12",
}

NAME_SLASH_RE = re.compile(r"^(.*?)\s*/([^/]+)/\s*(.*)$")  # Given /Surname/ Suffix


def norm_spaces(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip())


def parse_name_parts(name_raw: str) -> Tuple[str, str, str]:
    """
    Return (given, surname, suffix) from GEDCOM NAME:
      'Johann Bernhard /Springorum/ III' -> ('Johann Bernhard', 'Springorum', 'III')
    """
    s = norm_spaces(name_raw)
    m = NAME_SLASH_RE.match(s)
    if m:
        return norm_spaces(m.group(1)), norm_spaces(m.group(2)), norm_spaces(m.group(3))
    cleaned = norm_spaces(s.replace("/", " "))
    return cleaned, "", ""


def indi_given(indi: Indi) -> str:
    given, _surname, _suffix = parse_name_parts(indi.name_raw)
    return norm_spaces(indi.givn) if indi.givn else norm_spaces(given)


def indi_surname(indi: Indi) -> str:
    _given, surname, _suffix = parse_name_parts(indi.name_raw)
    return norm_spaces(indi.surn) if indi.surn else norm_spaces(surname)


def indi_suffix(indi: Indi) -> str:
    _given, _surname, suffix = parse_name_parts(indi.name_raw)
    return norm_spaces(suffix)


def display_name(indi: Indi) -> str:
    given = indi_given(indi)
    surname = indi_surname(indi)
    suffix = indi_suffix(indi)
    out = " ".join([p for p in [given, surname, suffix] if p])
    return norm_spaces(out) if out else indi.xref


def sex_to_word(sex: str) -> str:
    s = (sex or "").strip().upper()
    if s == "M":
        return "male"
    if s == "F":
        return "female"
    return "unknown"


def strip_accents(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def slugify(s: str) -> str:
    s = strip_accents(s).lower()
    s = re.sub(r"[’']", "", s)
    s = re.sub(r"[^a-z0-9]+", "_", s)
    s = re.sub(r"_+", "_", s).strip("_")
    return s or "unknown"


def year_from_date(date_raw: str) -> Optional[str]:
    m = re.search(r"\b(\d{4})\b", date_raw or "")
    return m.group(1) if m else None


def normalize_for_date_parse(date_raw: str) -> str:
    """
    Normalize GEDCOM DATE for parsing:
    - uppercase
    - strip qualifiers (ABT/BEF/AFT/...)
    - if 'BET ... AND ...' take first part
    """
    raw = norm_spaces(date_raw)
    if not raw:
        return ""
    s = raw.upper()

    for prefix in ["ABT ", "ABOUT ", "BEF ", "BEFORE ", "AFT ", "AFTER ", "CAL ", "CALC ", "EST ", "CIRCA ", "CA. "]:
        if s.startswith(prefix):
            s = s[len(prefix):].strip()
            break

    if s.startswith("BET "):
        s = s[4:].split(" AND ")[0].strip()

    return s


def gedcom_date_to_iso_like(date_raw: str) -> str:
    """
    Convert GEDCOM DATE to ISO-like string WITHOUT inventing day/month:
      - '5 DEC 1854' -> '1854-12-05'
      - 'DEC 1854'   -> '1854-12'
      - '1854'       -> '1854'
    If not parseable, return original (trimmed).
    """
    raw = norm_spaces(date_raw)
    if not raw:
        return ""

    s = normalize_for_date_parse(raw)
    if not s:
        return ""

    tokens = re.split(r"\s+", s)

    # DD MMM YYYY
    if len(tokens) >= 3 and tokens[0].isdigit() and tokens[1][:3] in MONTHS and tokens[2].isdigit():
        dd = int(tokens[0])
        mm = MONTHS[tokens[1][:3]]
        yy = tokens[2]
        return f"{yy}-{mm}-{dd:02d}"

    # MMM YYYY
    if len(tokens) >= 2 and tokens[0][:3] in MONTHS and tokens[1].isdigit():
        mm = MONTHS[tokens[0][:3]]
        yy = tokens[1]
        return f"{yy}-{mm}"

    # YYYY (only)
    y = year_from_date(s)
    if y:
        return y

    return raw


def birth_sort_key(indi: Indi) -> Tuple[int, int, int]:
    """
    Sort siblings by birth date (oldest first).
    Unknown dates go to the bottom.
    We DO interpret missing month/day as 1 for sorting only (not for output).
    """
    s = normalize_for_date_parse(indi.birt.date_raw)
    if not s:
        return (9999, 12, 31)

    tokens = re.split(r"\s+", s)

    # DD MMM YYYY
    if len(tokens) >= 3 and tokens[0].isdigit() and tokens[1][:3] in MONTHS and tokens[2].isdigit():
        return (int(tokens[2]), int(MONTHS[tokens[1][:3]]), int(tokens[0]))

    # MMM YYYY
    if len(tokens) >= 2 and tokens[0][:3] in MONTHS and tokens[1].isdigit():
        return (int(tokens[1]), int(MONTHS[tokens[0][:3]]), 1)

    # YYYY
    y = year_from_date(s)
    if y:
        return (int(y), 1, 1)

    return (9999, 12, 31)


def child_display_name_in_family(child: Indi, family_surname: str) -> str:
    """
    For daughters in this family: force surname = father's/family surname
    (so we don't print married surname).
    """
    if sex_to_word(child.sex) == "female" and family_surname:
        given = indi_given(child)
        suffix = indi_suffix(child)
        out = " ".join([p for p in [given, family_surname, suffix] if p])
        return norm_spaces(out)
    return display_name(child)


def yaml_quote(s: str) -> str:
    s = s or ""
    s = s.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{s}"'


def preferred_call(indi: Indi) -> str:
    if indi.nick:
        return norm_spaces(indi.nick)
    first = (indi_given(indi).split(" ", 1)[0] if indi_given(indi) else "")
    return norm_spaces(first)


def build_id(indi: Indi) -> str:
    """
    id = call_surname_YYYY preferred, else firstgiven_surname_YYYY
    """
    surname = indi_surname(indi) or "unknown"
    surname_slug = slugify(surname)

    call = preferred_call(indi)
    call_slug = slugify(call)
    y = year_from_date(indi.birt.date_raw) or "unknown"

    if call_slug and call_slug != "unknown":
        return f"{call_slug}_{surname_slug}_{y}"

    first = slugify((indi_given(indi).split(" ", 1)[0] if indi_given(indi) else "unknown"))
    return f"{first}_{surname_slug}_{y}"


# -----------------------------
# GEDCOM parsing
# -----------------------------

def parse_gedcom(path: str) -> Tuple[Dict[str, Indi], Dict[str, Fam]]:
    individuals: Dict[str, Indi] = {}
    families: Dict[str, Fam] = {}

    current_type: Optional[str] = None
    current_xref: Optional[str] = None

    in_birt = False
    birt_level: Optional[int] = None
    in_deat = False
    deat_level: Optional[int] = None

    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for rawline in f:
            line = rawline.rstrip("\n\r")
            if not line.strip():
                continue

            parts = line.split(" ", 2)
            if len(parts) < 2:
                continue

            try:
                level = int(parts[0])
            except ValueError:
                continue

            if level == 0:
                current_type = None
                current_xref = None
                in_birt = False
                birt_level = None
                in_deat = False
                deat_level = None

                if len(parts) == 3 and parts[1].startswith("@") and parts[1].endswith("@"):
                    xref = parts[1]
                    tag = parts[2].strip()
                    if tag == "INDI":
                        current_type = "INDI"
                        current_xref = xref
                        individuals.setdefault(xref, Indi(xref=xref))
                    elif tag == "FAM":
                        current_type = "FAM"
                        current_xref = xref
                        families.setdefault(xref, Fam(xref=xref))
                continue

            if current_type is None or current_xref is None:
                continue

            tag = parts[1].strip()
            value = parts[2].strip() if len(parts) == 3 else ""

            if current_type == "INDI":
                indi = individuals[current_xref]

                # leaving event subtree?
                if in_birt and birt_level is not None and level <= birt_level:
                    in_birt = False
                    birt_level = None
                if in_deat and deat_level is not None and level <= deat_level:
                    in_deat = False
                    deat_level = None

                if tag == "NAME":
                    indi.name_raw = value
                elif tag == "GIVN":
                    indi.givn = value
                elif tag == "SURN":
                    indi.surn = value
                elif tag == "NICK":
                    indi.nick = value
                elif tag == "SEX":
                    indi.sex = value
                elif tag == "OCCU" and value:
                    indi.occu.append(value)
                elif tag == "FAMC" and value:
                    indi.famc.append(value)
                elif tag == "FAMS" and value:
                    indi.fams.append(value)

                elif tag == "BIRT":
                    in_birt = True
                    birt_level = level
                elif tag == "DATE" and in_birt:
                    if value and not indi.birt.date_raw:
                        indi.birt.date_raw = value
                elif tag == "PLAC" and in_birt:
                    if value and not indi.birt.place:
                        indi.birt.place = value

                elif tag == "DEAT":
                    in_deat = True
                    deat_level = level
                elif tag == "DATE" and in_deat:
                    if value and not indi.deat.date_raw:
                        indi.deat.date_raw = value
                elif tag == "PLAC" and in_deat:
                    if value and not indi.deat.place:
                        indi.deat.place = value

            elif current_type == "FAM":
                fam = families[current_xref]
                if tag == "HUSB" and value:
                    fam.husb = value
                elif tag == "WIFE" and value:
                    fam.wife = value
                elif tag == "CHIL" and value:
                    fam.chil.append(value)

    return individuals, families


# -----------------------------
# Front matter generation (one person)
# -----------------------------

def frontmatter_one(xref: str, individuals: Dict[str, Indi], families: Dict[str, Fam]) -> str:
    indi = individuals[xref]

    given = indi_given(indi)
    surname = indi_surname(indi)
    call = preferred_call(indi)
    sex_word = sex_to_word(indi.sex)
    description = indi.occu[0] if indi.occu else ""

    pid = build_id(indi)
    b_out = gedcom_date_to_iso_like(indi.birt.date_raw) or "?"
    d_out = gedcom_date_to_iso_like(indi.deat.date_raw) or "?"

    lines: List[str] = []
    lines.append("---\n")
    lines.append(f"id: {pid}\n\n")
    if surname:
        lines.append(f"surname: {yaml_quote(surname)}\n")
    if given:
        lines.append(f"given: {yaml_quote(given)}\n")
    if call:
        lines.append(f"call: {yaml_quote(call)}\n")
    lines.append(f"sex: {sex_word}\n")
    if description:
        lines.append(f"description: {yaml_quote(description)}\n")

    lines.append("\ndates:\n")
    lines.append("  birth:\n")
    lines.append(f"    date: {yaml_quote(b_out)}\n")
    lines.append("  death:\n")
    lines.append(f"    date: {yaml_quote(d_out)}\n")

    # Parents from first FAMC family
    if indi.famc:
        fam = families.get(indi.famc[0])
        if fam and (fam.husb or fam.wife):
            lines.append("\nparents:\n")
            if fam.husb and fam.husb in individuals:
                father = individuals[fam.husb]
                lines.append(f"  - name: {yaml_quote(display_name(father))}\n")
                lines.append('    relation: "father"\n')
            if fam.wife and fam.wife in individuals:
                mother = individuals[fam.wife]
                lines.append(f"  - name: {yaml_quote(display_name(mother))}\n")
                lines.append('    relation: "mother"\n')

    # Families (all FAMS)
    fam_blocks: List[str] = []
    for fam_id in indi.fams:
        fam = families.get(fam_id)
        if not fam:
            continue

        # Family surname = father's surname for this family (fallbacks if missing)
        family_surname = ""
        if fam.husb and fam.husb in individuals:
            family_surname = indi_surname(individuals[fam.husb])
        elif fam.wife and fam.wife in individuals:
            family_surname = indi_surname(individuals[fam.wife])
        else:
            family_surname = surname

        # partner: other spouse
        partner_xref = None
        if fam.husb == xref:
            partner_xref = fam.wife
        elif fam.wife == xref:
            partner_xref = fam.husb
        else:
            partner_xref = fam.wife or fam.husb

        block: List[str] = []
        block.append("  - partner:\n")
        if partner_xref and partner_xref in individuals:
            p = individuals[partner_xref]
            block.append(f"      name: {yaml_quote(display_name(p))}\n")
            pb = gedcom_date_to_iso_like(p.birt.date_raw)
            pd = gedcom_date_to_iso_like(p.deat.date_raw)
            if pb:
                block.append("      birth:\n")
                block.append(f"        date: {yaml_quote(pb)}\n")
            if pd:
                block.append("      death:\n")
                block.append(f"        date: {yaml_quote(pd)}\n")
        else:
            block.append('      name: "?"\n')

        # children sorted by birth date
        block.append("    children:\n")
        children = [individuals[cx] for cx in fam.chil if cx in individuals]
        children.sort(key=birth_sort_key)

        for c in children:
            block.append(f"      - name: {yaml_quote(child_display_name_in_family(c, family_surname))}\n")
            s_word = sex_to_word(c.sex)
            if s_word != "unknown":
                block.append(f"        sex: {s_word}\n")

            cb = gedcom_date_to_iso_like(c.birt.date_raw)
            cd = gedcom_date_to_iso_like(c.deat.date_raw)
            if cb:
                block.append("        birth:\n")
                block.append(f"          date: {yaml_quote(cb)}\n")
            if cd:
                block.append("        death:\n")
                block.append(f"          date: {yaml_quote(cd)}\n")

        fam_blocks.append("".join(block))

    if fam_blocks:
        lines.append("\nfamilies:\n")
        lines.extend(fam_blocks)

    lines.append("---\n")
    return "".join(lines)


def find_by_name(individuals: Dict[str, Indi], query: str) -> Optional[str]:
    q = (query or "").strip().lower()
    if not q:
        return None
    best: Optional[Tuple[int, str]] = None  # (length, xref)
    for xref, indi in individuals.items():
        dn = display_name(indi).lower()
        if q in dn:
            cand = (len(dn), xref)
            if best is None or cand < best:
                best = cand
    return best[1] if best else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gedcom", help="Path to .ged file")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--xref", help='Person INDI xref like "@I3560@"')
    g.add_argument("--name", help="Substring search in display name (first match wins)")
    ap.add_argument("--out", default="", help="Write to file instead of stdout")
    args = ap.parse_args()

    individuals, families = parse_gedcom(args.gedcom)

    if args.xref:
        xref = args.xref.strip()
        if xref not in individuals:
            raise SystemExit(f"Could not find INDI {xref} in file.")
    else:
        xref = find_by_name(individuals, args.name)
        if not xref:
            raise SystemExit(f"Could not find a person matching: {args.name!r}")

    fm = frontmatter_one(xref, individuals, families)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as w:
            w.write(fm)
        print(f"Wrote: {args.out}")
    else:
        print(fm, end="")


if __name__ == "__main__":
    main()
