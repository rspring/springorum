#!/usr/bin/env python3
"""
gedcom_to_excel_generations.py

Reads GEDCOM and writes an Excel sheet:
- Col A: Gender
- Col B: Generation number (0=root)
- Col C: Birth place
- Col D..: Names, where each generation is in the next column
"""

from __future__ import annotations
import argparse
import re
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set, Tuple

from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font, Alignment


# -----------------------------
# Minimal GEDCOM parser
# -----------------------------

@dataclass
class Indi:
    xref: str
    sex: str = ""
    birth_place: str = ""
    birth_date_raw: str = ""   # NEW: from BIRT -> DATE (original GEDCOM text)
    death_date_raw: str = ""   # NEW
    name: str = ""
    names: List[Tuple[str, Optional[str]]] = field(default_factory=list)
    fams: List[str] = field(default_factory=list)
    famc: List[str] = field(default_factory=list)


@dataclass
class Fam:
    xref: str
    husb: Optional[str] = None
    wife: Optional[str] = None
    chil: List[str] = field(default_factory=list)


NAME_RE = re.compile(r"^(?P<given>.*?)(?:\s*/(?P<surname>[^/]+)/*\s*)?$")

def normalize_spaces(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip())

def display_name(gedcom_name: str) -> str:
    """
    Convert GEDCOM NAME like:
      'Johann Bernhard /Springorum/ III'
    into:
      'Johann Bernhard Springorum III'
    """
    s = normalize_spaces(gedcom_name)

    # Common GEDCOM form: Given /Surname/ Suffix
    m = re.match(r"^(.*?)\s*/([^/]+)/\s*(.*)$", s)
    if m:
        given = normalize_spaces(m.group(1))
        surname = normalize_spaces(m.group(2))
        suffix = normalize_spaces(m.group(3))
        out = " ".join([p for p in [given, surname, suffix] if p])
        return normalize_spaces(out)

    # Fallback: remove any stray slashes
    return normalize_spaces(s.replace("/", " "))


def best_display_name(indi: Indi) -> str:
    """Prefer birth/maiden name if present via NAME/TYPE conventions."""
    if not indi:
        return ""

    preferred_types = ["BIRTH", "MAIDEN", "BORN", "NEE"]
    secondary_types = ["AKA", "ALIAS"]

    def norm(s: Optional[str]) -> str:
        return (s or "").strip().upper()

    for t in preferred_types:
        for name, typ in indi.names:
            if norm(typ) == t:
                return display_name(name)

    for t in secondary_types:
        for name, typ in indi.names:
            if norm(typ) == t:
                return display_name(name)

    if indi.names:
        return display_name(indi.names[0][0])

    if indi.name:
        return display_name(indi.name)

    return indi.xref

MONTHS = {
    "JAN": 1, "FEB": 2, "MAR": 3, "APR": 4, "MAY": 5, "JUN": 6,
    "JUL": 7, "AUG": 8, "SEP": 9, "OCT": 10, "NOV": 11, "DEC": 12
}

def year_from_gedcom_date(date_str: str) -> Optional[int]:
    """
    Return the first 4-digit year found in a GEDCOM DATE string, else None.
    Works for: '14 FEB 1724', 'ABT 1724', 'BET 1724 AND 1726', etc.
    """
    if not date_str:
        return None
    m = re.search(r"\b(\d{4})\b", date_str)
    return int(m.group(1)) if m else None


def parse_gedcom_date_to_key(date_str: str) -> Tuple[int, int, int, int]:
    """
    Convert GEDCOM DATE into a sortable key (YYYY, MM, DD, precision_rank).
    Lower precision_rank = more precise.
    Unknown -> (9999, 12, 31, 9)

    Supports common forms:
      - "14 FEB 1820"
      - "FEB 1820"
      - "1820"
    Also tolerates prefixes like: "ABT", "BEF", "AFT", "CAL", "EST"
    and ranges like "BET 1820 AND 1822" (uses the first year found).
    """
    if not date_str:
        return (9999, 12, 31, 9)

    s = date_str.strip().upper()

    # Remove common qualifiers
    for prefix in ["ABT ", "ABOUT ", "BEF ", "BEFORE ", "AFT ", "AFTER ", "CAL ", "CALC ", "EST ", "CIRCA ", "CA. "]:
        if s.startswith(prefix):
            s = s[len(prefix):].strip()
            break

    # Handle "BET ... AND ..." by taking first part
    if s.startswith("BET "):
        s = s[4:]
        s = s.split(" AND ")[0].strip()

    # Extract tokens
    tokens = re.split(r"\s+", s)
    # Try DD MMM YYYY
    if len(tokens) >= 3 and tokens[0].isdigit() and tokens[1][:3] in MONTHS and tokens[2].isdigit():
        dd = int(tokens[0])
        mm = MONTHS[tokens[1][:3]]
        yy = int(tokens[2])
        return (yy, mm, dd, 0)

    # Try MMM YYYY
    if len(tokens) >= 2 and tokens[0][:3] in MONTHS and tokens[1].isdigit():
        mm = MONTHS[tokens[0][:3]]
        yy = int(tokens[1])
        return (yy, mm, 1, 1)  # day=1, lower precision
    # Try YYYY (find first 4-digit year)
    m = re.search(r"\b(\d{4})\b", s)
    if m:
        yy = int(m.group(1))
        return (yy, 1, 1, 2)

    return (9999, 12, 31, 9)


def parse_gedcom(path: str) -> Tuple[Dict[str, Indi], Dict[str, Fam]]:
    individuals: Dict[str, Indi] = {}
    families: Dict[str, Fam] = {}

    current_type: Optional[str] = None
    current_xref: Optional[str] = None

    last_indi_name_index: Optional[int] = None

    # Track whether we're inside a BIRT event for the current INDI
    in_birt = False
    birt_level: Optional[int] = None  # level number of the BIRT line (usually 1)

    in_deat = False
    deat_level: Optional[int] = None

    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for raw in f:
            line = raw.rstrip("\n\r")
            if not line.strip():
                continue

            parts = line.split(" ", 2)
            if len(parts) < 2:
                continue

            level_str = parts[0]
            try:
                level = int(level_str)
            except ValueError:
                continue

            if level == 0:
                current_type = None
                current_xref = None
                last_indi_name_index = None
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

                # If we leave the BIRT subtree, stop capturing PLAC
                if in_birt and birt_level is not None and level <= birt_level:
                    in_birt = False
                    birt_level = None

                if in_deat and deat_level is not None and level <= deat_level:
                    in_deat = False
                    deat_level = None

                if tag == "NAME":
                    if not indi.name:
                        indi.name = value
                    indi.names.append((value, None))
                    last_indi_name_index = len(indi.names) - 1

                elif tag == "TYPE":
                    if last_indi_name_index is not None and indi.names:
                        n, _ = indi.names[last_indi_name_index]
                        indi.names[last_indi_name_index] = (n, value)

                elif tag == "SEX":
                    indi.sex = value.strip().upper()

                elif tag == "BIRT":
                    in_birt = True
                    birt_level = level  # usually 1

                elif tag == "PLAC" and in_birt:
                    # Only set if empty; keep the first recorded birth place
                    if value and not indi.birth_place:
                        indi.birth_place = value

                elif tag == "DATE" and in_birt:
                    if value and not indi.birth_date_raw:
                        indi.birth_date_raw = value

                elif tag == "DEAT":
                    in_deat = True
                    deat_level = level

                elif tag == "DATE" and in_deat:
                    if value and not indi.death_date_raw:
                        indi.death_date_raw = value

                elif tag == "FAMS" and value:
                    indi.fams.append(value)

                elif tag == "FAMC" and value:
                    indi.famc.append(value)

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
# Tree building + Excel writing
# -----------------------------

def build_children_map(individuals: Dict[str, Indi], families: Dict[str, Fam]) -> Dict[str, List[str]]:
    children_map: Dict[str, List[str]] = defaultdict(list)

    for fam in families.values():
        for parent in [fam.husb, fam.wife]:
            if parent:
                children_map[parent].extend(fam.chil)

    def keyfunc(xref: str):
        indi = individuals.get(xref)
        if not indi:
            return ((9999, 12, 31, 9), xref.lower())
        return (parse_gedcom_date_to_key(indi.birth_date_raw), best_display_name(indi).lower())

    for p in list(children_map.keys()):
        seen = set()
        uniq = []
        for c in children_map[p]:
            if c not in seen:
                seen.add(c)
                uniq.append(c)
        uniq.sort(key=keyfunc)
        children_map[p] = uniq

    return children_map

def find_root_by_name(individuals: Dict[str, Indi], query: str) -> Optional[str]:
    q = query.lower().strip()
    if not q:
        return None

    candidates = []
    for xref, indi in individuals.items():
        dn = best_display_name(indi).lower()
        if q in dn:
            candidates.append((dn, xref))

    if not candidates:
        return None

    candidates.sort(key=lambda t: (len(t[0]), t[0]))
    return candidates[0][1]

def write_tree_to_excel(
    out_xlsx: str,
    individuals: Dict[str, Indi],
    children_map: Dict[str, List[str]],
    root_xref: str,
    max_depth: int = 50
) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Generations"

    header_font = Font(bold=True)
    cell_align = Alignment(vertical="top", wrap_text=True)

    # Headers
    ws.cell(row=1, column=1, value="Gender").font = header_font
    ws.cell(row=1, column=2, value="Generation").font = header_font
    ws.cell(row=1, column=3, value="Birth place").font = header_font

    # Generation columns start at D (=4)
    for d in range(0, min(max_depth, 200)):
        ws.cell(row=1, column=4 + d, value=f"Gen {d}").font = header_font

    row = 2
    visited_path: Set[str] = set()

    def gender_of(xref: str) -> str:
        indi = individuals.get(xref)
        g = (indi.sex if indi else "").upper()
        return g if g in {"M", "F"} else "?"

    def birth_place_of(xref: str) -> str:
        indi = individuals.get(xref)
        return (indi.birth_place or "") if indi else ""

    def name_of(xref: str) -> str:
        indi = individuals.get(xref)
        if not indi:
            return xref

        base = best_display_name(indi)

        by = year_from_gedcom_date(indi.birth_date_raw)
        dy = year_from_gedcom_date(indi.death_date_raw)

        by_s = str(by) if by is not None else "?"
        dy_s = str(dy) if dy is not None else "?"

        return f"{base} ({by_s}-{dy_s})"

    def dfs(xref: str, depth: int):
        nonlocal row
        if depth > max_depth:
            return

        ws.cell(row=row, column=1, value=gender_of(xref)).alignment = cell_align
        ws.cell(row=row, column=2, value=depth).alignment = cell_align
        ws.cell(row=row, column=3, value=birth_place_of(xref)).alignment = cell_align

        ws.cell(row=row, column=4 + depth, value=name_of(xref)).alignment = cell_align

        current_row = row
        row += 1

        if xref in visited_path:
            ws.cell(row=current_row, column=5 + depth, value="(cycle detected)").alignment = cell_align
            return

        visited_path.add(xref)
        for child in children_map.get(xref, []):
            dfs(child, depth + 1)
        visited_path.remove(xref)

    dfs(root_xref, 0)

    # Column widths
    ws.column_dimensions["A"].width = 10
    ws.column_dimensions["B"].width = 12
    ws.column_dimensions["C"].width = 32
    for col in range(4, ws.max_column + 1):
        ws.column_dimensions[get_column_letter(col)].width = 28

    wb.save(out_xlsx)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gedcom", help="Path to .ged file")
    ap.add_argument("--root", default="", help="Root person name search, e.g. 'Reinhard Springorum'")
    ap.add_argument("--root-xref", default="", help="Root INDI xref, e.g. '@I123@' (overrides --root)")
    ap.add_argument("--out", default="tree_generations.xlsx", help="Output Excel filename")
    ap.add_argument("--max-depth", type=int, default=20, help="Max generations to output")
    args = ap.parse_args()

    individuals, families = parse_gedcom(args.gedcom)
    children_map = build_children_map(individuals, families)

    root_xref = args.root_xref.strip()
    if not root_xref:
        root_xref = find_root_by_name(individuals, args.root)
        if not root_xref:
            raise SystemExit(
                f"Could not find root by name '{args.root}'. "
                f"Try --root-xref @I...@ or use a more specific --root."
            )

    write_tree_to_excel(args.out, individuals, children_map, root_xref, max_depth=args.max_depth)
    root_name = best_display_name(individuals.get(root_xref))
    print(f"Wrote: {args.out} (root={root_xref} -> {root_name})")

if __name__ == "__main__":
    main()
