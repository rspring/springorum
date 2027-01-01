#!/usr/bin/env python3
"""
Bouwscript voor de zelfstandige, interactieve HTML-stamboomviewer van Project Springorum.

Leest alle YAML-bestanden uit data/ (persons/, events/, sources/, claims/) en optioneel
research/research_backlog.yaml, en genereert één volledig offline bruikbaar HTML-bestand:
  site/stamboom_viewer.html

Gebruik:
  python3 scripts/build_viewer.py
  python3 scripts/build_viewer.py --output site/stamboom_viewer.html
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml


ISLAND_META = {
    "bochum": {
        "id": "bochum",
        "title": "Vroeg- & 17e-eeuws Bochum",
        "short_label": "Bochum",
        "subtitle": "Geen bewezen directe ouderlijn naar Reinhard (0)",
        "anchor_id": "sibertus_springorum_bochum",
        "accent": "#6366f1",
        "bg": "#eef2ff",
        "border": "#c7d2fe",
        "order": 1,
    },
    "dortmund_kirchende": {
        "id": "dortmund_kirchende",
        "title": "Dortmund & Kirchende",
        "short_label": "Kirchende",
        "subtitle": "Ankerlijn vanaf Reinhard Springorum (generatie 0)",
        "anchor_id": "reinhard_springorum_1593",
        "accent": "#0f766e",
        "bg": "#f0fdfa",
        "border": "#99f6e4",
        "order": 2,
    },
    "henrichenburg_nl": {
        "id": "henrichenburg_nl",
        "title": "Herbern, Henrichenburg & Amsterdam",
        "short_label": "Henrichenburg/NL",
        "subtitle": "Koppeling met Kirchende onbewezen (hypothese RB-002)",
        "anchor_id": "johann_heinrich_springorum_henrichenburg",
        "accent": "#475569",
        "bg": "#f1f5f9",
        "border": "#cbd5e1",
        "order": 3,
    },
}

BRANCH_TO_ISLAND = {
    "bochum_early": "bochum",
    "bochum_17c": "bochum",
    "dortmund_kirchende": "dortmund_kirchende",
    "henrichenburg_nl": "henrichenburg_nl",
}


def load_yaml_dir(directory: Path) -> dict[str, dict[str, Any]]:
    records: dict[str, dict[str, Any]] = {}
    if not directory.is_dir():
        return records
    for path in sorted(directory.glob("*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(data, dict) and data.get("id"):
            records[data["id"]] = data
    return records


def format_date_short(ev: dict[str, Any] | None) -> str | None:
    if not ev or not isinstance(ev.get("date"), dict):
        return None
    d = ev["date"]
    val = d.get("value")
    if not val:
        return None
    prec = d.get("precision", "exact")
    if prec == "between" and d.get("date_end"):
        return f"{val}–{d['date_end']}"
    prefix = {"circa": "ca. ", "before": "vóór ", "after": "na "}.get(prec, "")
    return f"{prefix}{val}"


def extract_year(date_str: str | None) -> str | None:
    if not date_str:
        return None
    s = str(date_str).strip()
    return s[:4] if len(s) >= 4 and s[:4].isdigit() else None


def build_display_name(names: dict[str, Any]) -> str:
    """Build full display name including surname even when a short call name is set."""
    call = str(names.get("call") or "").strip()
    given = str(names.get("given") or "").strip()
    surname = str(names.get("surname") or "").strip()

    # Ignore placeholder surnames such as 'onbekend (conflict: ...)' in card titles
    usable_surname = surname if (surname and not surname.lower().startswith("onbekend")) else ""

    if not call:
        return f"{given} {usable_surname}".strip() if usable_surname else given

    if not usable_surname:
        return call

    # Already contains the surname (e.g. 'Sibylla Vasolt', 'Katharina Vasolt')
    if usable_surname.lower() in call.lower():
        return call

    # If call ends with a contextual qualifier like '(koster Henrichenburg)', '(Kirchende)', '(1728)',
    # place the surname before the qualifier; keep nickname parens like '(Lisbeth)' / '(Elske)' with given name.
    m = re.match(r"^(.*?)\s+(\([^)]+\))$", call)
    if m:
        base, paren = m.group(1).strip(), m.group(2).strip()
        if paren.lower() in ("(lisbeth)", "(elske)", "(agnes)"):
            return f"{call} {usable_surname}"
        return f"{base} {usable_surname} {paren}"

    # Roman numerals or epithets like 'Johann I', 'Johann II', 'Johann der Ältere'
    m_ep = re.match(r"^(\S+)\s+(I|II|III|der Ältere|der Jüngere)$", call)
    if m_ep:
        return f"{m_ep.group(1)} {usable_surname} {m_ep.group(2)}"

    return f"{call} {usable_surname}"


def normalize_iso_date(date_str: str | None) -> str | None:
    """Normalize ISO YYYY, YYYY-MM or YYYY-MM-DD to comparable YYYY-MM-DD string."""
    if not date_str:
        return None
    s = str(date_str).strip()
    if len(s) >= 10 and s[4] == "-" and s[7] == "-" and s[:4].isdigit():
        return s[:10]
    if len(s) >= 7 and s[4] == "-" and s[:4].isdigit():
        return f"{s[:7]}-00"
    if len(s) >= 4 and s[:4].isdigit():
        return f"{s[:4]}-00-00"
    return None


def compute_birth_sort_key(
    pid: str,
    p: dict[str, Any],
    vital_resolved: dict[str, Any],
    other_events: list[dict[str, Any]],
) -> list[Any]:
    """Chronological sort key: birth -> fallback baptism -> earliest known date (at right)."""
    for vkey in ("birth", "baptism"):
        ev = vital_resolved.get(vkey)
        norm = normalize_iso_date(((ev or {}).get("date") or {}).get("value"))
        if norm:
            return [0, norm, pid]

    # No birth or baptism: place rightmost, sorted consistently by earliest known date
    candidates: list[str] = []
    ap = p.get("active_period") or {}
    for fld in ("first_mention", "last_mention"):
        n = normalize_iso_date(ap.get(fld))
        if n:
            candidates.append(n)
    for vkey in ("death", "burial"):
        ev = vital_resolved.get(vkey)
        n = normalize_iso_date(((ev or {}).get("date") or {}).get("value"))
        if n:
            candidates.append(n)
    for ev in other_events:
        n = normalize_iso_date(((ev or {}).get("date") or {}).get("value"))
        if n:
            candidates.append(n)

    if candidates:
        return [1, min(candidates), pid]
    return [2, "9999-99-99", pid]


def build_payload(
    project_root: Path,
    include_living: bool = False,
    anonymize_living: bool = False,
) -> dict[str, Any]:
    data_dir = project_root / "data"
    persons = load_yaml_dir(data_dir / "persons")
    events = load_yaml_dir(data_dir / "events")
    sources = load_yaml_dir(data_dir / "sources")
    claims = load_yaml_dir(data_dir / "claims")

    # Optional private overlay (data/private/ is gitignored) loaded only in local private builds
    if include_living:
        priv_dir = data_dir / "private"
        for sub, target in (
            ("persons", persons),
            ("events", events),
            ("sources", sources),
            ("claims", claims),
        ):
            target.update(load_yaml_dir(priv_dir / sub))

    living_ids = {pid for pid, p in persons.items() if p.get("living") is True}
    privacy_mode = (
        "private_local"
        if include_living
        else ("public_anonymized" if anonymize_living else "public_omit")
    )

    if living_ids and not include_living:
        if not anonymize_living:
            # Public omit: strip living persons & all references/events involving them
            persons = {pid: p for pid, p in persons.items() if pid not in living_ids}
            for p in persons.values():
                p["parents"] = [par for par in (p.get("parents") or []) if par.get("person_id") not in living_ids]
                p["spouses"] = [sp for sp in (p.get("spouses") or []) if sp.get("person_id") not in living_ids]
            cleaned_events: dict[str, dict[str, Any]] = {}
            for eid, ev in events.items():
                pids = [x for x in (ev.get("person_ids") or []) if x not in living_ids]
                if pids and not any(x in living_ids for x in (ev.get("person_ids") or [])):
                    cleaned_events[eid] = ev
            events = cleaned_events
            claims = {
                cid: cl
                for cid, cl in claims.items()
                if cl.get("subject_id") not in living_ids and cl.get("related_id") not in living_ids
            }
        else:
            # Public anonymized: keep structural nodes without any personal/identifying details
            events = {
                eid: ev
                for eid, ev in events.items()
                if not any(x in living_ids for x in (ev.get("person_ids") or []))
            }
            for p in persons.values():
                for sp in p.get("spouses") or []:
                    if sp.get("person_id") in living_ids:
                        sp["name"] = "Privé (levend)"
                        sp["sources"] = []

    backlog: dict[str, dict[str, Any]] = {}
    backlog_path = project_root / "research" / "research_backlog.yaml"
    if backlog_path.is_file():
        braw = yaml.safe_load(backlog_path.read_text(encoding="utf-8")) or {}
        for item in braw.get("items") or []:
            if isinstance(item, dict) and item.get("id"):
                backlog[item["id"]] = {
                    "id": item["id"],
                    "priority": item.get("priority"),
                    "title": item.get("title"),
                    "status": item.get("status"),
                }

    # Index events per person
    events_by_person: dict[str, list[dict[str, Any]]] = {pid: [] for pid in persons}
    for ev in events.values():
        for pid in ev.get("person_ids") or []:
            if pid in events_by_person:
                events_by_person[pid].append(ev)

    # Index claims per person
    claims_by_person: dict[str, list[str]] = {pid: [] for pid in persons}
    for cid, cl in claims.items():
        for field in ("subject_id", "related_id"):
            pid = cl.get(field)
            if pid and pid in claims_by_person and cid not in claims_by_person[pid]:
                claims_by_person[pid].append(cid)

    # Build enriched person objects & dynamic island registry
    islands: dict[str, dict[str, Any]] = {}
    enriched_persons: dict[str, dict[str, Any]] = {}

    for pid, p in persons.items():
        branch = p.get("branch") or "other"
        island_id = BRANCH_TO_ISLAND.get(branch, branch)
        if island_id not in islands:
            if island_id in ISLAND_META:
                islands[island_id] = dict(ISLAND_META[island_id])
            else:
                islands[island_id] = {
                    "id": island_id,
                    "title": branch.replace("_", " ").title(),
                    "subtitle": "Afzonderlijke familietak (nog zonder bewezen koppeling)",
                    "accent": "#475569",
                    "bg": "#f8fafc",
                    "border": "#cbd5e1",
                    "order": 99,
                }

        ve = p.get("vital_events") or {}
        vital_resolved: dict[str, Any] = {}
        for vk in ("birth", "baptism", "death", "burial"):
            eid = ve.get(vk)
            vital_resolved[vk] = events.get(eid) if eid else None

        is_living = p.get("living") is True

        # Estimated birth is a fallback work hypothesis only. Real birth/baptism
        # events always take precedence; the estimate never becomes a vital event.
        estimated_birth = p.get("estimated_birth")
        if not isinstance(estimated_birth, dict):
            estimated_birth = None
        show_estimated_birth = bool(
            estimated_birth
            and not vital_resolved["birth"]
            and not vital_resolved["baptism"]
            and all(type(estimated_birth.get(field)) is int for field in ("earliest", "latest", "midpoint"))
        )
        estimated_birth_label = None
        if show_estimated_birth:
            earliest = estimated_birth["earliest"]
            latest = estimated_birth["latest"]
            year_range = str(earliest) if earliest == latest else f"{earliest}–{latest}"
            estimated_birth_label = f"* schatting {year_range}"

        # Short lifespan label using standard genealogical symbols (* birth, ~ baptism, † death, □ burial)
        start_lbl = None
        if vital_resolved["birth"]:
            start_lbl = f"* {format_date_short(vital_resolved['birth'])}"
        elif vital_resolved["baptism"]:
            start_lbl = f"~ {format_date_short(vital_resolved['baptism'])}"
        elif estimated_birth_label:
            start_lbl = estimated_birth_label

        end_lbl = None
        if vital_resolved["death"]:
            end_lbl = f"† {format_date_short(vital_resolved['death'])}"
        elif vital_resolved["burial"]:
            end_lbl = f"□ {format_date_short(vital_resolved['burial'])}"

        ap = p.get("active_period") or {}
        first_year = extract_year(ap.get("first_mention")) if ap.get("first_mention") else None
        last_year = extract_year(ap.get("last_mention")) if ap.get("last_mention") else None
        if start_lbl and end_lbl:
            date_summary = f"{start_lbl} – {end_lbl}"
        elif start_lbl:
            date_summary = start_lbl if is_living else f"{start_lbl} – † ?"
        elif end_lbl:
            date_summary = f"* ? – {end_lbl}"
        elif first_year and last_year and first_year != last_year:
            date_summary = f"vermeld: {first_year}–{last_year}"
        elif first_year or last_year:
            date_summary = f"vermeld: {first_year or last_year}"
        else:
            date_summary = "datering onbekend"

        # Generation rows and labels are derived in the viewer from one graph
        # traversal. YAML generation fields remain source data, not layout input.
        gen_row = None
        gen_label = ""
        gen_tooltip_label = ""
        gen_is_estimated = True

        # Non-vital events for side panel
        vital_ids = {ve.get(k) for k in ("birth", "baptism", "death", "burial") if ve.get(k)}
        other_events = [
            ev for ev in events_by_person[pid] if ev["id"] not in vital_ids
        ]
        other_events.sort(key=lambda e: str((e.get("date") or {}).get("value") or "9999"))

        # Searchable text blob (names, variants, years, notes, places)
        names = p.get("names") or {}
        years = set()
        for ev in events_by_person[pid]:
            y1 = extract_year((ev.get("date") or {}).get("value"))
            y2 = extract_year((ev.get("date") or {}).get("date_end"))
            if y1:
                years.add(y1)
            if y2:
                years.add(y2)
        for fld in ("first_mention", "last_mention"):
            y = extract_year(ap.get(fld))
            if y:
                years.add(y)

        display_name = build_display_name(names)
        full_name = f"{names.get('given', '')} {names.get('surname', '')}".strip()
        search_parts = [
            pid,
            display_name,
            full_name,
            names.get("given") or "",
            names.get("surname") or "",
            " ".join(names.get("variants") or []),
            date_summary,
            " ".join(sorted(years)),
            p.get("notes") or "",
            branch,
        ]
        for sp in p.get("spouses") or []:
            search_parts.append(sp.get("name") or "")

        has_conflict = any(
            claims[cid].get("status") == "conflict" for cid in claims_by_person[pid]
        ) or any(par.get("status") == "conflict" for par in (p.get("parents") or []))

        # Compute strongest evidence status across vital events, incoming parent links and spouse links
        ev_statuses: set[str] = set()
        for vk in ("birth", "baptism", "death", "burial"):
            if vital_resolved[vk] and vital_resolved[vk].get("status"):
                ev_statuses.add(vital_resolved[vk]["status"])
        for par in p.get("parents") or []:
            if par.get("status") and par.get("status") != "conflict":
                ev_statuses.add(par["status"])
        for sp in p.get("spouses") or []:
            if sp.get("status") and sp.get("status") != "conflict":
                ev_statuses.add(sp["status"])
        for oe in other_events:
            if oe.get("status") and oe.get("status") != "conflict":
                ev_statuses.add(oe["status"])

        if "proven_primary" in ev_statuses:
            vital_evidence_status = "proven_primary"
        elif "secondary_only" in ev_statuses:
            vital_evidence_status = "secondary_only"
        elif "hypothesis" in ev_statuses:
            vital_evidence_status = "hypothesis"
        else:
            # Legacy-only and otherwise undocumented persons must never fall back
            # to an independent-looking secondary evidence badge.
            vital_evidence_status = "unverified"

        evidence_status = "conflict" if has_conflict else vital_evidence_status

        birth_sort_key = compute_birth_sort_key(pid, p, vital_resolved, other_events)

        is_anonymized = is_living and anonymize_living and not include_living

        if is_anonymized:
            enriched_persons[pid] = {
                "id": pid,
                "display_name": "Privé (levend)",
                "full_name": "Privé (levend)",
                "names": {"given": "Privé", "surname": "(levend)", "variants": []},
                "sex": "unknown",
                "branch": branch,
                "island": island_id,
                "living": True,
                "generation": p.get("generation"),
                "estimated_generation": p.get("estimated_generation"),
                "estimated_birth": None,
                "show_estimated_birth": False,
                "estimated_birth_label": None,
                "gen_row": gen_row,
                "gen_label": gen_label,
                "gen_tooltip_label": gen_tooltip_label,
                "gen_is_estimated": gen_is_estimated,
                "birth_sort_key": [2, "9999-99-99", pid],
                "is_spouse_node": False,
                "partner_of": None,
                "spouse_role_label": None,
                "active_period": {"first_mention": None, "last_mention": None},
                "date_summary": "Levend (privé)",
                "vital_events": {"birth": None, "baptism": None, "death": None, "burial": None},
                "other_event_ids": [],
                "parents": [
                    {**par, "sources": []}
                    for par in (p.get("parents") or [])
                ],
                "spouses": [
                    {
                        **sp,
                        "name": "Privé (levend)" if sp.get("person_id") in living_ids else sp.get("name"),
                        "sources": [],
                    }
                    for sp in (p.get("spouses") or [])
                ],
                "sources": [],
                "claim_ids": [],
                "has_conflict": False,
                "evidence_status": "unverified",
                "vital_evidence_status": "unverified",
                "notes": "Gegevens verborgen wegens privacy (living: true).",
                "search_text": "prive levend",
            }
        else:
            enriched_persons[pid] = {
                "id": pid,
                "display_name": display_name,
                "full_name": full_name,
                "names": names,
                "sex": p.get("sex", "unknown"),
                "branch": branch,
                "island": island_id,
                "living": is_living,
                "generation": p.get("generation"),
                "estimated_generation": p.get("estimated_generation"),
                "estimated_birth": estimated_birth,
                "show_estimated_birth": show_estimated_birth,
                "estimated_birth_label": estimated_birth_label,
                "gen_row": gen_row,
                "gen_label": gen_label,
                "gen_tooltip_label": gen_tooltip_label,
                "gen_is_estimated": gen_is_estimated,
                "birth_sort_key": birth_sort_key,
                "is_spouse_node": False,
                "partner_of": None,
                "spouse_role_label": None,
                "active_period": ap,
                "date_summary": date_summary,
                "vital_events": ve,
                "other_event_ids": [ev["id"] for ev in other_events],
                "parents": p.get("parents") or [],
                "spouses": p.get("spouses") or [],
                "sources": p.get("sources") or [],
                "claim_ids": claims_by_person[pid],
                "has_conflict": has_conflict,
                "evidence_status": evidence_status,
                "vital_evidence_status": vital_evidence_status,
                "notes": p.get("notes") or "",
                "search_text": " ".join(search_parts).lower(),
            }

    # Detect linked spouse pairs and distinguish married-in spouses from lineage children
    edges: list[dict[str, Any]] = []
    seen_claim_edges: set[str] = set()
    seen_spouse_pairs: set[frozenset[str]] = set()

    def lineage_priority(pid: str) -> tuple[int, int, str]:
        ep = enriched_persons[pid]
        has_parents = 1 if any(par.get("person_id") in persons for par in ep["parents"]) else 0
        is_springorum = 1 if "springorum" in ((ep["names"].get("surname") or "").lower()) else 0
        return (has_parents, is_springorum, pid)

    for pid, p in persons.items():
        for sp in p.get("spouses") or []:
            sp_id = sp.get("person_id")
            if not sp_id or sp_id not in persons or sp_id == pid:
                continue
            pair = frozenset([pid, sp_id])
            if pair in seen_spouse_pairs:
                continue
            seen_spouse_pairs.add(pair)

            # Determine lineage primary vs. married-in spouse
            if lineage_priority(pid) >= lineage_priority(sp_id):
                primary_id, spouse_id = pid, sp_id
            else:
                primary_id, spouse_id = sp_id, pid

            # Mark married-in partner when they have no parents in the tree
            spouse_ep = enriched_persons[spouse_id]
            if not any(par.get("person_id") in persons for par in spouse_ep["parents"]):
                spouse_ep["is_spouse_node"] = True
                spouse_ep["partner_of"] = primary_id
                sex = spouse_ep.get("sex", "unknown")
                spouse_ep["spouse_role_label"] = (
                    "Echtgenote" if sex == "female" else ("Echtgenoot" if sex == "male" else "Partner")
                )

            # Merge sources from both directions of the spouse relationship
            merged_sources: list[dict[str, Any]] = []
            merged_statuses: list[str] = []
            seen_src_keys: set[tuple[str, str]] = set()
            for owner_id, target_id in ((primary_id, spouse_id), (spouse_id, primary_id)):
                for s_entry in persons[owner_id].get("spouses") or []:
                    if s_entry.get("person_id") == target_id:
                        if s_entry.get("status"):
                            merged_statuses.append(s_entry["status"])
                        for sr in s_entry.get("sources") or []:
                            k = (str(sr.get("source_id") or ""), str(sr.get("location") or ""))
                            if k not in seen_src_keys:
                                seen_src_keys.add(k)
                                merged_sources.append(sr)

            # Reciprocal YAML entries can differ. Never let file ordering hide
            # independent evidence or an open conflict on the rendered partner line.
            edge_status = next(
                (
                    status
                    for status in ("conflict", "proven_primary", "secondary_only", "hypothesis", "unverified")
                    if status in merged_statuses
                ),
                sp.get("status", "unverified"),
            )
            cid = sp.get("claim_id")
            if cid:
                seen_claim_edges.add(cid)
            edges.append({
                "id": f"edge_sp_{primary_id}__{spouse_id}",
                "edge_type": "spouse",
                "source": primary_id,
                "target": spouse_id,
                "role": "spouse",
                "status": edge_status,
                "claim_id": cid,
                "sources": merged_sources,
                "cross_island": enriched_persons[primary_id]["island"] != enriched_persons[spouse_id]["island"],
            })

    # Build parent_child edges
    for pid, p in persons.items():
        for idx, par in enumerate(p.get("parents") or []):
            par_id = par.get("person_id")
            if par_id not in persons:
                continue
            cid = par.get("claim_id")
            if cid:
                seen_claim_edges.add(cid)
            edges.append({
                "id": f"edge_pc_{par_id}__{pid}_{idx}",
                "edge_type": "parent_child",
                "source": par_id,
                "target": pid,
                "role": par.get("role", "parent"),
                "status": par.get("status", "hypothesis"),
                "claim_id": cid,
                "sources": par.get("sources") or [],
                "cross_island": enriched_persons[par_id]["island"] != enriched_persons[pid]["island"],
            })

    # Add open identity / sibling / spouse conflict, hypothesis or unverified edges from claims
    for cid, cl in claims.items():
        if cid in seen_claim_edges:
            continue
        subj = cl.get("subject_id")
        rel = cl.get("related_id")
        if (
            subj in persons
            and rel in persons
            and cl.get("claim_type") in ("identity", "sibling", "spouse", "branch_link")
            and cl.get("status") in ("conflict", "hypothesis", "unverified")
        ):
            edges.append({
                "id": f"edge_clm_{cid}",
                "edge_type": cl.get("claim_type"),
                "source": subj,
                "target": rel,
                "role": cl.get("claim_type"),
                "status": cl.get("status", "conflict"),
                "claim_id": cid,
                "sources": [
                    ev
                    for pos in (cl.get("positions") or [])
                    for ev in (pos.get("evidence") or [])
                ],
                "cross_island": enriched_persons[subj]["island"] != enriched_persons[rel]["island"],
            })

    return {
        "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "privacy_mode": privacy_mode,
        "living_included_count": len(living_ids) if include_living else 0,
        "living_filtered_count": len(living_ids) if not include_living else 0,
        "islands": sorted(islands.values(), key=lambda x: (x["order"], x["id"])),
        "persons": enriched_persons,
        "events": events,
        "sources": sources,
        "claims": claims,
        "backlog": backlog,
        "edges": edges,
    }


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Springorum — Bronkritische Stamboomviewer</title>
<style>
  :root {
    --bg: #f8fafc;
    --canvas-bg: #ffffff;
    --surface: #ffffff;
    --surface-muted: #f3f4f6;
    --surface-subtle: #f8fafc;
    --border: #e2e8f0;
    --border-strong: #cbd5e1;
    --text: #0f172a;
    --text-muted: #475569;
    --text-light: #64748b;

    --teal: #0f766e;
    --teal-dark: #115e59;
    --teal-soft: #f0fdfa;
    --teal-border: #99f6e4;

    --c-proven: #15803d;
    --c-proven-bg: #dcfce7;
    --c-secondary: #1d4ed8;
    --c-secondary-bg: #dbeafe;
    --c-hypothesis: #d97706;
    --c-hypothesis-bg: #fef3c7;
    --c-conflict: #dc2626;
    --c-conflict-bg: #fee2e2;
    --c-unverified: #64748b;
    --c-unverified-bg: #f1f5f9;
    --c-legacy: #64748b;
    --c-legacy-bg: #f8fafc;

    --line-neutral: #94a3b8;
    --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.06);
    --shadow-md: 0 6px 18px rgba(15, 23, 42, 0.10);
    --font-sans: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  }

  * { box-sizing: border-box; }
  html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    height: 100%;
    overflow: hidden;
    font-family: var(--font-sans);
    color: var(--text);
    background: var(--bg);
  }

  .app {
    display: flex;
    flex-direction: column;
    width: 100%;
    height: 100%;
  }

  /* ===== Topbar (Geneanet-style) ===== */
  .topbar {
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    z-index: 30;
    flex-shrink: 0;
  }
  .topbar-main {
    display: flex;
    align-items: stretch;
    gap: 12px;
    padding: 0 12px;
    min-height: 42px;
  }
  .brand {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 5px 0;
    flex-shrink: 0;
  }
  .brand-mark {
    width: 24px;
    height: 24px;
    border-radius: 5px;
    background: var(--teal);
    color: #ffffff;
    font-size: 12px;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    letter-spacing: -0.02em;
  }
  .brand-text {
    display: flex;
    flex-direction: column;
    line-height: 1.12;
  }
  .brand-title {
    font-size: 13.5px;
    font-weight: 700;
    color: var(--text);
    letter-spacing: -0.01em;
  }
  .brand-sub {
    font-size: 10px;
    color: var(--text-light);
    margin-top: 1px;
  }

  /* Geneanet underline view tabs */
  .mode-tabs {
    display: flex;
    align-items: stretch;
    gap: 2px;
    margin-left: 2px;
  }
  .mode-tab {
    position: relative;
    border: none;
    background: transparent;
    color: var(--text-muted);
    padding: 0 12px;
    font-size: 12.5px;
    font-weight: 600;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 5px;
    white-space: nowrap;
    border-bottom: 3px solid transparent;
    transition: color 0.15s, border-color 0.15s;
  }
  .mode-tab:hover { color: var(--text); }
  .mode-tab.active {
    color: var(--teal);
    border-bottom-color: var(--teal);
  }

  .topbar-right {
    display: flex;
    align-items: center;
    gap: 6px;
    margin-left: auto;
    padding: 5px 0;
  }

  /* Search box */
  .search-wrap {
    position: relative;
    width: 220px;
  }
  .search-input {
    width: 100%;
    padding: 5px 26px 5px 9px;
    border: 1px solid var(--border-strong);
    border-radius: 6px;
    font-size: 12px;
    background: var(--surface-subtle);
    color: var(--text);
    outline: none;
    transition: border-color 0.15s, background 0.15s, box-shadow 0.15s;
  }
  .search-input:focus {
    border-color: var(--teal);
    background: #ffffff;
    box-shadow: 0 0 0 2px rgba(15, 118, 110, 0.12);
  }
  .search-clear {
    position: absolute;
    right: 5px;
    top: 50%;
    transform: translateY(-50%);
    border: none;
    background: transparent;
    color: var(--text-light);
    font-size: 15px;
    cursor: pointer;
    display: none;
    padding: 2px 5px;
  }
  .search-clear.visible { display: block; }
  .search-results {
    position: absolute;
    top: calc(100% + 4px);
    left: 0;
    right: 0;
    min-width: 290px;
    background: var(--surface);
    border: 1px solid var(--border-strong);
    border-radius: 8px;
    box-shadow: var(--shadow-md);
    max-height: 320px;
    overflow-y: auto;
    display: none;
    z-index: 60;
  }
  .search-results.open { display: block; }
  .search-item {
    padding: 8px 11px;
    cursor: pointer;
    border-bottom: 1px solid #f1f5f9;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
  }
  .search-item:last-child { border-bottom: none; }
  .search-item:hover { background: var(--teal-soft); }
  .search-item-name { font-size: 12.5px; font-weight: 600; color: var(--text); }
  .search-item-meta { font-size: 11px; color: var(--text-light); margin-top: 1px; }

  /* Details toggle button in topbar */
  .details-toggle-btn {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 5px 10px;
    border-radius: 6px;
    border: 1px solid var(--border-strong);
    background: var(--surface);
    color: var(--text-muted);
    font-size: 11.5px;
    font-weight: 600;
    cursor: pointer;
    white-space: nowrap;
    transition: background 0.15s, border-color 0.15s, color 0.15s;
  }
  .details-toggle-btn:hover {
    background: var(--surface-muted);
    color: var(--text);
  }
  .details-toggle-btn.active {
    background: var(--teal-soft);
    border-color: var(--teal);
    color: var(--teal);
  }

  /* Calm subbar for Islands + Evidence legend */
  .subbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    padding: 4px 12px;
    background: var(--surface-subtle);
    border-top: 1px solid #f1f5f9;
    flex-wrap: wrap;
  }
  .island-nav {
    display: flex;
    align-items: center;
    gap: 5px;
    flex-wrap: wrap;
  }
  .subbar-label {
    font-size: 11px;
    font-weight: 600;
    color: var(--text-light);
    margin-right: 2px;
  }
  .island-btn {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 3px 9px;
    border-radius: 999px;
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--text-muted);
    font-size: 11.5px;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.12s, border-color 0.12s, color 0.12s;
    white-space: nowrap;
  }
  .island-btn:hover {
    border-color: var(--teal);
    color: var(--teal);
    background: var(--teal-soft);
  }
  .island-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    flex-shrink: 0;
  }

  .legend {
    display: flex;
    align-items: center;
    gap: 5px;
    flex-wrap: wrap;
  }
  .legend-pill {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 3px 8px;
    border-radius: 999px;
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--text-muted);
    font-size: 11px;
    font-weight: 500;
    cursor: pointer;
    user-select: none;
    transition: opacity 0.15s, border-color 0.12s;
  }
  .legend-pill:hover { border-color: var(--border-strong); color: var(--text); }
  .legend-pill.inactive { opacity: 0.36; text-decoration: line-through; }
  .legend-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    flex-shrink: 0;
  }
  .legend-line {
    width: 24px;
    height: 8px;
    flex-shrink: 0;
    overflow: visible;
  }
  .legend-count {
    font-size: 10px;
    font-family: var(--font-mono);
    color: var(--text-light);
  }
  .symbol-key {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 10.5px;
    color: var(--text-light);
    padding-left: 6px;
    margin-left: 4px;
    border-left: 1px solid var(--border);
    white-space: nowrap;
  }
  .symbol-key b {
    color: var(--text-muted);
    font-weight: 700;
  }
  .sex-sym {
    font-weight: 700;
    margin-right: 3px;
  }
  .sex-m { color: #2563eb; fill: #2563eb; }
  .sex-f { color: #ec4899; fill: #ec4899; }
  .node-group.is-highlighted .sex-m { fill: #93c5fd; }
  .node-group.is-highlighted .sex-f { fill: #f9a8d4; }

  /* ===== Main Side-by-Side Flex Workspace ===== */
  .workspace {
    flex: 1;
    min-height: 0;
    display: flex;
    overflow: hidden;
  }

  .stage-wrap {
    flex: 1;
    min-width: 0;
    position: relative;
    display: flex;
    overflow: hidden;
  }

  /* Collapse/expand divider tab on the right edge of the canvas/list stage */
  .sidebar-divider-tab {
    position: absolute;
    right: 0;
    top: 50%;
    transform: translateY(-50%);
    width: 22px;
    height: 52px;
    border: 1px solid var(--border-strong);
    border-right: none;
    border-radius: 8px 0 0 8px;
    background: var(--surface);
    color: var(--text-muted);
    font-size: 14px;
    font-weight: 700;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: -2px 0 6px rgba(15, 23, 42, 0.06);
    z-index: 25;
    transition: background 0.15s, color 0.15s, border-color 0.15s;
  }
  .sidebar-divider-tab:hover {
    background: var(--teal-soft);
    color: var(--teal);
    border-color: var(--teal);
  }

  /* ===== Canvas ===== */
  .canvas-container {
    position: relative;
    flex: 1;
    min-width: 0;
    overflow: hidden;
    cursor: grab;
    background-color: #fbfcfd;
    background-image: radial-gradient(#e2e8f0 1px, transparent 1px);
    background-size: 22px 22px;
  }
  .canvas-container.dragging { cursor: grabbing; }
  svg#tree-svg {
    width: 100%;
    height: 100%;
    display: block;
  }

  /* Vertical Floating Canvas Toolbar (top-left, Geneanet-style) */
  .floating-tools {
    position: absolute;
    left: 10px;
    top: 10px;
    display: flex;
    flex-direction: column;
    align-items: center;
    background: var(--surface);
    border: 1px solid var(--border-strong);
    border-radius: 8px;
    box-shadow: var(--shadow-md);
    padding: 3px;
    gap: 1px;
    z-index: 20;
    width: 38px;
  }
  .ftool-btn {
    width: 30px;
    height: 27px;
    border: none;
    border-radius: 5px;
    background: transparent;
    color: var(--text-muted);
    font-size: 14px;
    font-weight: 700;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: background 0.12s, color 0.12s;
  }
  .ftool-btn:hover {
    background: var(--teal-soft);
    color: var(--teal);
  }
  .ftool-btn.small-txt {
    font-size: 11px;
    font-weight: 700;
  }
  .ftool-sep {
    width: 22px;
    height: 1px;
    background: var(--border);
    margin: 2px 0;
  }
  .zoom-readout {
    font-size: 9px;
    font-family: var(--font-mono);
    color: var(--text-light);
    padding: 1px 0;
    text-align: center;
    user-select: none;
  }
  .zoom-readout.overview {
    color: var(--c-hypothesis);
    font-weight: 700;
  }

  /* Focus Breadcrumb Bar (to the right of floating toolbar) */
  .focus-bar {
    position: absolute;
    left: 58px;
    top: 10px;
    right: 28px;
    display: none;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
    padding: 4px 9px;
    background: rgba(255, 255, 255, 0.94);
    backdrop-filter: blur(6px);
    border: 1px solid var(--border);
    border-radius: 7px;
    box-shadow: var(--shadow-sm);
    z-index: 15;
  }
  .focus-bar.visible { display: flex; }
  .focus-back-btn {
    border: 1px solid var(--border-strong);
    background: var(--surface);
    color: var(--text);
    padding: 3px 9px;
    border-radius: 5px;
    font-size: 11.5px;
    font-weight: 600;
    cursor: pointer;
  }
  .focus-back-btn:hover:not(:disabled) {
    background: var(--teal-soft);
    border-color: var(--teal);
    color: var(--teal);
  }
  .focus-back-btn:disabled { opacity: 0.38; cursor: not-allowed; }
  .focus-crumbs {
    display: flex;
    align-items: center;
    gap: 3px;
    flex-wrap: wrap;
    font-size: 12px;
  }
  .focus-crumb {
    border: none;
    background: transparent;
    color: var(--teal);
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    padding: 2px 6px;
    border-radius: 5px;
  }
  .focus-crumb:hover { background: var(--teal-soft); text-decoration: underline; }
  .focus-crumb.current {
    color: #ffffff;
    background: var(--teal);
    cursor: default;
    text-decoration: none;
  }
  .focus-crumb-sep { color: #94a3b8; font-size: 11px; }
  .focus-scope-pill {
    margin-left: auto;
    font-size: 11px;
    color: var(--text-light);
  }

  .canvas-hint {
    position: absolute;
    left: 14px;
    bottom: 12px;
    background: rgba(255, 255, 255, 0.90);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 4px 9px;
    font-size: 10.5px;
    color: var(--text-light);
    pointer-events: none;
  }

  /* ===== SVG Tree Elements ===== */
  .island-box {
    rx: 12;
    ry: 12;
    stroke-width: 1.2;
  }
  .island-title {
    font-size: 13.5px;
    font-weight: 700;
    fill: #0f172a;
  }
  .island-subtitle {
    font-size: 11px;
    fill: #64748b;
  }
  .gen-line {
    stroke: #edf2f7;
    stroke-width: 1;
    stroke-dasharray: 4 4;
  }
  .gen-label {
    font-size: 10.5px;
    font-family: var(--font-mono);
    fill: #94a3b8;
    font-weight: 600;
  }
  .gen-label.anchor {
    fill: var(--teal);
    font-weight: 700;
  }

  /* Geneanet-style Compact Person Cards */
  .node-group { cursor: pointer; }
  .node-card {
    fill: #f3f4f6;
    stroke: #cbd5e1;
    stroke-width: 1.25;
    rx: 2;
    ry: 2;
    filter: drop-shadow(0 1px 2px rgba(15, 23, 42, 0.06));
    transition: stroke 0.14s, fill 0.14s, stroke-width 0.14s;
  }
  .node-group.sex-female .node-card {
    rx: 14;
    ry: 14;
  }
  .node-group.spouse-node .node-card {
    fill: #ffffff;
    stroke: #cbd5e1;
  }
  .node-group:hover .node-card {
    stroke: var(--teal);
    stroke-width: 1.8;
  }
  .node-group.anchor .node-card {
    stroke: var(--teal);
    stroke-width: 1.6;
  }
  .node-group.unlinked .node-card {
    stroke-dasharray: 4 3;
  }

  /* Active focus / selected person card in dark teal (#0f766e) with white text */
  .node-group.is-highlighted .node-card {
    fill: #0f766e;
    stroke: #0d5f58;
    stroke-width: 1.8;
    filter: drop-shadow(0 4px 12px rgba(15, 118, 110, 0.28));
  }
  .node-group.is-highlighted .node-name,
  .node-group.is-highlighted .node-name-sm,
  .node-group.is-highlighted .node-name-xs,
  .node-group.is-highlighted .node-overview-name {
    fill: #ffffff;
  }
  .node-group.is-highlighted .node-dates {
    fill: #ccfbf1;
  }
  .node-group.is-highlighted .node-dates-unknown {
    fill: #5eead4;
    opacity: 0.78;
  }
  .node-group.is-highlighted .node-meta-tag {
    fill: #99f6e4;
  }

  .node-group.dimmed { opacity: 0.22; }
  .node-group.match .node-card {
    stroke: #f59e0b;
    stroke-width: 2.4;
  }

  .node-name {
    font-size: 11.5px;
    font-weight: 700;
    fill: #0f172a;
  }
  .node-name-sm {
    font-size: 10.3px;
    font-weight: 700;
    fill: #0f172a;
  }
  .node-name-xs {
    font-size: 9.3px;
    font-weight: 700;
    fill: #0f172a;
  }
  .node-dates {
    font-size: 9.8px;
    fill: #475569;
  }
  .node-dates-unknown {
    fill: #94a3b8;
  }
  .date-estimated,
  .node-dates-estimated {
    font-style: italic;
    color: #b91c1c;
  }
  .node-dates-estimated {
    fill: #b91c1c;
  }
  .node-group.is-highlighted .node-dates-estimated {
    fill: #fecaca;
    color: #fecaca;
  }
  .node-meta-tag {
    font-size: 8.8px;
    font-weight: 600;
    fill: #64748b;
    text-anchor: end;
  }

  /* Top-left '+' icon for hidden ancestors / collapsed branches */
  .plus-corner-btn { cursor: pointer; }
  .plus-corner-bg {
    fill: #ffffff;
    stroke: #94a3b8;
    stroke-width: 1.25;
    transition: fill 0.12s, stroke 0.12s;
  }
  .plus-corner-txt {
    font-size: 12px;
    font-weight: 800;
    fill: #334155;
    text-anchor: middle;
    dominant-baseline: central;
    pointer-events: none;
  }
  .plus-corner-btn:hover .plus-corner-bg {
    fill: var(--teal);
    stroke: var(--teal);
  }
  .plus-corner-btn:hover .plus-corner-txt {
    fill: #ffffff;
  }

  /* Compact round +/− toggle in the white gap below a parent card */
  .fam-toggle-btn { cursor: pointer; }
  .fam-toggle-bg {
    fill: #ffffff;
    stroke: #94a3b8;
    stroke-width: 1.2;
    transition: fill 0.12s, stroke 0.12s;
  }
  .fam-toggle-text {
    font-size: 11px;
    font-weight: 800;
    fill: #475569;
    text-anchor: middle;
    dominant-baseline: central;
    pointer-events: none;
  }
  .fam-toggle-btn:hover .fam-toggle-bg {
    fill: var(--teal);
    stroke: var(--teal);
  }
  .fam-toggle-btn:hover .fam-toggle-text { fill: #ffffff; }

  /* Semantic zoom (< 45%) overview styling */
  .node-overview-group { display: none; }
  .node-status-strip { display: none; }
  svg#tree-svg.zoom-overview .node-detail-group { display: none; }
  svg#tree-svg.zoom-overview .node-overview-group { display: block; }
  svg#tree-svg.zoom-overview .node-status-strip { display: block; }
  svg#tree-svg.zoom-overview .edge-badge-group { display: none; }
  svg#tree-svg.zoom-overview .island-subtitle { display: none; }
  .node-overview-name {
    font-size: 15.5px;
    font-weight: 800;
    fill: #0f172a;
    text-anchor: middle;
    dominant-baseline: central;
  }

  /* ===== Unified geometry layers: edges < cards < badges ===== */
  #layer-edges { z-index: 0; }
  #layer-nodes { z-index: 1; }
  #layer-edge-badges { z-index: 2; }
  .edge-group { cursor: pointer; }
  .edge-hit {
    fill: none;
    stroke: transparent;
    stroke-width: 14;
  }
  .edge-path {
    fill: none;
    stroke: #64748b;
    stroke-width: 1.8;
    stroke-linecap: round;
    stroke-linejoin: round;
    transition: stroke 0.14s, stroke-width 0.14s, opacity 0.14s;
  }
  .edge-marriage {
    fill: none;
    stroke: #64748b;
    stroke-width: 1.8;
    stroke-linecap: round;
    transition: stroke 0.14s, stroke-width 0.14s;
  }
  /* Family stem + bus: always one calm neutral line; only the per-child
     drops carry an evidence status color. */
  .family-neutral { pointer-events: none; }
  .family-neutral-path {
    fill: none;
    stroke: #64748b;
    stroke-width: 1.6;
    stroke-linecap: round;
    stroke-linejoin: round;
  }
  /* Relationship evidence is encoded directly in color, width and dash style.
     Proven and secondary share one calm neutral line; only unverified,
     hypothesis and conflict deviate from it. */
  .edge-path.edge-proven_primary,
  .edge-marriage.edge-proven_primary,
  .edge-path.edge-secondary_only,
  .edge-marriage.edge-secondary_only {
    stroke: #64748b;
    stroke-width: 1.6;
    stroke-dasharray: none;
  }
  .edge-path.edge-unverified,
  .edge-marriage.edge-unverified {
    stroke: #cbd5e1;
    stroke-width: 1;
    stroke-dasharray: 4 4;
  }
  .edge-path.edge-hypothesis,
  .edge-marriage.edge-hypothesis {
    stroke: var(--c-hypothesis);
    stroke-width: 2.1;
    stroke-dasharray: 3 4;
  }
  .edge-path.edge-conflict,
  .edge-marriage.edge-conflict {
    stroke: var(--c-conflict);
    stroke-width: 2;
    stroke-dasharray: 6 3 2 3;
  }
  .marriage-badge-bg {
    fill: #ffffff;
    stroke: #cbd5e1;
    stroke-width: 1.15;
    transition: stroke 0.14s, fill 0.14s;
  }
  .marriage-badge-text {
    font-size: 10.5px;
    font-weight: 700;
    fill: #64748b;
    text-anchor: middle;
    dominant-baseline: central;
  }
  .couple-stem {
    fill: none;
    stroke: var(--line-neutral);
    stroke-width: 1.5;
    stroke-linecap: round;
    transition: stroke 0.14s, stroke-width 0.14s;
  }

  /* Hover & selection highlight on lines */
  .edge-group:hover .edge-path,
  .edge-group.selected .edge-path,
  .edge-group.related-active .edge-path {
    stroke: var(--teal);
    stroke-width: 2.4;
  }
  .edge-group.is-conflict:hover .edge-path,
  .edge-group.is-conflict.selected .edge-path,
  .edge-group.is-conflict.related-active .edge-path {
    stroke: var(--c-conflict);
    stroke-width: 2.8;
  }
  .edge-group.is-hypothesis:hover .edge-path,
  .edge-group.is-hypothesis.selected .edge-path,
  .edge-group.is-hypothesis.related-active .edge-path {
    stroke: var(--c-hypothesis);
    stroke-width: 2.8;
  }
  .edge-group.is-unverified:hover .edge-path,
  .edge-group.is-unverified.selected .edge-path,
  .edge-group.is-unverified.related-active .edge-path {
    stroke: #94a3b8;
    stroke-width: 1.5;
  }
  .edge-group:hover .edge-marriage,
  .edge-group.selected .edge-marriage,
  .edge-group.related-active .edge-marriage,
  .edge-group:hover .couple-stem,
  .edge-group.selected .couple-stem,
  .edge-group.related-active .couple-stem {
    stroke: var(--teal);
    stroke-width: 2.2;
  }
  .edge-group:hover .marriage-badge-bg,
  .edge-group.selected .marriage-badge-bg,
  .edge-group.related-active .marriage-badge-bg {
    stroke: var(--teal);
    fill: var(--teal-soft);
  }
  .edge-group:hover .marriage-badge-text,
  .edge-group.selected .marriage-badge-text,
  .edge-group.related-active .marriage-badge-text {
    fill: var(--teal);
  }
  .edge-group.dimmed { opacity: 0.14; }

  .edge-badge-bg {
    fill: #fee2e2;
    stroke: #dc2626;
    stroke-width: 1.1;
    rx: 8;
    ry: 8;
  }
  .edge-badge-text {
    font-size: 9.5px;
    font-weight: 700;
    fill: #991b1b;
    text-anchor: middle;
    dominant-baseline: central;
  }
  .edge-badge-hyp-bg {
    fill: #fef3c7;
    stroke: #d97706;
    stroke-width: 1.1;
    rx: 8;
    ry: 8;
  }
  .edge-badge-hyp-text {
    font-size: 9.5px;
    font-weight: 700;
    fill: #92400e;
    text-anchor: middle;
    dominant-baseline: central;
  }

  /* ===== List View ===== */
  .list-container {
    display: none;
    flex: 1;
    min-width: 0;
    overflow-y: auto;
    padding: 12px 24px 40px 14px;
    background: var(--bg);
  }
  .list-container.visible { display: block; }
  .list-toolbar {
    max-width: 1100px;
    margin: 0 auto 8px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }
  .list-toolbar-btns {
    display: flex;
    gap: 5px;
  }
  .btn-sm {
    border: 1px solid var(--border-strong);
    background: var(--surface);
    color: var(--text-muted);
    padding: 3px 9px;
    border-radius: 5px;
    font-size: 11px;
    font-weight: 600;
    cursor: pointer;
  }
  .btn-sm:hover {
    border-color: var(--teal);
    color: var(--teal);
    background: var(--teal-soft);
  }
  .list-inner {
    max-width: 1100px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }
  .list-island {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 7px;
    box-shadow: var(--shadow-sm);
    overflow: hidden;
  }
  .list-island-head {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 7px 12px;
    border-bottom: 1px solid var(--border);
    cursor: pointer;
    user-select: none;
  }
  .list-island-title { font-size: 13px; font-weight: 700; color: var(--text); }
  .list-island-sub { font-size: 10.5px; color: var(--text-light); }
  .list-island-count {
    margin-left: auto;
    font-size: 10.5px;
    font-family: var(--font-mono);
    background: #ffffff;
    padding: 1.5px 7px;
    border-radius: 999px;
    border: 1px solid var(--border);
    color: var(--text-muted);
  }
  .list-island-body { padding: 5px 8px 8px; }
  .list-island-body.collapsed { display: none; }

  .tree-node { margin: 0; }
  .tree-row {
    display: flex;
    align-items: center;
    gap: 6px;
    padding: 3px 6px;
    border-radius: 5px;
    cursor: pointer;
    transition: background 0.12s;
    flex-wrap: wrap;
  }
  .tree-row:hover { background: #f1f5f9; }
  .tree-row.selected { background: var(--teal-soft); outline: 1px solid var(--teal-border); }
  .tree-row.match { background: #fef3c7; outline: 1px solid #f59e0b; }
  .tree-row.dimmed { opacity: 0.34; }
  .tree-toggle {
    width: 16px;
    height: 16px;
    border: none;
    background: transparent;
    color: var(--text-muted);
    font-size: 10.5px;
    font-weight: 700;
    cursor: pointer;
    border-radius: 3px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }
  .tree-toggle:hover { background: #e2e8f0; color: var(--text); }
  .tree-leaf-dot { width: 16px; text-align: center; color: #cbd5e1; font-size: 10px; flex-shrink: 0; }
  .tree-name { font-size: 12px; font-weight: 700; color: var(--text); }
  .tree-anchor-star { color: var(--teal); font-weight: 800; }
  .tree-dates { font-size: 11px; color: var(--text-muted); }
  .date-unknown { color: #94a3b8; }
  .tree-gen {
    font-size: 9.5px;
    font-family: var(--font-mono);
    color: var(--text-light);
    background: #f1f5f9;
    padding: 1px 5px;
    border-radius: 4px;
  }
  .tree-kids-pill {
    display: inline-flex;
    align-items: center;
    gap: 2px;
    font-size: 10px;
    font-weight: 700;
    color: var(--teal);
    background: var(--teal-soft);
    border: 1px solid var(--teal-border);
    padding: 0.5px 6px;
    border-radius: 999px;
    cursor: pointer;
  }
  .tree-kids-pill:hover { background: var(--teal); border-color: var(--teal); color: #ffffff; }
  .tree-spouse-chip {
    display: inline-flex;
    align-items: center;
    gap: 3px;
    font-size: 10.5px;
    font-weight: 600;
    color: var(--text-muted);
    background: #ffffff;
    border: 1px solid var(--border-strong);
    padding: 0.5px 6px;
    border-radius: 999px;
    cursor: pointer;
  }
  .tree-spouse-chip:hover { border-color: var(--teal); color: var(--teal); background: var(--teal-soft); }
  .tree-badges { display: inline-flex; align-items: center; gap: 4px; margin-left: auto; }
  .tree-focus-btn {
    border: 1px solid var(--border);
    background: #ffffff;
    color: var(--text-muted);
    font-size: 10px;
    font-weight: 600;
    padding: 1.5px 6px;
    border-radius: 4px;
    cursor: pointer;
  }
  .tree-focus-btn:hover { border-color: var(--teal); color: var(--teal); background: var(--teal-soft); }
  .tree-children {
    margin-left: 15px;
    padding-left: 8px;
    border-left: 1px solid #e2e8f0;
  }
  .tree-children.collapsed { display: none; }

  /* ===== Side-by-Side Collapsible Right Sidebar (340px, Geneanet-style) ===== */
  .sidebar {
    width: 340px;
    flex: 0 0 340px;
    background: var(--surface);
    border-left: 1px solid var(--border);
    display: flex;
    flex-direction: column;
    overflow: hidden;
    transition: width 0.18s ease, flex-basis 0.18s ease;
    z-index: 20;
  }
  .sidebar.collapsed {
    width: 0;
    flex-basis: 0;
    border-left: none;
  }

  .sidebar-header {
    padding: 10px 12px 9px;
    border-bottom: 1px solid var(--border);
    background: #ffffff;
    flex-shrink: 0;
  }
  .sidebar-header-top {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 6px;
  }
  .sidebar-title {
    margin: 0;
    font-size: 14.5px;
    font-weight: 700;
    line-height: 1.22;
    color: var(--text);
  }
  .sidebar-subtitle {
    margin-top: 2px;
    font-size: 10.5px;
    color: var(--text-light);
    font-family: var(--font-mono);
    word-break: break-all;
  }
  .sidebar-meta-row {
    display: flex;
    align-items: center;
    gap: 4px;
    flex-wrap: wrap;
    margin-top: 6px;
  }
  .sidebar-actions {
    display: flex;
    gap: 5px;
    margin-top: 7px;
  }
  .sidebar-action-btn {
    flex: 1;
    border: 1px solid var(--border-strong);
    background: var(--surface-subtle);
    color: var(--text-muted);
    padding: 3.5px 6px;
    border-radius: 5px;
    font-size: 10.8px;
    font-weight: 600;
    cursor: pointer;
    text-align: center;
  }
  .sidebar-action-btn:hover {
    border-color: var(--teal);
    color: var(--teal);
    background: var(--teal-soft);
  }
  .sidebar-action-btn.primary {
    background: var(--teal-soft);
    border-color: var(--teal-border);
    color: var(--teal);
  }

  .sidebar-body {
    flex: 1;
    overflow-y: auto;
    padding: 9px 12px 14px;
  }

  /* Bottom Geneanet two-tab footer: Individual | Family */
  .sidebar-footer {
    display: flex;
    border-top: 1px solid var(--border);
    background: var(--surface-subtle);
    flex-shrink: 0;
  }
  .sidebar-tab-btn {
    flex: 1;
    border: none;
    background: transparent;
    padding: 8px 6px;
    font-size: 12px;
    font-weight: 700;
    color: var(--text-muted);
    cursor: pointer;
    border-top: 3px solid transparent;
    transition: color 0.15s, background 0.15s, border-color 0.15s;
  }
  .sidebar-tab-btn:hover {
    color: var(--text);
    background: #f1f5f9;
  }
  .sidebar-tab-btn.active {
    color: var(--teal);
    background: #ffffff;
    border-top-color: var(--teal);
  }
  .sidebar-footer.hidden { display: none; }

  /* Sidebar content components */
  .sb-section { margin-bottom: 10px; }
  .sb-section-label {
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--text-light);
    margin: 0 0 5px;
  }

  /* Generation strip */
  .gen-strip {
    padding: 6px 8px;
    border-radius: 5px;
    background: var(--surface-subtle);
    border: 1px solid var(--border);
    font-size: 11px;
    line-height: 1.35;
    color: var(--text-muted);
  }
  .gen-strip.anchor {
    background: var(--teal-soft);
    border-color: var(--teal-border);
    color: var(--teal-dark);
  }

  /* Estimated birth remains visibly separate from structured vital events. */
  .estimated-birth-panel {
    padding: 7px 8px;
    border: 1px solid #fecaca;
    border-radius: 5px;
    background: #fff7f7;
  }
  .estimated-birth-value {
    font-size: 12px;
    font-weight: 700;
  }
  .estimated-birth-basis {
    margin-top: 4px;
    font-size: 11px;
    line-height: 1.4;
    color: var(--text-muted);
  }

  /* Geneanet Individual Events List */
  .ev-list {
    display: flex;
    flex-direction: column;
    border-top: 1px solid #f1f5f9;
  }
  .ev-row {
    padding: 5px 0;
    border-bottom: 1px solid #f1f5f9;
  }
  .ev-row-head {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 6px;
  }
  .ev-type-lbl {
    font-size: 11.5px;
    font-weight: 700;
    color: var(--teal);
    flex-shrink: 0;
  }
  .ev-date-val {
    font-size: 11.5px;
    font-weight: 700;
    color: var(--text);
    text-align: right;
  }
  .ev-date-val.empty {
    font-weight: 400;
    font-style: italic;
    color: #94a3b8;
  }
  .ev-place {
    font-size: 11px;
    color: var(--text-muted);
    margin-top: 1px;
  }
  .ev-raw {
    font-size: 10px;
    color: var(--text-light);
    font-style: italic;
    margin-top: 1.5px;
    line-height: 1.3;
  }
  .ev-meta {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 5px;
    margin-top: 3px;
    flex-wrap: wrap;
  }
  .ev-src-short {
    font-size: 9.5px;
    font-family: var(--font-mono);
    color: var(--text-light);
    word-break: break-word;
  }

  /* Dark Teal Notities Block (Geneanet-style) */
  .notes-panel {
    border: 1px solid var(--border);
    border-radius: 6px;
    overflow: hidden;
    background: #ffffff;
  }
  .notes-panel-header {
    background: var(--teal);
    color: #ffffff;
    padding: 5px 9px;
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.01em;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .notes-panel-body {
    padding: 8px 9px;
    font-size: 11.3px;
    line-height: 1.42;
    color: var(--text-muted);
  }
  .notes-text {
    margin-bottom: 8px;
    white-space: pre-wrap;
  }
  .notes-variants {
    font-size: 10.5px;
    color: var(--text-muted);
    background: var(--surface-subtle);
    padding: 5px 7px;
    border-radius: 4px;
    margin-bottom: 8px;
    border: 1px solid var(--border);
  }
  .notes-sources-title {
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--teal);
    margin: 4px 0 5px;
  }

  /* Compact Family mini-cards (no avatars, subtle colored left status bar) */
  .fam-card {
    display: flex;
    align-items: center;
    gap: 7px;
    width: 100%;
    text-align: left;
    padding: 5px 8px;
    margin-bottom: 4px;
    border: 1px solid var(--border);
    border-left-width: 3px;
    border-radius: 5px;
    background: var(--surface-subtle);
    cursor: pointer;
    transition: border-color 0.12s, background 0.12s;
  }
  .fam-card:hover {
    border-color: var(--teal);
    background: var(--teal-soft);
  }
  .fam-card.static { cursor: default; }
  .fam-card.static:hover { border-color: var(--border); background: var(--surface-subtle); }
  .fam-info {
    flex: 1;
    min-width: 0;
  }
  .fam-role {
    font-size: 9.5px;
    font-weight: 700;
    text-transform: uppercase;
    color: var(--teal);
    letter-spacing: 0.03em;
  }
  .fam-name {
    font-size: 11.8px;
    font-weight: 700;
    color: var(--text);
    line-height: 1.22;
  }
  .fam-sub {
    font-size: 10.5px;
    color: var(--text-muted);
    margin-top: 1px;
  }

  /* Badges */
  .badge {
    display: inline-flex;
    align-items: center;
    gap: 3px;
    padding: 1px 6px;
    border-radius: 999px;
    font-size: 9.8px;
    font-weight: 600;
    white-space: nowrap;
  }
  .badge-proven_primary { background: var(--c-proven-bg); color: var(--c-proven); }
  .badge-secondary_only { background: var(--c-secondary-bg); color: var(--c-secondary); }
  .badge-unverified { background: var(--c-unverified-bg); color: var(--c-unverified); border: 1px dashed #cbd5e1; }
  .badge-hypothesis { background: var(--c-hypothesis-bg); color: #92400e; }
  .badge-conflict { background: var(--c-conflict-bg); color: var(--c-conflict); }
  .badge-primary { background: #dcfce7; color: #166534; }
  .badge-secondary { background: #dbeafe; color: #1e40af; }
  .badge-manuscript { background: #f3e8ff; color: #6b21a8; }
  .badge-online_database { background: #f1f5f9; color: #475569; }
  .badge-dna { background: #fce7f3; color: #9d174d; }
  .badge-legacy_import { background: var(--c-legacy-bg); color: var(--c-legacy); border: 1px dashed #cbd5e1; }
  .badge-island { background: #f1f5f9; color: #334155; border: 1px solid #e2e8f0; }

  /* Source cards inside Notities */
  .source-item {
    border: 1px solid var(--border);
    border-radius: 5px;
    padding: 5px 7px;
    margin-bottom: 4px;
    background: #ffffff;
    font-size: 10.8px;
  }
  .source-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 6px;
    margin-bottom: 2px;
    flex-wrap: wrap;
  }
  .source-id {
    font-family: var(--font-mono);
    font-size: 10.5px;
    font-weight: 700;
    color: var(--text);
    word-break: break-all;
  }
  .source-title { color: var(--text-muted); font-size: 11px; line-height: 1.35; }
  .source-legacy-note {
    margin-top: 3px;
    color: var(--c-legacy);
    font-size: 10px;
    font-style: italic;
  }
  .source-loc { margin-top: 2px; font-size: 10.5px; color: var(--teal-dark); font-weight: 600; }
  .source-path {
    margin-top: 2px;
    font-family: var(--font-mono);
    font-size: 9.5px;
    color: var(--text-light);
    word-break: break-all;
  }

  /* Claim & side-by-side positions */
  .claim-card {
    border: 1px solid var(--border);
    border-radius: 7px;
    padding: 9px 10px;
    margin-bottom: 8px;
    background: #ffffff;
  }
  .claim-card.conflict { border-color: #fca5a5; background: #fff5f5; }
  .claim-card.hypothesis { border-color: #fcd34d; background: #fffbeb; }
  .claim-statement {
    font-size: 11.8px;
    font-weight: 600;
    margin: 5px 0 7px;
    line-height: 1.4;
  }
  .positions-grid {
    display: flex;
    flex-direction: column;
    gap: 6px;
    margin-top: 6px;
  }
  .position-card {
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 7px 8px;
    font-size: 11px;
    line-height: 1.38;
  }
  .position-label {
    font-weight: 700;
    font-size: 10.8px;
    color: var(--text);
    margin-bottom: 3px;
    padding-bottom: 2px;
    border-bottom: 1px solid #f1f5f9;
  }
  .position-ev {
    margin-top: 5px;
    padding-top: 4px;
    border-top: 1px dashed #e2e8f0;
    font-size: 10px;
    color: var(--text-muted);
  }
  .resolution-box {
    margin-top: 6px;
    padding: 6px 8px;
    background: rgba(255,255,255,0.88);
    border-left: 3px solid var(--teal);
    font-size: 10.8px;
    color: var(--text-muted);
  }
</style>
</head>
<body>
<div class="app">
  <header class="topbar">
    <div class="topbar-main">
      <div class="brand">
        <div class="brand-mark">Sp</div>
        <div class="brand-text">
          <div class="brand-title">Springorum</div>
          <div class="brand-sub" id="meta-summary">Laden…</div>
        </div>
      </div>

      <nav class="mode-tabs" id="mode-tabs" role="tablist" aria-label="Hoofdweergave">
        <button class="mode-tab active" data-mode="focus" role="tab" title="Focus-stamboom (2 generaties omhoog en omlaag)">Stamboom</button>
        <button class="mode-tab" data-mode="list" role="tab" title="Compacte verticaal ingesprongen boomlijst">Lijst</button>
        <button class="mode-tab" data-mode="canvas" role="tab" title="Volledige kaart met alle eilanden en orthogonale lijnen">Volledige kaart</button>
      </nav>

      <div class="topbar-right">
        <div class="search-wrap">
          <input id="search-input" class="search-input" type="text" placeholder="Zoek op naam of jaartal…" autocomplete="off">
          <button id="search-clear" class="search-clear" title="Wis zoekopdracht">&times;</button>
          <div id="search-results" class="search-results"></div>
        </div>
        <button class="details-toggle-btn active" id="btn-toggle-sidebar" title="Toon of verberg het detailpaneel">Details</button>
      </div>
    </div>

    <div class="subbar">
      <div class="island-nav" id="island-nav" title="Spring direct naar eiland"></div>
      <div class="legend" id="legend-bar" title="Klik om bewijsstatussen te filteren; tellers inclusief ouder-, partner- en claimlijnen"></div>
    </div>
  </header>

  <main class="workspace">
    <div class="stage-wrap" id="stage-wrap">
      <div class="canvas-container" id="canvas-container">
        <!-- Vertical floating toolbar top-left (Geneanet-style) -->
        <div class="floating-tools" id="floating-tools">
          <button class="ftool-btn" id="btn-zoom-in" title="Inzoomen">+</button>
          <div class="zoom-readout" id="zoom-readout" title="Huidig zoomniveau (< 45% = overzichtsmodus)">100%</div>
          <button class="ftool-btn" id="btn-zoom-out" title="Uitzoomen">−</button>
          <div class="ftool-sep"></div>
          <button class="ftool-btn small-txt" id="btn-fit" title="Passend in venster">⊡</button>
          <div class="ftool-sep" id="ftool-sep-branch"></div>
          <button class="ftool-btn small-txt" id="btn-expand-all" title="Alle takken uitklappen">⊞</button>
          <button class="ftool-btn small-txt" id="btn-collapse-all" title="Subtakken inklappen">⊟</button>
        </div>

        <div class="focus-bar" id="focus-bar">
          <button class="focus-back-btn" id="focus-back-btn" disabled title="Vorige focuspersoon">← Terug</button>
          <div class="focus-crumbs" id="focus-crumbs"></div>
          <span class="focus-scope-pill" id="focus-scope-pill">2 gen. omhoog · 2 gen. omlaag</span>
        </div>

        <svg id="tree-svg" xmlns="http://www.w3.org/2000/svg">
          <g id="viewport"></g>
        </svg>

        <div class="canvas-hint" id="canvas-hint">Sleep om te pannen · Scroll om te zoomen · Klik kaart om te focussen</div>
      </div>

      <div class="list-container" id="list-container">
        <div class="list-toolbar">
          <span style="font-size:12px;color:var(--text-muted);font-weight:600;">Boomoverzicht per eiland</span>
          <div class="list-toolbar-btns">
            <button class="btn-sm" id="list-expand-all">Alles uitklappen</button>
            <button class="btn-sm" id="list-collapse-all">Subtakken inklappen</button>
          </div>
        </div>
        <div class="list-inner" id="list-inner"></div>
      </div>

      <button class="sidebar-divider-tab" id="sidebar-divider-tab" title="Zijpaneel verbergen">»</button>
    </div>

    <aside class="sidebar" id="sidebar">
      <div class="sidebar-header">
        <div class="sidebar-header-top">
          <div style="min-width:0;flex:1;">
            <h2 class="sidebar-title" id="sidebar-title">Details</h2>
            <div class="sidebar-subtitle" id="sidebar-subtitle"></div>
          </div>
        </div>
        <div class="sidebar-meta-row" id="sidebar-meta-row"></div>
        <div class="sidebar-actions" id="sidebar-actions"></div>
      </div>
      <div class="sidebar-body" id="sidebar-body"></div>
      <div class="sidebar-footer" id="sidebar-footer">
        <button class="sidebar-tab-btn active" data-sbtab="individual">Individual</button>
        <button class="sidebar-tab-btn" data-sbtab="family">Family</button>
      </div>
    </aside>
  </main>
</div>

<script>
const DATA = __DATA_JSON__;

const STATUS_META = {
  proven_primary: { label: "Primair bewezen", short: "primair", color: "#15803d", edgeColor: "#64748b", edgeWidth: 1.6, dash: "" },
  secondary_only: { label: "Secundair", short: "secundair", color: "#1d4ed8", edgeColor: "#64748b", edgeWidth: 1.6, dash: "" },
  unverified: { label: "Ruwe schets — nog te verifiëren", short: "nog te verifiëren", color: "#64748b", edgeColor: "#cbd5e1", edgeWidth: 1, dash: "4 4" },
  hypothesis: { label: "Hypothese", short: "hypothese", color: "#d97706", edgeColor: "#d97706", edgeWidth: 2.1, dash: "3 4" },
  conflict: { label: "Conflict", short: "conflict", color: "#dc2626", edgeColor: "#dc2626", edgeWidth: 2, dash: "6 3 2 3" },
};

const SOURCE_TYPE_LABEL = {
  primary: "Primair",
  secondary: "Secundair",
  manuscript: "Manuscript",
  online_database: "Website",
  dna: "DNA",
  legacy_import: "Legacy-import (geen bewijs)",
};

const EVENT_TYPE_LABEL = {
  birth: "Geboorte",
  baptism: "Doop",
  marriage: "Huwelijk",
  death: "Overlijden",
  burial: "Begrafenis",
  mention: "Vermelding",
  will: "Testament",
  office: "Ambt",
  property: "Bezit / Akte",
  other: "Overig",
};

const SIDEBAR_STORAGE_KEY = "springorum_sidebar_open";

function loadSidebarOpenPref() {
  try {
    const v = window.localStorage.getItem(SIDEBAR_STORAGE_KEY);
    if (v === "0" || v === "false") return false;
  } catch (e) {
    // Ignore storage errors under strict file:// settings
  }
  return true; // Default: open
}

function saveSidebarOpenPref(isOpen) {
  try {
    window.localStorage.setItem(SIDEBAR_STORAGE_KEY, isOpen ? "1" : "0");
  } catch (e) {
    // Ignore storage errors
  }
}

const DEFAULT_FOCUS_ID = DATA.persons["reinhard_springorum_1593"]
  ? "reinhard_springorum_1593"
  : Object.keys(DATA.persons)[0];

const state = {
  viewMode: "focus", // "focus" | "list" | "canvas"
  focusId: DEFAULT_FOCUS_ID,
  anchorId: DEFAULT_FOCUS_ID,
  focusHistory: [],
  activeStatuses: new Set(["proven_primary", "secondary_only", "unverified", "hypothesis", "conflict"]),
  collapsed: new Set(),
  listCollapsed: new Set(),
  listCollapsedIslands: new Set(),
  canvasInitialized: false,
  sidebarOpen: loadSidebarOpenPref(),
  sidebarTab: "individual", // "individual" | "family"
  selectedType: "person", // "person" | "edge"
  selectedId: DEFAULT_FOCUS_ID,
  searchQuery: "",
  matchedPersonIds: new Set(),
  transform: { x: 40, y: 40, k: 0.9 },
  layout: null,
};

// ===== Adjacency & Lookups =====
const allParentsByChild = {};
const allChildrenByParent = {};
const allSpousesOf = {};
const childrenByParent = {};
const nonConflictParentsByChild = {};
const spouseEdgeByPair = {};
const spousesByPrimary = {};
const marriageEventsByPerson = {};

function comparePersonsChrono(a, b) {
  const ka = (a && a.birth_sort_key) || [2, "9999-99-99", a ? a.id : ""];
  const kb = (b && b.birth_sort_key) || [2, "9999-99-99", b ? b.id : ""];
  if (ka[0] !== kb[0]) return ka[0] - kb[0];
  if (ka[1] !== kb[1]) return ka[1].localeCompare(kb[1]);
  return ka[2].localeCompare(kb[2]);
}

Object.keys(DATA.persons).forEach(pid => {
  childrenByParent[pid] = [];
  nonConflictParentsByChild[pid] = [];
  spousesByPrimary[pid] = [];
  allParentsByChild[pid] = [];
  allChildrenByParent[pid] = [];
  allSpousesOf[pid] = [];
  marriageEventsByPerson[pid] = [];
});

Object.values(DATA.events).forEach(ev => {
  if (ev.event_type === "marriage") {
    (ev.person_ids || []).forEach(pid => {
      if (marriageEventsByPerson[pid]) marriageEventsByPerson[pid].push(ev);
    });
  }
});
Object.keys(marriageEventsByPerson).forEach(pid => {
  marriageEventsByPerson[pid].sort((a, b) =>
    String((a.date && a.date.value) || "9999").localeCompare(String((b.date && b.date.value) || "9999"))
  );
});

DATA.edges.forEach(e => {
  if (e.edge_type === "parent_child") {
    if (!allChildrenByParent[e.source].includes(e.target)) allChildrenByParent[e.source].push(e.target);
    if (!allParentsByChild[e.target].includes(e.source)) allParentsByChild[e.target].push(e.source);
    if (e.status !== "conflict") {
      if (!childrenByParent[e.source].includes(e.target)) childrenByParent[e.source].push(e.target);
      if (!nonConflictParentsByChild[e.target].includes(e.source)) nonConflictParentsByChild[e.target].push(e.source);
    }
  } else if (e.edge_type === "spouse") {
    spouseEdgeByPair[`${e.source}__${e.target}`] = e;
    spouseEdgeByPair[`${e.target}__${e.source}`] = e;
    if (!allSpousesOf[e.source].includes(e.target)) allSpousesOf[e.source].push(e.target);
    if (!allSpousesOf[e.target].includes(e.source)) allSpousesOf[e.target].push(e.source);
    if (DATA.persons[e.target] && DATA.persons[e.target].is_spouse_node && DATA.persons[e.target].partner_of === e.source) {
      if (!spousesByPrimary[e.source].includes(e.target)) spousesByPrimary[e.source].push(e.target);
    }
  }
});

Object.keys(childrenByParent).forEach(pid => {
  childrenByParent[pid].sort((aId, bId) => comparePersonsChrono(DATA.persons[aId], DATA.persons[bId]));
  allChildrenByParent[pid].sort((aId, bId) => comparePersonsChrono(DATA.persons[aId], DATA.persons[bId]));
});

function initDefaultCanvasCollapse() {
  state.collapsed.clear();
  Object.values(DATA.persons).forEach(p => {
    if (!p.is_spouse_node && p.gen_row >= 5 && (childrenByParent[p.id] || []).length > 0) {
      state.collapsed.add(p.id);
    }
  });
}

function getDescendants(pid) {
  const seen = new Set();
  const stack = [...(childrenByParent[pid] || [])];
  while (stack.length) {
    const cur = stack.pop();
    if (!seen.has(cur)) {
      seen.add(cur);
      (childrenByParent[cur] || []).forEach(ch => stack.push(ch));
      (spousesByPrimary[cur] || []).forEach(sp => seen.add(sp));
    }
  }
  return seen;
}

function getHiddenPersons() {
  const hidden = new Set();
  let changed = true;
  while (changed) {
    changed = false;
    for (const pid of Object.keys(DATA.persons)) {
      if (hidden.has(pid)) continue;
      const p = DATA.persons[pid];
      if (p.is_spouse_node && p.partner_of) {
        if (hidden.has(p.partner_of)) {
          hidden.add(pid);
          changed = true;
        }
        continue;
      }
      const pars = nonConflictParentsByChild[pid] || [];
      if (pars.length === 0) continue;
      const lineagePars = pars.filter(parId => !(DATA.persons[parId] && DATA.persons[parId].is_spouse_node));
      const checkPars = lineagePars.length ? lineagePars : pars;
      if (checkPars.every(par => state.collapsed.has(par) || hidden.has(par))) {
        hidden.add(pid);
        changed = true;
      }
    }
  }
  return hidden;
}

// ===== Compact Geneanet Card Geometry (no avatars, dense & airy) =====
const CARD_W = 216;
const CARD_H = 68;
const COL_GAP = 26;
const SPOUSE_GAP = 26;
const ROW_H = 132;
const ISLAND_PAD_X = 22;
const ISLAND_PAD_TOP = 48;
const ISLAND_PAD_BOT = 24;
const ISLAND_GAP = 72;
const LEFT_AXIS_W = 76;

// ===== Single generation model: partner groups + deterministic BFS =====
const GENERATION_STATUS_RANK = {
  proven_primary: 0,
  secondary_only: 1,
  unverified: 2,
  hypothesis: 3,
};
const GENERATION_RANK_STATUS = ["proven_primary", "secondary_only", "unverified", "hypothesis"];

function computeGenerationModel(anchorId) {
  const ids = Object.keys(DATA.persons).sort();
  const parent = Object.fromEntries(ids.map(pid => [pid, pid]));

  function find(pid) {
    let root = pid;
    while (parent[root] !== root) root = parent[root];
    while (parent[pid] !== pid) {
      const next = parent[pid];
      parent[pid] = root;
      pid = next;
    }
    return root;
  }

  function union(a, b) {
    const ra = find(a);
    const rb = find(b);
    if (ra === rb) return;
    const keep = ra < rb ? ra : rb;
    const drop = ra < rb ? rb : ra;
    parent[drop] = keep;
  }

  // Partners are generation-equivalent. Union-find makes that invariant explicit,
  // including persons with more than one recorded partner.
  DATA.edges.forEach(e => {
    if (e.edge_type === "spouse" && e.status !== "conflict" && DATA.persons[e.source] && DATA.persons[e.target]) {
      union(e.source, e.target);
    }
  });

  const groups = {};
  ids.forEach(pid => {
    const rep = find(pid);
    if (!groups[rep]) groups[rep] = [];
    groups[rep].push(pid);
  });
  Object.values(groups).forEach(members => members.sort());

  const groupRank = Object.fromEntries(Object.keys(groups).map(rep => [rep, 0]));
  DATA.edges.forEach(e => {
    if (e.edge_type !== "spouse" || e.status === "conflict") return;
    const rep = find(e.source);
    const rank = GENERATION_STATUS_RANK[e.status] ?? 2;
    groupRank[rep] = Math.max(groupRank[rep], rank);
  });

  const adjacency = {};
  const conflicts = [];
  Object.keys(groups).forEach(rep => { adjacency[rep] = []; });
  DATA.edges.forEach(e => {
    if (e.edge_type !== "parent_child" || e.status === "conflict") return;
    if (!DATA.persons[e.source] || !DATA.persons[e.target]) return;
    const parentGroup = find(e.source);
    const childGroup = find(e.target);
    if (parentGroup === childGroup) {
      conflicts.push({ type: "partner-parent-cycle", edgeId: e.id, source: e.source, target: e.target });
      return;
    }
    const status = e.status || "unverified";
    adjacency[parentGroup].push({ to: childGroup, delta: 1, status, edgeId: e.id });
    adjacency[childGroup].push({ to: parentGroup, delta: -1, status, edgeId: e.id });
  });
  Object.values(adjacency).forEach(links => {
    links.sort((a, b) => a.to.localeCompare(b.to) || a.edgeId.localeCompare(b.edgeId) || a.delta - b.delta);
  });

  const anchorGroup = find(anchorId);
  const unseen = new Set(Object.keys(groups).sort());
  const model = { anchorId, anchorGroup, persons: {}, components: [], conflicts };

  while (unseen.size) {
    const start = unseen.values().next().value;
    const component = new Set([start]);
    const stack = [start];
    while (stack.length) {
      const current = stack.pop();
      (adjacency[current] || []).forEach(link => {
        if (!component.has(link.to)) {
          component.add(link.to);
          stack.push(link.to);
        }
      });
    }
    component.forEach(rep => unseen.delete(rep));

    let localAnchor = component.has(anchorGroup) ? anchorGroup : null;
    if (!localAnchor) {
      const islandAnchor = DATA.islands
        .map(isl => isl.anchor_id)
        .find(pid => pid && DATA.persons[pid] && component.has(find(pid)));
      if (islandAnchor) localAnchor = find(islandAnchor);
    }
    if (!localAnchor) localAnchor = [...component].sort()[0];

    const isLocal = localAnchor !== anchorGroup;
    const rows = new Map([[localAnchor, 0]]);
    const ranks = new Map([[localAnchor, groupRank[localAnchor] || 0]]);
    const queue = [localAnchor];
    for (let index = 0; index < queue.length; index++) {
      const current = queue[index];
      (adjacency[current] || []).forEach(link => {
        if (!component.has(link.to)) return;
        const candidateRow = rows.get(current) + link.delta;
        const candidateRank = Math.max(
          ranks.get(current),
          GENERATION_STATUS_RANK[link.status] ?? 2,
          groupRank[link.to] || 0
        );
        if (!rows.has(link.to)) {
          rows.set(link.to, candidateRow);
          ranks.set(link.to, candidateRank);
          queue.push(link.to);
        } else if (rows.get(link.to) !== candidateRow) {
          conflicts.push({
            type: "generation-constraint",
            edgeId: link.edgeId,
            from: current,
            to: link.to,
            expected: candidateRow,
            actual: rows.get(link.to),
          });
        }
      });
    }

    const anchorName = DATA.persons[anchorId] ? DATA.persons[anchorId].display_name : anchorId;
    const localAnchorName = DATA.persons[groups[localAnchor][0]]
      ? DATA.persons[groups[localAnchor][0]].display_name
      : localAnchor;
    rows.forEach((row, rep) => {
      const rank = ranks.get(rep) || 0;
      const estimated = rank >= 2;
      const weakest = GENERATION_RANK_STATUS[Math.min(rank, 3)];
      groups[rep].forEach(pid => {
        const baseLabel = `Gen. ${estimated ? "~" : ""}${row}`;
        model.persons[pid] = {
          row,
          rank,
          estimated,
          local: isLocal,
          anchor: localAnchor,
          label: baseLabel,
          tooltipLabel: `${baseLabel}${isLocal ? " (lok.)" : ""}`,
          basis: isLocal
            ? `Lokale BFS vanaf ${localAnchorName}; geen topologische verbinding met ${anchorName}.`
            : (pid === anchorId
              ? `Gekozen viewer-anker: ${anchorName}.`
              : `BFS vanaf ${anchorName}; zwakste schakel: ${weakest}.`),
          generationConflict: false,
        };
      });
    });
    model.components.push({ anchor: localAnchor, local: isLocal, groups: component.size });
  }

  const conflictEdgeIds = {};
  conflicts.forEach(conflict => {
    const involved = conflict.type === "partner-parent-cycle"
      ? [conflict.source, conflict.target]
      : [conflict.from, conflict.to];
    involved.forEach(pid => {
      const rep = find(pid);
      (groups[rep] || []).forEach(member => {
        if (!conflictEdgeIds[member]) conflictEdgeIds[member] = new Set();
        conflictEdgeIds[member].add(conflict.edgeId);
      });
    });
  });
  Object.entries(conflictEdgeIds).forEach(([pid, edgeIds]) => {
    const item = model.persons[pid];
    if (!item) return;
    item.generationConflict = true;
    item.label += " ⚠";
    item.tooltipLabel += " ⚠";
    item.basis += ` Generatieconflict via ${[...edgeIds].sort().join(", ")}.`;
  });
  return model;
}

function rebuildGenerationModel(anchorId) {
  const model = computeGenerationModel(anchorId);
  Object.entries(model.persons).forEach(([pid, generation]) => {
    const person = DATA.persons[pid];
    person.gen_row = generation.row;
    person.gen_label = generation.label;
    person.gen_tooltip_label = generation.tooltipLabel;
    person.gen_is_estimated = generation.estimated;
    person.generation_basis = generation.basis;
    person.generation_conflict = generation.generationConflict;
    person.generation_anchor = generation.anchor;
    person.generation_local = generation.local;
  });
  state.anchorId = anchorId;
  DATA.generationModel = model;
  return model;
}

function getGenerationRows() {
  return Object.fromEntries(Object.entries(DATA.persons).map(([pid, person]) => [pid, person.gen_row]));
}

function computeLayout() {
  const hidden = getHiddenPersons();
  const visiblePersons = Object.values(DATA.persons).filter(p => !hidden.has(p.id));
  const visibleIds = new Set(visiblePersons.map(p => p.id));
  const genRows = getGenerationRows();

  const allRows = visiblePersons.map(p => genRows[p.id]);
  const minRow = allRows.length ? Math.min(...allRows) : -6;
  const maxRow = allRows.length ? Math.max(...allRows) : 4;

  const nodePos = {};
  // Positioning-only spouse anchors; rendered edges derive from nodeBoxes.
  const coupleMidpoints = {};
  const islandBoxes = [];
  let cursorX = LEFT_AXIS_W + 24;

  for (const isl of DATA.islands) {
    const members = visiblePersons.filter(p => p.island === isl.id);
    if (!members.length) continue;

    const byRow = {};
    members.forEach(m => {
      const genRow = genRows[m.id];
      if (!byRow[genRow]) byRow[genRow] = [];
      byRow[genRow].push(m);
    });
    const rows = Object.keys(byRow).map(Number).sort((a, b) => a - b);

    const unitsByRow = {};
    const rowWidths = {};

    rows.forEach(r => {
      const rowSet = new Set(byRow[r].map(m => m.id));
      const attached = new Set();
      const units = [];
      const rowSorted = [...byRow[r]].sort((a, b) => {
        if (a.id === state.anchorId) return -1;
        if (b.id === state.anchorId) return 1;
        if (a.is_spouse_node !== b.is_spouse_node) return a.is_spouse_node ? 1 : -1;
        return comparePersonsChrono(a, b);
      });

      // A partner group is one layout unit even when both partners have their
      // own parents. This keeps every marriage and family stem in a real gap
      // between adjacent cards instead of routing through intervening cards.
      rowSorted.forEach(m => {
        if (attached.has(m.id)) return;
        attached.add(m.id);
        const partners = (allSpousesOf[m.id] || [])
          .filter(spId => rowSet.has(spId) && !attached.has(spId))
          .map(spId => {
            attached.add(spId);
            return DATA.persons[spId];
          });
        const unitMembers = [m, ...partners];
        const width = unitMembers.length * CARD_W + (unitMembers.length - 1) * SPOUSE_GAP;
        units.push({ primary: m, members: unitMembers, width });
      });

      unitsByRow[r] = units;
      rowWidths[r] = units.reduce((acc, u) => acc + u.width, 0) + Math.max(0, units.length - 1) * COL_GAP;
    });

    const innerW = Math.max(...rows.map(r => rowWidths[r]), 280);
    const boxW = innerW + ISLAND_PAD_X * 2;
    const islMinRow = Math.min(...rows);
    const islMaxRow = Math.max(...rows);
    const topY = (islMinRow - minRow) * ROW_H + 26;
    const botY = (islMaxRow - minRow) * ROW_H + 26 + ISLAND_PAD_TOP + CARD_H + ISLAND_PAD_BOT;

    rows.forEach(r => {
      const units = unitsByRow[r];
      function parentAnchorX(u) {
        const pars = (nonConflictParentsByChild[u.primary.id] || []).filter(pid => nodePos[pid] && visibleIds.has(pid));
        if (!pars.length) return null;
        if (pars.length >= 2) {
          for (const a of pars) {
            for (const b of pars) {
              if (a !== b && coupleMidpoints[`${a}__${b}`]) return coupleMidpoints[`${a}__${b}`].x;
            }
          }
        }
        return pars.reduce((acc, pid) => acc + nodePos[pid].cx, 0) / pars.length;
      }

      units.sort((ua, ub) => {
        if (ua.primary.id === state.anchorId) return -1;
        if (ub.primary.id === state.anchorId) return 1;
        const pa = parentAnchorX(ua);
        const pb = parentAnchorX(ub);
        if (pa !== null && pb !== null && Math.abs(pa - pb) > 1) return pa - pb;
        if (pa !== null && pb === null) return -1;
        if (pa === null && pb !== null) return 1;
        return comparePersonsChrono(ua.primary, ub.primary);
      });

      const rowW = rowWidths[r];
      const minStartX = cursorX + ISLAND_PAD_X;
      const maxStartX = cursorX + ISLAND_PAD_X + innerW - rowW;
      const anchoredXs = units.map(parentAnchorX).filter(x => x !== null);
      let startX = minStartX + (innerW - rowW) / 2;
      if (anchoredXs.length === units.length && anchoredXs.length > 0) {
        const meanParentX = anchoredXs.reduce((a, b) => a + b, 0) / anchoredXs.length;
        startX = Math.max(minStartX, Math.min(maxStartX, meanParentX - rowW / 2));
      }

      const y = (r - minRow) * ROW_H + 26 + ISLAND_PAD_TOP;
      let ux = startX;
      units.forEach(u => {
        let mx = ux;
        u.members.forEach((m, idx) => {
          nodePos[m.id] = { x: mx, y, cx: mx + CARD_W / 2, cy: y + CARD_H / 2 };
          if (idx > 0) {
            const primaryId = u.primary.id;
            const prevPos = nodePos[u.members[idx - 1].id];
            const mid = {
              x: (prevPos.x + CARD_W + mx) / 2,
              y: y + CARD_H / 2,
              primaryId,
              spouseId: m.id,
            };
            coupleMidpoints[`${primaryId}__${m.id}`] = mid;
            coupleMidpoints[`${m.id}__${primaryId}`] = mid;
          }
          mx += CARD_W + SPOUSE_GAP;
        });
        ux += u.width + COL_GAP;
      });
    });

    islandBoxes.push({
      ...isl,
      x: cursorX,
      y: topY,
      w: boxW,
      h: botY - topY,
      count: members.length,
    });
    cursorX += boxW + ISLAND_GAP;
  }

  return {
    mode: "canvas",
    hidden,
    nodePos,
    coupleMidpoints,
    islandBoxes,
    minRow,
    maxRow,
    totalW: cursorX + 40,
    totalH: (maxRow - minRow + 1) * ROW_H + 130,
  };
}

function computeFocusSubset(focusId) {
  const included = new Set();
  if (!focusId || !DATA.persons[focusId]) return included;

  const addWithSpouses = pid => {
    if (!pid || !DATA.persons[pid]) return;
    included.add(pid);
    (allSpousesOf[pid] || []).forEach(sp => included.add(sp));
  };

  addWithSpouses(focusId);

  const genUp1 = new Set();
  (allParentsByChild[focusId] || []).forEach(par => {
    genUp1.add(par);
    addWithSpouses(par);
  });
  genUp1.forEach(par => {
    (allParentsByChild[par] || []).forEach(gp => addWithSpouses(gp));
  });

  const focusAndSpouses = [focusId, ...(allSpousesOf[focusId] || [])];
  const genDown1 = new Set();
  focusAndSpouses.forEach(pid => {
    (allChildrenByParent[pid] || []).forEach(ch => {
      genDown1.add(ch);
      addWithSpouses(ch);
    });
  });
  genDown1.forEach(ch => {
    [ch, ...(allSpousesOf[ch] || [])].forEach(pid => {
      (allChildrenByParent[pid] || []).forEach(gc => addWithSpouses(gc));
    });
  });

  DATA.edges.forEach(e => {
    if (e.edge_type !== "parent_child" && e.edge_type !== "spouse") {
      if (e.source === focusId && DATA.persons[e.target]) addWithSpouses(e.target);
      if (e.target === focusId && DATA.persons[e.source]) addWithSpouses(e.source);
    }
  });

  return included;
}

function computeFocusLayout(focusId) {
  const includedIds = computeFocusSubset(focusId);
  const visiblePersons = [...includedIds].map(id => DATA.persons[id]).filter(Boolean);
  const genRows = getGenerationRows();

  const allRows = visiblePersons.map(p => genRows[p.id]);
  const minRow = allRows.length ? Math.min(...allRows) : 0;
  const maxRow = allRows.length ? Math.max(...allRows) : 0;

  const byRow = {};
  visiblePersons.forEach(p => {
    const genRow = genRows[p.id];
    if (!byRow[genRow]) byRow[genRow] = [];
    byRow[genRow].push(p);
  });
  const rows = Object.keys(byRow).map(Number).sort((a, b) => a - b);

  const unitsByRow = {};
  const rowWidths = {};

  rows.forEach(r => {
    const rowSet = new Set(byRow[r].map(m => m.id));
    const attached = new Set();
    const units = [];

    const rowSorted = [...byRow[r]].sort((a, b) => {
      if (a.id === focusId) return -1;
      if (b.id === focusId) return 1;
      if (a.is_spouse_node !== b.is_spouse_node) return a.is_spouse_node ? 1 : -1;
      return comparePersonsChrono(a, b);
    });

    rowSorted.forEach(m => {
      if (attached.has(m.id)) return;
      attached.add(m.id);
      const partners = (allSpousesOf[m.id] || [])
        .filter(spId => rowSet.has(spId) && !attached.has(spId))
        .map(spId => {
          attached.add(spId);
          return DATA.persons[spId];
        });
      const unitMembers = [m, ...partners];
      const width = unitMembers.length * CARD_W + (unitMembers.length - 1) * SPOUSE_GAP;
      units.push({ primary: m, members: unitMembers, width });
    });

    unitsByRow[r] = units;
    rowWidths[r] = units.reduce((acc, u) => acc + u.width, 0) + Math.max(0, units.length - 1) * COL_GAP;
  });

  const innerW = Math.max(...rows.map(r => rowWidths[r]), 420);
  const topOffset = 58;
  const baseLeft = LEFT_AXIS_W + 24;

  const nodePos = {};
  // Positioning-only spouse anchors; rendered edges derive from nodeBoxes.
  const coupleMidpoints = {};

  rows.forEach(r => {
    const units = unitsByRow[r];
    function parentAnchorX(u) {
      const pars = (allParentsByChild[u.primary.id] || []).filter(pid => nodePos[pid]);
      if (!pars.length) return null;
      if (pars.length >= 2) {
        for (const a of pars) {
          for (const b of pars) {
            if (a !== b && coupleMidpoints[`${a}__${b}`]) return coupleMidpoints[`${a}__${b}`].x;
          }
        }
      }
      return pars.reduce((acc, pid) => acc + nodePos[pid].cx, 0) / pars.length;
    }

    units.sort((ua, ub) => {
      const pa = parentAnchorX(ua);
      const pb = parentAnchorX(ub);
      if (pa !== null && pb !== null && Math.abs(pa - pb) > 1) return pa - pb;
      if (ua.primary.id === focusId) return -1;
      if (ub.primary.id === focusId) return 1;
      return comparePersonsChrono(ua.primary, ub.primary);
    });

    const rowW = rowWidths[r];
    const startX = baseLeft + (innerW - rowW) / 2;
    const y = (r - minRow) * ROW_H + topOffset;

    let ux = startX;
    units.forEach(u => {
      let mx = ux;
      u.members.forEach((m, idx) => {
        nodePos[m.id] = { x: mx, y, cx: mx + CARD_W / 2, cy: y + CARD_H / 2 };
        if (idx > 0) {
          const prevPos = nodePos[u.members[idx - 1].id];
          const primaryId = u.primary.id;
          const mid = {
            x: (prevPos.x + CARD_W + mx) / 2,
            y: y + CARD_H / 2,
            primaryId,
            spouseId: m.id,
          };
          coupleMidpoints[`${primaryId}__${m.id}`] = mid;
          coupleMidpoints[`${m.id}__${primaryId}`] = mid;
        }
        mx += CARD_W + SPOUSE_GAP;
      });
      ux += u.width + COL_GAP;
    });
  });

  return {
    mode: "focus",
    focusId,
    hidden: new Set(),
    nodePos,
    coupleMidpoints,
    islandBoxes: [],
    minRow,
    maxRow,
    totalW: baseLeft + innerW + 52,
    totalH: (maxRow - minRow + 1) * ROW_H + topOffset + 48,
    topOffset,
  };
}

// ===== SVG & Text Helpers =====
function svgEl(tag, attrs = {}, text = null) {
  const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [k, v] of Object.entries(attrs)) {
    el.setAttribute(k, String(v));
  }
  if (text !== null) el.textContent = text;
  return el;
}

function escapeHtml(s) {
  return String(s ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function truncate(str, max) {
  return str && str.length > max ? str.slice(0, max - 1) + "…" : (str || "");
}

// Wrap name into max 2 lines WITHOUT truncating "Springorum" or surname
function wrapCardNameFull(str, maxLine = 26) {
  const s = (str || "").trim();
  if (s.length <= maxLine) return { lines: [s], size: "normal" };

  const pickSize = (l1, l2) => {
    const mx = Math.max(l1.length, l2.length);
    if (mx > 31) return "xs";
    if (mx > maxLine) return "sm";
    return "normal";
  };

  const parenIdx = s.indexOf(" (");
  if (parenIdx > 0 && parenIdx <= maxLine + 6) {
    const l1 = s.slice(0, parenIdx);
    const l2 = s.slice(parenIdx + 1);
    return { lines: [l1, l2], size: pickSize(l1, l2) };
  }

  // Split cleanly near midpoint so both lines stay balanced and nothing gets cut off
  const words = s.split(/\s+/);
  if (words.length >= 2) {
    let bestSplit = 1;
    let bestScore = Infinity;
    for (let i = 1; i < words.length; i++) {
      const a = words.slice(0, i).join(" ");
      const b = words.slice(i).join(" ");
      const score = Math.max(a.length, b.length);
      if (score < bestScore) {
        bestScore = score;
        bestSplit = i;
      }
    }
    const l1 = words.slice(0, bestSplit).join(" ");
    const l2 = words.slice(bestSplit).join(" ");
    return { lines: [l1, l2], size: pickSize(l1, l2) };
  }

  return { lines: [s], size: s.length > 31 ? "xs" : "sm" };
}

function isEstimatedDateText(text) {
  return String(text || "").trim().startsWith("* schatting ");
}

function splitCardDatesNoTruncate(rawDates) {
  const s = (rawDates || "").trim();
  if (!s) return [];
  if (s.startsWith("* ? – ")) {
    return [
      { text: "* ?", unknown: true, estimated: false },
      { text: s.slice(6), unknown: false, estimated: isEstimatedDateText(s.slice(6)) },
    ];
  }
  if (s.endsWith(" – † ?")) {
    const start = s.slice(0, -6);
    return [
      { text: start, unknown: false, estimated: isEstimatedDateText(start) },
      { text: "† ?", unknown: true, estimated: false },
    ];
  }
  if (s.startsWith("vermeld:")) {
    return [
      { text: "* ?  † ?", unknown: true, estimated: false },
      { text: s, unknown: false, estimated: false },
    ];
  }
  if (s === "datering onbekend") {
    return [
      { text: "* ?  † ?", unknown: true, estimated: false },
      { text: s, unknown: true, estimated: false },
    ];
  }
  if (s.includes(" – ") && s.length > 24) {
    return s.split(" – ").map(t => ({ text: t, unknown: false, estimated: isEstimatedDateText(t) }));
  }
  return [{ text: s, unknown: false, estimated: isEstimatedDateText(s) }];
}

function formatEstimatedAwareHtml(text) {
  const value = String(text ?? "");
  return isEstimatedDateText(value)
    ? `<span class="date-estimated">${escapeHtml(value)}</span>`
    : escapeHtml(value);
}

function formatDateSummaryHtml(rawDates) {
  const s = (rawDates || "").trim();
  if (!s) return "";
  if (s.startsWith("* ? – ")) {
    return `<span class="date-unknown">* ?</span> – ${formatEstimatedAwareHtml(s.slice(6))}`;
  }
  if (s.endsWith(" – † ?")) {
    return `${formatEstimatedAwareHtml(s.slice(0, -6))} – <span class="date-unknown">† ?</span>`;
  }
  if (s === "datering onbekend") {
    return `<span class="date-unknown">${escapeHtml(s)}</span>`;
  }
  if (s.includes(" – ")) {
    return s.split(" – ").map(formatEstimatedAwareHtml).join(" – ");
  }
  return formatEstimatedAwareHtml(s);
}

function formatEventDateFull(ev) {
  if (!ev || !ev.date) return "onbekend";
  const d = ev.date;
  if (!d.value) return "onbekend";
  if (d.precision === "between" && d.date_end) return `${d.value}–${d.date_end}`;
  const prefix = { circa: "ca. ", before: "vóór ", after: "na " }[d.precision] || "";
  return `${prefix}${d.value}`;
}

function statusBorderColor(status) {
  return (STATUS_META[status] || STATUS_META.unverified).color;
}

function getSexMeta(sex) {
  const s = String(sex || "").trim().toLowerCase();
  if (s === "male" || s === "m") return { sym: "♂\uFE0E", cls: "sex-m", title: "Man" };
  if (s === "female" || s === "f") return { sym: "♀\uFE0E", cls: "sex-f", title: "Vrouw" };
  return { sym: "", cls: "", title: "" };
}

function sexBadgeHtml(sex) {
  const m = getSexMeta(sex);
  if (!m.sym) return "";
  return `<span class="sex-sym ${m.cls}" title="${m.title}">${m.sym}</span>`;
}

function appendCardNameLine(parentG, cls, x, y, text, sexMeta) {
  const tEl = svgEl("text", { class: cls, x, y });
  if (sexMeta && sexMeta.sym) {
    tEl.appendChild(svgEl("tspan", { class: sexMeta.cls }, sexMeta.sym + " "));
  }
  tEl.appendChild(document.createTextNode(text));
  parentG.appendChild(tEl);
}

// ===== Topbar / Subbar Rendering =====
function renderLegend() {
  const bar = document.getElementById("legend-bar");
  bar.innerHTML = `<span class="subbar-label">Bewijs relaties:</span>`;
  const counts = Object.fromEntries(Object.keys(STATUS_META).map(key => [key, 0]));
  DATA.edges.forEach(e => {
    if (counts[e.status] !== undefined) counts[e.status]++;
  });

  for (const [key, meta] of Object.entries(STATUS_META)) {
    const pill = document.createElement("button");
    pill.className = "legend-pill" + (state.activeStatuses.has(key) ? "" : " inactive");
    pill.title = `${meta.label} — klik om deze relatielijnen te filteren`;
    pill.innerHTML = `
      <svg class="legend-line" viewBox="0 0 24 8" aria-hidden="true">
        <line x1="1" y1="4" x2="23" y2="4" stroke="${meta.edgeColor}" stroke-width="${meta.edgeWidth}" stroke-dasharray="${meta.dash}" />
      </svg>
      <span>${meta.label}</span>
      <span class="legend-count">${counts[key]}</span>
    `;
    pill.addEventListener("click", () => {
      if (state.activeStatuses.has(key)) state.activeStatuses.delete(key);
      else state.activeStatuses.add(key);
      renderLegend();
      renderActiveView();
    });
    bar.appendChild(pill);
  }

  const symKey = document.createElement("span");
  symKey.className = "symbol-key";
  symKey.title = "Genealogische symbolen: * geboren, ~ gedoopt, † overleden, □ begraven, ∞ huwelijk";
  symKey.innerHTML = `<span><b>*</b> geb.</span><span><b>~</b> ged.</span><span><b>†</b> ovl.</span><span><b>□</b> begr.</span><span><b>∞</b> huw.</span>`;
  bar.appendChild(symKey);
}

function renderIslandNav() {
  const nav = document.getElementById("island-nav");
  nav.innerHTML = `<span class="subbar-label">Eilanden:</span>`;
  for (const isl of DATA.islands) {
    const btn = document.createElement("button");
    btn.className = "island-btn";
    btn.title = `Spring naar ${isl.title}`;
    btn.innerHTML = `<span class="island-dot" style="background:${isl.accent};"></span><span>${escapeHtml(isl.short_label || isl.title)}</span>`;
    btn.addEventListener("click", () => jumpToIsland(isl.id));
    nav.appendChild(btn);
  }
}

// ===== Sidebar Open/Collapse State =====
function applySidebarOpenState() {
  const sb = document.getElementById("sidebar");
  const tab = document.getElementById("sidebar-divider-tab");
  const topBtn = document.getElementById("btn-toggle-sidebar");

  sb.classList.toggle("collapsed", !state.sidebarOpen);
  if (tab) {
    tab.textContent = state.sidebarOpen ? "»" : "«";
    tab.title = state.sidebarOpen ? "Zijpaneel verbergen" : "Zijpaneel tonen";
  }
  if (topBtn) {
    topBtn.classList.toggle("active", state.sidebarOpen);
  }
}

function toggleSidebar(forceState = null) {
  state.sidebarOpen = forceState !== null ? Boolean(forceState) : !state.sidebarOpen;
  saveSidebarOpenPref(state.sidebarOpen);
  applySidebarOpenState();
}

function updateSidebarTabButtons() {
  document.querySelectorAll(".sidebar-tab-btn").forEach(btn => {
    btn.classList.toggle("active", btn.getAttribute("data-sbtab") === state.sidebarTab);
  });
}

// ===== Zoom & Pan =====
function applyTransform() {
  const vp = document.getElementById("viewport");
  const svg = document.getElementById("tree-svg");
  const { x, y, k } = state.transform;
  vp.setAttribute("transform", `translate(${x}, ${y}) scale(${k})`);

  const isOverview = k < 0.45;
  svg.classList.toggle("zoom-overview", isOverview);

  const readout = document.getElementById("zoom-readout");
  if (readout) {
    readout.textContent = `${Math.round(k * 100)}%`;
    readout.classList.toggle("overview", isOverview);
  }
}

function fitToView(maxScale = 1.02, minScale = 0.25) {
  if (!state.layout) return;
  const container = document.getElementById("canvas-container");
  const cw = container.clientWidth || (window.innerWidth - (state.sidebarOpen ? 340 : 0));
  const ch = container.clientHeight || (window.innerHeight - 84);
  const { totalW, totalH } = state.layout;
  const pad = 20;
  const k = Math.min((cw - pad * 2) / totalW, (ch - pad * 2) / totalH, maxScale);
  const clampedK = Math.max(minScale, k);
  state.transform = {
    k: clampedK,
    x: (cw - totalW * clampedK) / 2,
    y: Math.max(18, (ch - totalH * clampedK) / 2),
  };
  applyTransform();
}

function fitToIsland(islandId) {
  if (!state.layout || !state.layout.islandBoxes) return;
  const box = state.layout.islandBoxes.find(b => b.id === islandId);
  if (!box) {
    fitToView();
    return;
  }
  const container = document.getElementById("canvas-container");
  const cw = container.clientWidth || (window.innerWidth - (state.sidebarOpen ? 340 : 0));
  const ch = container.clientHeight || (window.innerHeight - 84);
  const pad = 24;
  const k = Math.min((cw - pad * 2) / box.w, (ch - pad * 2) / box.h, 0.96);
  const clampedK = Math.max(0.32, k);
  state.transform = {
    k: clampedK,
    x: cw / 2 - (box.x + box.w / 2) * clampedK,
    y: Math.max(18, ch / 2 - (box.y + box.h / 2) * clampedK),
  };
  applyTransform();
}

function jumpToIsland(islandId) {
  const isl = DATA.islands.find(i => i.id === islandId);
  if (!isl) return;

  if (state.viewMode === "focus") {
    const anchor = (isl.anchor_id && DATA.persons[isl.anchor_id])
      ? isl.anchor_id
      : (Object.values(DATA.persons).find(p => p.island === islandId) || {}).id;
    if (anchor) {
      setFocusPerson(anchor, true);
      selectPerson(anchor, true);
    }
    return;
  }

  if (state.viewMode === "list") {
    state.listCollapsedIslands.delete(islandId);
    renderListView();
    const el = document.getElementById(`list-island-${islandId}`);
    if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
    return;
  }

  if (!state.layout || state.layout.mode !== "canvas") {
    renderCanvasView();
  }
  fitToIsland(islandId);
}

// ===== View Modes =====
function updateToolbarForMode() {
  document.querySelectorAll(".mode-tab").forEach(btn => {
    btn.classList.toggle("active", btn.getAttribute("data-mode") === state.viewMode);
  });

  const isList = state.viewMode === "list";
  const isFocus = state.viewMode === "focus";
  document.getElementById("canvas-container").style.display = isList ? "none" : "block";
  document.getElementById("list-container").classList.toggle("visible", isList);
  document.getElementById("focus-bar").classList.toggle("visible", isFocus);

  const showBranchTools = !isFocus;
  document.getElementById("ftool-sep-branch").style.display = showBranchTools ? "" : "none";
  document.getElementById("btn-expand-all").style.display = showBranchTools ? "" : "none";
  document.getElementById("btn-collapse-all").style.display = showBranchTools ? "" : "none";

  const hint = document.getElementById("canvas-hint");
  if (hint) {
    hint.textContent = isFocus
      ? "Stamboom (2 gen. omhoog & omlaag) · Klik kaart om te focussen · Sleep/scroll om te bewegen"
      : "Volledige kaart · Sleep om te pannen · Scroll om te zoomen (< 45% = overzichtsmodus)";
  }
}

function setViewMode(mode, skipAutoFit = false) {
  state.viewMode = mode;
  updateToolbarForMode();

  if (mode === "focus") {
    renderFocusView(!skipAutoFit);
  } else if (mode === "list") {
    renderListView();
  } else {
    if (!state.canvasInitialized) {
      initDefaultCanvasCollapse();
      state.canvasInitialized = true;
    }
    renderCanvasView();
    if (!skipAutoFit) {
      const focusP = DATA.persons[state.focusId];
      const startIsland = (focusP && focusP.island) || "dortmund_kirchende";
      fitToIsland(startIsland);
    }
  }
}

function setFocusPerson(pid, pushHistory = true) {
  if (!pid || !DATA.persons[pid]) return;
  if (pushHistory && state.focusId && state.focusId !== pid) {
    state.focusHistory.push(state.focusId);
    if (state.focusHistory.length > 24) state.focusHistory.shift();
  }
  state.focusId = pid;
  rebuildGenerationModel(pid);
  if (state.viewMode !== "focus") {
    state.viewMode = "focus";
    updateToolbarForMode();
  }
  renderFocusView(true);
}

function renderFocusBar() {
  const backBtn = document.getElementById("focus-back-btn");
  const crumbsEl = document.getElementById("focus-crumbs");
  if (!backBtn || !crumbsEl) return;

  backBtn.disabled = state.focusHistory.length === 0;

  const trail = [...state.focusHistory.slice(-5), state.focusId];
  const startIdx = Math.max(0, state.focusHistory.length - 5);
  crumbsEl.innerHTML = "";

  if (startIdx > 0) {
    const dots = document.createElement("span");
    dots.className = "focus-crumb-sep";
    dots.textContent = "… › ";
    crumbsEl.appendChild(dots);
  }

  trail.forEach((pid, i) => {
    const p = DATA.persons[pid];
    if (!p) return;
    if (i > 0) {
      const sep = document.createElement("span");
      sep.className = "focus-crumb-sep";
      sep.textContent = "›";
      crumbsEl.appendChild(sep);
    }
    const isLast = i === trail.length - 1;
    const btn = document.createElement("button");
    btn.className = "focus-crumb" + (isLast ? " current" : "");
    btn.textContent = truncate(p.display_name, 26);
    if (!isLast) {
      const histIdx = startIdx + i;
      btn.addEventListener("click", () => {
        const target = state.focusHistory[histIdx];
        state.focusHistory = state.focusHistory.slice(0, histIdx);
        setFocusPerson(target, false);
        selectPerson(target, true);
      });
    }
    crumbsEl.appendChild(btn);
  });
}

function renderFocusView(autoFit = false) {
  renderFocusBar();
  const layout = computeFocusLayout(state.focusId);
  state.layout = layout;
  renderSvgLayout(layout);
  if (autoFit) {
    fitToView(1.0, 0.48);
  }
}

function renderCanvasView() {
  const layout = computeLayout();
  state.layout = layout;
  renderSvgLayout(layout);
}

function renderActiveView() {
  if (state.viewMode === "focus") renderFocusView(false);
  else if (state.viewMode === "list") renderListView();
  else renderCanvasView();
}

function focusPerson(pid) {
  if (!pid || !DATA.persons[pid]) return;

  if (state.viewMode === "focus") {
    setFocusPerson(pid, true);
    selectPerson(pid, true);
    return;
  }

  if (state.viewMode === "list") {
    const p = DATA.persons[pid];
    state.listCollapsedIslands.delete(p.island);
    const toVisit = [...(nonConflictParentsByChild[pid] || [])];
    if (p.is_spouse_node && p.partner_of) toVisit.push(p.partner_of);
    const visited = new Set();
    while (toVisit.length) {
      const cur = toVisit.pop();
      if (visited.has(cur)) continue;
      visited.add(cur);
      state.listCollapsed.delete(cur);
      (nonConflictParentsByChild[cur] || []).forEach(par => toVisit.push(par));
    }
    selectPerson(pid, false);
    const targetId = (p.is_spouse_node && p.partner_of) ? p.partner_of : pid;
    const row = document.getElementById(`list-row-${targetId}`);
    if (row) row.scrollIntoView({ behavior: "smooth", block: "center" });
    return;
  }

  // Canvas mode: expand any collapsed ancestors so pid becomes visible
  let expandedAny = false;
  const toVisit = [...(nonConflictParentsByChild[pid] || [])];
  const pObj = DATA.persons[pid];
  if (pObj && pObj.is_spouse_node && pObj.partner_of) toVisit.push(pObj.partner_of);
  const visited = new Set();
  while (toVisit.length) {
    const cur = toVisit.pop();
    if (visited.has(cur)) continue;
    visited.add(cur);
    if (state.collapsed.has(cur)) {
      state.collapsed.delete(cur);
      expandedAny = true;
    }
    (nonConflictParentsByChild[cur] || []).forEach(par => toVisit.push(par));
  }
  if (expandedAny || !state.layout || state.layout.mode !== "canvas") renderCanvasView();

  const pos = state.layout && state.layout.nodePos[pid];
  if (pos) {
    const container = document.getElementById("canvas-container");
    const cw = container.clientWidth || 600;
    const ch = container.clientHeight || 500;
    const targetK = Math.max(state.transform.k, 0.88);
    state.transform = {
      k: targetK,
      x: cw / 2 - pos.cx * targetK,
      y: ch / 2 - pos.cy * targetK,
    };
    applyTransform();
  }
  selectPerson(pid, false);
}

function highlightRelatedEdges(pid) {
  document.querySelectorAll("#viewport .edge-group, #viewport .edge-badge-group").forEach(el => {
    const related = (el.getAttribute("data-related-ids") || "").split(/\s+/).filter(Boolean);
    const fallback = [el.getAttribute("data-source"), el.getAttribute("data-target"), el.getAttribute("data-coparent")].filter(Boolean);
    const match = pid && (related.length ? related.includes(pid) : fallback.includes(pid));
    el.classList.toggle("related-active", Boolean(match));
  });
}

// ===== SVG Rendering =====
function renderSvgLayout(layout) {
  const vp = document.getElementById("viewport");
  vp.innerHTML = "";

  // Shared clip paths so colored status bars follow male (crisp) vs female (rounded) corners
  const defs = svgEl("defs");
  const clipRect = svgEl("clipPath", { id: "clip-card-rect" });
  clipRect.appendChild(svgEl("rect", { x: 0.5, y: 0.5, width: CARD_W - 1, height: CARD_H - 1, rx: 2, ry: 2 }));
  defs.appendChild(clipRect);
  const clipFemale = svgEl("clipPath", { id: "clip-card-female" });
  clipFemale.appendChild(svgEl("rect", { x: 0.5, y: 0.5, width: CARD_W - 1, height: CARD_H - 1, rx: 14, ry: 14 }));
  defs.appendChild(clipFemale);
  vp.appendChild(defs);

  const isFocusMode = layout.mode === "focus";
  const hasSearch = state.searchQuery.trim().length > 0;
  const baseTopOffset = isFocusMode ? (layout.topOffset || 78) : (26 + ISLAND_PAD_TOP);

  // 1. Subtle generation guide lines
  const axisGroup = svgEl("g", { class: "layer-axis" });
  for (let r = layout.minRow; r <= layout.maxRow; r++) {
    const y = (r - layout.minRow) * ROW_H + baseTopOffset + CARD_H / 2;
    axisGroup.appendChild(svgEl("line", {
      class: "gen-line",
      x1: LEFT_AXIS_W,
      y1: y,
      x2: layout.totalW - 20,
      y2: y,
    }));
    const lbl = r === 0 ? "★ Gen. 0" : `Gen. ${r > 0 ? "+" + r : r}`;
    axisGroup.appendChild(svgEl("text", {
      class: "gen-label" + (r === 0 ? " anchor" : ""),
      x: 16,
      y: y + 4,
    }, lbl));
  }
  vp.appendChild(axisGroup);

  // 2. Island containers (Canvas mode)
  const islandGroup = svgEl("g", { class: "layer-islands" });
  for (const box of layout.islandBoxes) {
    islandGroup.appendChild(svgEl("rect", {
      class: "island-box",
      x: box.x,
      y: box.y,
      width: box.w,
      height: box.h,
      fill: box.bg,
      stroke: box.border,
    }));
    islandGroup.appendChild(svgEl("text", {
      class: "island-title",
      x: box.x + 16,
      y: box.y + 23,
    }, box.title));
    islandGroup.appendChild(svgEl("text", {
      class: "island-subtitle",
      x: box.x + 16,
      y: box.y + 39,
    }, box.subtitle));
  }
  vp.appendChild(islandGroup);

  // 3. Unified node-box geometry for every edge and badge.
  const nodeBoxes = {};
  Object.entries(layout.nodePos).forEach(([pid, pos]) => {
    nodeBoxes[pid] = {
      id: pid,
      x: pos.x,
      y: pos.y,
      w: CARD_W,
      h: CARD_H,
      left: pos.x,
      right: pos.x + CARD_W,
      top: pos.y,
      bottom: pos.y + CARD_H,
      cx: pos.cx,
      cy: pos.cy,
    };
  });
  layout.geometry = { boxes: nodeBoxes, families: {}, exceptions: [], marriages: {} };

  const edgeLayer = svgEl("g", { id: "layer-edges", class: "layer-edges", style: "z-index:0" });
  const badgeLayer = svgEl("g", { id: "layer-edge-badges", class: "layer-edge-badges", style: "z-index:2" });
  vp.appendChild(edgeLayer);

  const activeSelPerson = state.selectedType === "person" ? state.selectedId : null;

  function relatedIds(edges) {
    return [...new Set(edges.flatMap(e => [e.source, e.target]))].sort().join(" ");
  }

  function edgeTooltip(edges) {
    return edges.map(e => {
      const source = DATA.persons[e.source];
      const target = DATA.persons[e.target];
      const sourceName = source ? source.display_name : e.source;
      const targetName = target ? target.display_name : e.target;
      const meta = STATUS_META[e.status] || STATUS_META.unverified;
      return `${sourceName} → ${targetName} · ${meta.label} [${e.id}]`;
    }).join("\n");
  }

  function makeEdgeGroup(edges, familyKey = "", extraClass = "") {
    const primary = edges[0];
    const cls = ["edge-group"];
    if (extraClass) cls.push(extraClass);
    if (state.selectedType === "edge" && edges.some(e => e.id === state.selectedId)) cls.push("selected");
    const isRelated = activeSelPerson && edges.some(e => e.source === activeSelPerson || e.target === activeSelPerson);
    if (isRelated) cls.push("related-active");
    if (STATUS_META[primary.status]) cls.push(`is-${primary.status}`);
    if (hasSearch && edges.every(e => !state.matchedPersonIds.has(e.source) && !state.matchedPersonIds.has(e.target))) {
      cls.push("dimmed");
    }
    const g = svgEl("g", {
      class: cls.join(" "),
      "data-source": primary.source,
      "data-target": primary.target,
      "data-status": primary.status,
      "data-family-key": familyKey,
      "data-edge-ids": edges.map(e => e.id).join(","),
      "data-related-ids": relatedIds(edges),
    });
    g.appendChild(svgEl("title", {}, edgeTooltip(edges)));
    g.addEventListener("click", ev => {
      ev.stopPropagation();
      selectEdge(primary.id);
    });
    return g;
  }

  function addEdgeBadge(edges, x, y, kind, label, width = 68, familyKey = "") {
    const primary = edges[0];
    const g = svgEl("g", {
      class: `edge-badge-group badge-${kind}`,
      "data-edge-id": primary.id,
      "data-edge-ids": edges.map(e => e.id).join(","),
      "data-source": primary.source,
      "data-target": primary.target,
      "data-related-ids": relatedIds(edges),
      "data-family-key": familyKey,
      transform: `translate(${x}, ${y})`,
      style: "z-index:2",
    });
    g.appendChild(svgEl("title", {}, edgeTooltip(edges)));
    if (kind === "marriage") {
      g.appendChild(svgEl("circle", { class: "marriage-badge-bg", cx: 0, cy: 0, r: 7.5 }));
      g.appendChild(svgEl("text", { class: "marriage-badge-text", x: 0, y: 0.5 }, "∞"));
    } else {
      const conflict = kind === "conflict";
      g.appendChild(svgEl("rect", {
        class: conflict ? "edge-badge-bg" : "edge-badge-hyp-bg",
        x: -width / 2,
        y: -9,
        width,
        height: 18,
        rx: 8,
        ry: 8,
      }));
      g.appendChild(svgEl("text", {
        class: conflict ? "edge-badge-text" : "edge-badge-hyp-text",
        x: 0,
        y: 0.5,
      }, label));
    }
    g.addEventListener("click", ev => {
      ev.stopPropagation();
      selectEdge(primary.id);
    });
    badgeLayer.appendChild(g);
  }

  // One marriage geometry supplies both the visible edge and the family stem.
  // KISS spouse routing:
  // - adjacent (1st) spouse: one horizontal line at cy with ∞ in the partner gap;
  // - 2nd+ spouse on the same row: a parallel horizontal line just below the
  //   first (cy+14, cy+28, …) running straight from one card side to the other.
  //   The edge layer is painted below the node layer, so intervening cards
  //   (incl. the 1st spouse) hide the line — no corridor below the row, so it
  //   can never cross the family bus or the − toggle. The ∞ badge sits in the
  //   empty gap right before the next spouse's card.
  const marriageGeometries = {};

  function isAdjacentPair(a, b) {
    const leftToRight = a.cx <= b.cx;
    const sameRow = Math.abs(a.cy - b.cy) < 1;
    const leftBox = leftToRight ? a : b;
    const rightBox = leftToRight ? b : a;
    const gapLeft = leftBox.right;
    const gapRight = rightBox.left;
    const rowTop = Math.min(a.top, b.top);
    const rowBottom = Math.max(a.bottom, b.bottom);
    const hasInterveningCard = Object.values(nodeBoxes).some(box =>
      box.id !== a.id && box.id !== b.id &&
      box.top < rowBottom && box.bottom > rowTop &&
      box.right > gapLeft + 0.5 && box.left < gapRight - 0.5
    );
    return sameRow && gapLeft <= gapRight && !hasInterveningCard;
  }

  // The "main" person of a spouse edge is the non-spouse-node endpoint (else
  // the one with more spouses); its 2nd+ spouse gets the offset line.
  function spouseEdgeMain(e) {
    const a = DATA.persons[e.source];
    const b = DATA.persons[e.target];
    if (a && b) {
      if (Boolean(a.is_spouse_node) !== Boolean(b.is_spouse_node)) return a.is_spouse_node ? e.target : e.source;
      const aN = (allSpousesOf[e.source] || []).length;
      const bN = (allSpousesOf[e.target] || []).length;
      if (aN !== bN) return aN > bN ? e.source : e.target;
    }
    return e.source;
  }

  // Deterministic overflow slots per main person: 2nd spouse cy+14, 3rd cy+28…
  const spouseOverflow = {};
  {
    const byMain = {};
    DATA.edges.forEach(e => {
      if (e.edge_type !== "spouse") return;
      if (!nodeBoxes[e.source] || !nodeBoxes[e.target]) return;
      const m = spouseEdgeMain(e);
      if (!byMain[m]) byMain[m] = [];
      byMain[m].push(e);
    });
    Object.values(byMain).forEach(edges => {
      const overflowEdges = edges.filter(e => {
        const a = nodeBoxes[e.source];
        const b = nodeBoxes[e.target];
        return Math.abs(a.cy - b.cy) < 1 && !isAdjacentPair(a, b);
      });
      overflowEdges.sort((e1, e2) => {
        const m = spouseEdgeMain(e1);
        const s1 = e1.source === m ? e1.target : e1.source;
        const s2 = e2.source === m ? e2.target : e2.source;
        return nodeBoxes[s1].cx - nodeBoxes[s2].cx || e1.id.localeCompare(e2.id);
      });
      overflowEdges.forEach((e, i) => { spouseOverflow[e.id] = i + 1; });
    });
  }

  function marriageGeometry(a, b, overflow = 0, mainId = null) {
    const leftToRight = a.cx <= b.cx;
    const sameRow = Math.abs(a.cy - b.cy) < 1;
    const leftBox = leftToRight ? a : b;
    const rightBox = leftToRight ? b : a;
    if (isAdjacentPair(a, b)) {
      const x1 = leftToRight ? a.right : a.left;
      const x2 = leftToRight ? b.left : b.right;
      const y = (a.cy + b.cy) / 2;
      return {
        d: `M ${x1} ${y} L ${x2} ${y}`,
        badgeX: (x1 + x2) / 2,
        badgeY: y,
      };
    }
    if (sameRow) {
      // 2nd+ spouse: parallel line just below the first, straight behind the
      // intervening cards (edge layer z-index 0, cards z-index 1) to the next
      // spouse; ∞ in the empty gap right before that spouse's card.
      const y = (a.cy + b.cy) / 2 + 14 * overflow;
      const spouseBox = mainId ? (a.id === mainId ? b : a) : rightBox;
      const badgeX = spouseBox === rightBox
        ? rightBox.left - COL_GAP / 2
        : leftBox.right + COL_GAP / 2;
      return {
        d: `M ${leftBox.right} ${y} L ${rightBox.left} ${y}`,
        badgeX,
        badgeY: y,
      };
    }
    const x1 = leftToRight ? a.right : a.left;
    const x2 = leftToRight ? b.left : b.right;
    const bend = Math.min(100, Math.abs(x2 - x1) * 0.35 + 22);
    const lift = 22;
    const cx1 = leftToRight ? x1 + bend : x1 - bend;
    const cx2 = leftToRight ? x2 - bend : x2 + bend;
    return {
      d: `M ${x1} ${a.cy} C ${cx1} ${a.cy + lift}, ${cx2} ${b.cy + lift}, ${x2} ${b.cy}`,
      badgeX: (x1 + x2) / 2,
      badgeY: (a.cy + b.cy) / 2 + lift * 0.72,
    };
  }

  DATA.edges.forEach(e => {
    if (e.edge_type !== "spouse") return;
    const a = nodeBoxes[e.source];
    const b = nodeBoxes[e.target];
    if (!a || !b) return;
    const geometry = marriageGeometry(a, b, spouseOverflow[e.id] || 0, spouseEdgeMain(e));
    layout.geometry.marriages[e.id] = { source: e.source, target: e.target, ...geometry };
    marriageGeometries[`${e.source}__${e.target}`] = geometry;
    marriageGeometries[`${e.target}__${e.source}`] = geometry;
    if (!state.activeStatuses.has(e.status)) return;
    const g = makeEdgeGroup([e]);
    g.appendChild(svgEl("path", { class: "edge-hit", d: geometry.d }));
    g.appendChild(svgEl("path", { class: `edge-path edge-marriage edge-${e.status}`, d: geometry.d }));
    edgeLayer.appendChild(g);
    addEdgeBadge([e], geometry.badgeX, geometry.badgeY, "marriage", "∞", 16);
  });

  // Only a real next-generation edge uses shared family infrastructure.
  // Topological cycles/jumps get an individual corridor below the cards; they
  // must never create a bus through a row or an orphaned stem above a badge.
  const parentEdges = DATA.edges.filter(e => {
    if (e.edge_type !== "parent_child" || !state.activeStatuses.has(e.status)) return false;
    return nodeBoxes[e.source] && nodeBoxes[e.target];
  });
  const standardParentEdges = [];
  const exceptionalParentEdges = [];
  parentEdges.forEach(e => {
    const parentRow = DATA.persons[e.source].gen_row;
    const childRow = DATA.persons[e.target].gen_row;
    if (childRow === parentRow + 1 && nodeBoxes[e.target].top > nodeBoxes[e.source].bottom) {
      standardParentEdges.push(e);
    } else {
      exceptionalParentEdges.push(e);
    }
  });
  const parentEdgesByChild = {};
  standardParentEdges.forEach(e => {
    if (!parentEdgesByChild[e.target]) parentEdgesByChild[e.target] = [];
    parentEdgesByChild[e.target].push(e);
  });

  const familyGroups = {};
  standardParentEdges.forEach(e => {
    const coParents = (parentEdgesByChild[e.target] || []).filter(other =>
      other.id !== e.id && other.source !== e.source && spouseEdgeByPair[`${e.source}__${other.source}`]
    ).sort((a, b) => a.source.localeCompare(b.source) || a.id.localeCompare(b.id));
    let parentIds = [e.source];
    let key = `single__${e.source}`;
    if (coParents.length) {
      parentIds = [e.source, coParents[0].source].sort();
      key = `couple__${parentIds[0]}__${parentIds[1]}`;
    }
    if (!familyGroups[key]) familyGroups[key] = { key, parentIds, edges: [] };
    familyGroups[key].edges.push(e);
  });

  // KISS: per family one neutral stem + bus, and exactly one drop per child at
  // the child's center. Each drop carries that child's own weakest status
  // (father vs mother), so one uncertain child never colors proven siblings.
  // Per-parent evidence details stay in the edge tooltip (all edges per group).
  const FAMILY_STATUS_RANK = { proven_primary: 0, secondary_only: 1, unverified: 2, hypothesis: 3, conflict: 4 };
  function weakestStatus(edges) {
    let worst = "proven_primary";
    let worstRank = -1;
    edges.forEach(e => {
      const rank = FAMILY_STATUS_RANK[e.status] !== undefined ? FAMILY_STATUS_RANK[e.status] : 2;
      if (rank > worstRank) { worstRank = rank; worst = e.status || "unverified"; }
    });
    return worst;
  }

  Object.values(familyGroups).forEach(group => {
    const parentBoxes = group.parentIds.map(pid => nodeBoxes[pid]).filter(Boolean);
    if (!parentBoxes.length || !group.edges.length) return;
    const parentBottom = Math.max(...parentBoxes.map(box => box.bottom));
    const childTop = Math.min(...group.edges.map(e => nodeBoxes[e.target].top));
    const busY = (parentBottom + childTop) / 2;
    let stemX = parentBoxes[0].cx;
    let stemY = parentBottom;
    if (parentBoxes.length > 1) {
      const pa = parentBoxes[0];
      const pb = parentBoxes[1];
      if (isAdjacentPair(pa, pb)) {
        // Adjacent couple: hang the stem from their own ∞ badge in the partner gap.
        const marriage = marriageGeometries[`${group.parentIds[0]}__${group.parentIds[1]}`]
          || marriageGeometry(pa, pb, 0, group.parentIds[0]);
        stemX = marriage.badgeX;
        stemY = marriage.badgeY + 7.5;
      } else {
        // Couple split by another card (e.g. a 2nd+ spouse on an overflow line):
        // never anchor the family stem on that foreign ∞ badge in someone else's
        // gap — anchor on the real parent pair's midpoint, from below the cards.
        stemX = (pa.cx + pb.cx) / 2;
        stemY = parentBottom;
      }
    }

    // Exactly one drop per child, always at the child's center — never lanes.
    // Each drop gets the weakest status among that child's own parent edges.
    const edgesByChild = {};
    group.edges.forEach(e => {
      if (!edgesByChild[e.target]) edgesByChild[e.target] = [];
      edgesByChild[e.target].push(e);
    });
    const drops = Object.entries(edgesByChild).map(([childId, childEdges]) => {
      childEdges.sort((a, b) => a.source.localeCompare(b.source) || a.id.localeCompare(b.id));
      const childBox = nodeBoxes[childId];
      return { childId, edges: childEdges, x: childBox.cx, y2: childBox.top, status: weakestStatus(childEdges) };
    });

    const dropXs = drops.map(drop => drop.x);
    const busMin = Math.min(stemX, ...dropXs);
    const busMax = Math.max(stemX, ...dropXs);

    // Stem + bus: always one calm neutral line per family, never status-colored.
    const neutralG = svgEl("g", { class: "family-neutral", "data-family-key": group.key });
    neutralG.appendChild(svgEl("path", {
      class: "family-neutral-path",
      d: `M ${stemX} ${stemY} L ${stemX} ${busY} M ${busMin} ${busY} L ${busMax} ${busY}`,
    }));
    edgeLayer.appendChild(neutralG);

    drops.forEach(drop => {
      // One drop per child in that child's own weakest status.
      const d = `M ${drop.x} ${busY} L ${drop.x} ${drop.y2}`;
      const g = makeEdgeGroup(drop.edges, group.key, "shared-leg-group");
      g.appendChild(svgEl("path", { class: "edge-hit", d }));
      g.appendChild(svgEl("path", { class: `edge-path edge-${drop.status} shared-leg`, d }));
      edgeLayer.appendChild(g);
      if (drop.status === "conflict" || drop.status === "hypothesis") {
        const conflict = drop.status === "conflict";
        addEdgeBadge(
          drop.edges,
          drop.x,
          (busY + drop.y2) / 2,
          drop.status,
          conflict ? "⚠ Conflict" : "? Hypothese",
          conflict ? 76 : 68,
          group.key
        );
      }
    });

    layout.geometry.families[group.key] = {
      key: group.key,
      parentIds: group.parentIds,
      stemX,
      stemY,
      busY,
      busMin,
      busMax,
      drops: drops.map(drop => ({
        edgeIds: drop.edges.map(e => e.id),
        x: drop.x,
        y2: drop.y2,
        status: drop.status,
      })),
    };
  });

  // Generation cycles/jumps use individual orthogonal corridors below the
  // cards. Their evidence colour stays unchanged; a separate badge makes the
  // topological conflict explicit without inventing a shared family bus.
  const exceptionalByChild = {};
  exceptionalParentEdges.forEach(e => {
    if (!exceptionalByChild[e.target]) exceptionalByChild[e.target] = [];
    exceptionalByChild[e.target].push(e);
  });
  Object.values(exceptionalByChild).forEach(childEdges => {
    childEdges.sort((a, b) => a.source.localeCompare(b.source) || a.id.localeCompare(b.id));
    childEdges.forEach((e, index) => {
      const a = nodeBoxes[e.source];
      const b = nodeBoxes[e.target];
      const startX = a.cx;
      const endX = b.cx;
      const routeY = Math.max(a.bottom, b.bottom) + 20 + index * 8;
      const familyKey = `exception__${e.source}__${e.target}`;
      const d = `M ${startX} ${a.bottom} L ${startX} ${routeY} L ${endX} ${routeY} L ${endX} ${b.bottom}`;
      const g = makeEdgeGroup([e], familyKey, "exception-leg-group");
      g.appendChild(svgEl("path", { class: "edge-hit", d }));
      g.appendChild(svgEl("path", { class: `edge-path edge-${e.status} exception-leg`, d }));
      edgeLayer.appendChild(g);

      const generationConflict = Boolean(
        DATA.persons[e.source].generation_conflict || DATA.persons[e.target].generation_conflict
      );
      if (generationConflict) {
        addEdgeBadge([e], startX, routeY, "conflict", "⚠ Generatie", 92, familyKey);
      } else if (e.status === "conflict" || e.status === "hypothesis") {
        const conflict = e.status === "conflict";
        addEdgeBadge(
          [e], startX, routeY, e.status,
          conflict ? "⚠ Conflict" : "? Hypothese", conflict ? 76 : 68, familyKey
        );
      }
      layout.geometry.exceptions.push({
        edgeIds: [e.id],
        source: e.source,
        target: e.target,
        status: e.status,
        generationConflict,
        points: [[startX, a.bottom], [startX, routeY], [endX, routeY], [endX, b.bottom]],
      });
    });
  });

  // Identity and other claim edges use the same boxes and top badge layer.
  DATA.edges.forEach(e => {
    if ((e.edge_type === "parent_child" || e.edge_type === "spouse") || !state.activeStatuses.has(e.status)) return;
    const a = nodeBoxes[e.source];
    const b = nodeBoxes[e.target];
    if (!a || !b) return;
    const g = makeEdgeGroup([e]);
    let d;
    let badgeX;
    let badgeY;
    if (e.edge_type === "identity") {
      const archY = Math.min(a.top, b.top) - 52;
      d = `M ${a.cx} ${a.top} C ${a.cx} ${archY}, ${b.cx} ${archY}, ${b.cx} ${b.top}`;
      badgeX = (a.cx + b.cx) / 2;
      badgeY = archY + 12;
    } else {
      const leftToRight = a.cx <= b.cx;
      const x1 = leftToRight ? a.right : a.left;
      const x2 = leftToRight ? b.left : b.right;
      const bend = Math.min(100, Math.abs(x2 - x1) * 0.35 + 22);
      const lift = 22;
      const cx1 = leftToRight ? x1 + bend : x1 - bend;
      const cx2 = leftToRight ? x2 - bend : x2 + bend;
      d = `M ${x1} ${a.cy} C ${cx1} ${a.cy + lift}, ${cx2} ${b.cy + lift}, ${x2} ${b.cy}`;
      badgeX = (x1 + x2) / 2;
      badgeY = (a.cy + b.cy) / 2 + lift * 0.72;
    }
    g.appendChild(svgEl("path", { class: "edge-hit", d }));
    g.appendChild(svgEl("path", { class: `edge-path edge-${e.status}`, d }));
    edgeLayer.appendChild(g);
    if (e.status === "conflict" || e.status === "hypothesis") {
      const conflict = e.status === "conflict";
      const label = conflict
        ? (e.edge_type === "identity" ? "⚠ Identiteitsconflict" : "⚠ Conflict")
        : "? Hypothese";
      addEdgeBadge([e], badgeX, badgeY, e.status, label, conflict ? 112 : 68);
    }
  });

  // Node-bound controls also use the same boxes and the top badge layer.
  function renderNodeControls() {
    const edgeById = Object.fromEntries(DATA.edges.map(e => [e.id, e]));
    const familiesByParent = {};
    Object.values(layout.geometry.families).forEach(family => {
      family.parentIds.forEach(parentId => {
        const ownsVisibleChild = family.drops.some(drop => drop.edgeIds.some(edgeId => {
          const edge = edgeById[edgeId];
          return edge && edge.source === parentId;
        }));
        if (!ownsVisibleChild) return;
        if (!familiesByParent[parentId]) familiesByParent[parentId] = [];
        familiesByParent[parentId].push(family);
      });
    });
    Object.values(familiesByParent).forEach(families => families.sort((a, b) => a.key.localeCompare(b.key)));

    // KISS controls: one compact round +/− toggle per family, always in the
    // fixed white gap below the parent card — never over card text or a
    // Gen. label. Anchor x = ∞ badge x (also the family stem x) for couples,
    // otherwise the card center.
    const TOGGLE_DY = 18; // circle r=8 at bottom+18: 10px clear of card, 6px clear of bus
    const drawnToggles = new Set();
    const anchorX = (pid, box) => {
      const spId = (allSpousesOf[pid] || [])
        .filter(id => nodeBoxes[id] && marriageGeometries[`${pid}__${id}`])
        .sort((a, b) => nodeBoxes[a].cx - nodeBoxes[b].cx || a.localeCompare(b))[0];
      if (!spId) return box.cx;
      const spBox = nodeBoxes[spId];
      // Only an adjacent partner's ∞ badge is the couple's own anchor; for a
      // non-adjacent (2nd+) spouse use the real couple midpoint instead.
      if (isAdjacentPair(box, spBox)) return marriageGeometries[`${pid}__${spId}`].badgeX;
      return (box.cx + spBox.cx) / 2;
    };

    Object.entries(nodeBoxes).forEach(([pid, box]) => {
      const p = DATA.persons[pid];
      const opacity = hasSearch && !state.matchedPersonIds.has(pid) ? 0.14 : 1;
      const control = (className, x, y, title, familyKey = "") => {
        const g = svgEl("g", {
          class: className,
          transform: `translate(${x}, ${y})`,
          opacity,
          style: "z-index:2",
          "data-control-parent": pid,
          "data-family-key": familyKey,
        });
        g.appendChild(svgEl("title", {}, title));
        badgeLayer.appendChild(g);
        return g;
      };
      const toggleBtn = (x, y, isExpand, title, familyKey, onClick) => {
        const key = `${Math.round(x)},${Math.round(y)}`;
        if (drawnToggles.has(key)) return; // one toggle per spot (couple shares one)
        drawnToggles.add(key);
        const g = control("fam-toggle-btn", x, y, title, familyKey);
        g.appendChild(svgEl("circle", { class: "fam-toggle-bg", cx: 0, cy: 0, r: 8 }));
        g.appendChild(svgEl("text", { class: "fam-toggle-text", x: 0, y: 0.5 }, isExpand ? "+" : "−"));
        g.addEventListener("click", ev => {
          ev.stopPropagation();
          onClick();
        });
      };

      const hiddenPars = isFocusMode ? (allParentsByChild[pid] || []).filter(parId => !nodeBoxes[parId]) : [];
      if (hiddenPars.length) {
        const title = `${hiddenPars.length} verborgen ${hiddenPars.length === 1 ? "ouder" : "ouders"} — klik om omhoog te focussen`;
        const g = control("plus-corner-btn", box.left, box.top, title);
        g.appendChild(svgEl("rect", { class: "plus-corner-bg", x: -6, y: -6, width: 15, height: 15, rx: 3.5 }));
        g.appendChild(svgEl("text", { class: "plus-corner-txt", x: 1.5, y: 1.8 }, "+"));
        g.addEventListener("click", ev => {
          ev.stopPropagation();
          setFocusPerson(pid, true);
          selectPerson(pid, true);
        });
      }

      if (isFocusMode && !p.is_spouse_node) {
        const childSet = new Set(allChildrenByParent[pid] || []);
        (allSpousesOf[pid] || []).forEach(spId => {
          (allChildrenByParent[spId] || []).forEach(childId => childSet.add(childId));
        });
        const hiddenKids = [...childSet].filter(childId => !nodeBoxes[childId]);
        if (hiddenKids.length) {
          toggleBtn(
            anchorX(pid, box),
            box.bottom + TOGGLE_DY,
            true,
            `${hiddenKids.length} verborgen ${hiddenKids.length === 1 ? "kind" : "kinderen"} — klik om op ${p.display_name} te focussen`,
            "",
            () => {
              setFocusPerson(pid, true);
              selectPerson(pid, true);
            }
          );
        }
      }

      const directChildren = !isFocusMode && !p.is_spouse_node ? (childrenByParent[pid] || []) : [];
      if (directChildren.length) {
        const families = (familiesByParent[pid] || []).filter(f => f.drops.length);
        const isCollapsed = state.collapsed.has(pid);
        if (isCollapsed) {
          const hiddenDescCount = [...getDescendants(pid)].filter(id => !(DATA.persons[id] && DATA.persons[id].is_spouse_node)).length;
          toggleBtn(
            anchorX(pid, box),
            box.bottom + TOGGLE_DY,
            true,
            `${directChildren.length} ${directChildren.length === 1 ? "kind" : "kinderen"} (${hiddenDescCount} nakomelingen) — klik om uit te klappen`,
            families[0] ? families[0].key : "",
            () => {
              state.collapsed.delete(pid);
              renderCanvasView();
            }
          );
        } else {
          // One − toggle per visible family, spread around the stem anchor so
          // multiple marriages of the same parent never stack on each other.
          families.forEach((family, i) => {
            const n = families.length;
            const x = (family.stemX || anchorX(pid, box)) + (i - (n - 1) / 2) * 20;
            toggleBtn(
              x,
              box.bottom + TOGGLE_DY,
              false,
              `Klap ${directChildren.length} ${directChildren.length === 1 ? "kind" : "kinderen"} in`,
              family.key,
              () => {
                state.collapsed.add(pid);
                renderCanvasView();
              }
            );
          });
        }
      }
    });
  }

  // 4. Geneanet-style Person Cards
  const nodeLayer = svgEl("g", { id: "layer-nodes", class: "layer-nodes", style: "z-index:1" });

  for (const [pid, pos] of Object.entries(nodeBoxes)) {
    const p = DATA.persons[pid];
    const isAnchor = pid === state.anchorId;
    const isFocusCenter = isFocusMode && pid === layout.focusId;
    const isSpouse = Boolean(p.is_spouse_node);
    const isSelected = state.selectedType === "person" && state.selectedId === pid;
    const isHighlighted = isFocusCenter || (!isFocusMode && isSelected);
    const isMatch = hasSearch && state.matchedPersonIds.has(pid);
    const isDimmed = hasSearch && !isMatch;
    const isUnlinked = !isSpouse && p.gen_is_estimated && (nonConflictParentsByChild[pid] || []).length === 0 && (childrenByParent[pid] || []).length === 0;
    const statusColor = (STATUS_META[p.evidence_status] || STATUS_META.unverified).color;

    const isFemale = String(p.sex || "").trim().toLowerCase() === "female" || String(p.sex || "").trim().toLowerCase() === "f";
    const cardRadius = isFemale ? 14 : 2;
    const cardClip = isFemale ? "url(#clip-card-female)" : "url(#clip-card-rect)";

    const classes = ["node-group"];
    if (isFemale) classes.push("sex-female");
    if (isAnchor) classes.push("anchor");
    if (isSpouse) classes.push("spouse-node");
    if (isHighlighted) classes.push("is-highlighted");
    if (isMatch) classes.push("match");
    if (isDimmed) classes.push("dimmed");
    if (isUnlinked) classes.push("unlinked");

    const g = svgEl("g", {
      class: classes.join(" "),
      transform: `translate(${pos.x}, ${pos.y})`,
    });

    const statusText = (STATUS_META[p.evidence_status] || {}).label || p.evidence_status;
    const tooltipDates = (p.date_summary && (p.date_summary.startsWith("vermeld:") || p.date_summary === "datering onbekend"))
      ? `* ? · † ? (${p.date_summary})`
      : p.date_summary;
    g.appendChild(svgEl("title", {}, `${p.full_name || p.display_name}\n${tooltipDates} · ${p.gen_tooltip_label || p.gen_label}\nBewijsniveau: ${statusText}\n(* geboren · ~ gedoopt · † overleden · □ begraven · ? onbekend)`));

    g.appendChild(svgEl("rect", {
      class: "node-card",
      width: CARD_W,
      height: CARD_H,
      rx: cardRadius,
      ry: cardRadius,
    }));

    // Status indicators clipped cleanly to card shape (crisp rect for male, rounded rect for female)
    const accentG = svgEl("g", { "clip-path": cardClip });
    accentG.appendChild(svgEl("rect", {
      x: 0.5,
      y: 0.5,
      width: 4.5,
      height: CARD_H - 1,
      fill: statusColor,
    }));
    accentG.appendChild(svgEl("rect", {
      class: "node-status-strip",
      x: 0,
      y: CARD_H - 9,
      width: CARD_W,
      height: 9,
      fill: statusColor,
    }));
    g.appendChild(accentG);

    // Normal compact detail content (full width without avatar, with subtle ♂/♀ symbol)
    const detailG = svgEl("g", { class: "node-detail-group" });
    const textX = 12;
    const sexMeta = getSexMeta(p.sex);
    const wrapped = wrapCardNameFull(p.display_name, sexMeta.sym ? 26 : 28);
    const nameCls = wrapped.size === "xs" ? "node-name-xs" : (wrapped.size === "sm" ? "node-name-sm" : "node-name");
    const dateLines = splitCardDatesNoTruncate(p.date_summary);
    const dateCls = dl => [
      "node-dates",
      dl.unknown ? "node-dates-unknown" : "",
      dl.estimated ? "node-dates-estimated" : "",
    ].filter(Boolean).join(" ");

    if (wrapped.lines.length === 1 && dateLines.length <= 1) {
      appendCardNameLine(detailG, nameCls, textX, 24, wrapped.lines[0], sexMeta);
      if (dateLines[0]) detailG.appendChild(svgEl("text", { class: dateCls(dateLines[0]), x: textX, y: 42 }, dateLines[0].text));
    } else if (wrapped.lines.length === 1 && dateLines.length > 1) {
      appendCardNameLine(detailG, nameCls, textX, 19, wrapped.lines[0], sexMeta);
      detailG.appendChild(svgEl("text", { class: dateCls(dateLines[0]), x: textX, y: 35 }, dateLines[0].text));
      detailG.appendChild(svgEl("text", { class: dateCls(dateLines[1]), x: textX, y: 48 }, dateLines[1].text));
    } else if (wrapped.lines.length > 1 && dateLines.length <= 1) {
      appendCardNameLine(detailG, nameCls, textX, 18, wrapped.lines[0], sexMeta);
      detailG.appendChild(svgEl("text", { class: nameCls, x: textX, y: 31 }, wrapped.lines[1]));
      if (dateLines[0]) detailG.appendChild(svgEl("text", { class: dateCls(dateLines[0]), x: textX, y: 48 }, dateLines[0].text));
    } else {
      appendCardNameLine(detailG, nameCls, textX, 16, wrapped.lines[0], sexMeta);
      detailG.appendChild(svgEl("text", { class: nameCls, x: textX, y: 28 }, wrapped.lines[1]));
      detailG.appendChild(svgEl("text", { class: dateCls(dateLines[0]), x: textX, y: 43 }, dateLines[0].text));
      detailG.appendChild(svgEl("text", { class: dateCls(dateLines[1]), x: textX, y: 55 }, dateLines[1].text));
    }

    // Subtle right-aligned tag at bottom right (★ Gen. 0 or Partner)
    const metaTag = isAnchor ? `★ ${p.gen_label}` : (isSpouse ? (p.spouse_role_label || "Partner") : p.gen_label);
    detailG.appendChild(svgEl("text", {
      class: "node-meta-tag",
      x: isFemale ? CARD_W - 10 : CARD_W - 7,
      y: CARD_H - 6,
    }, metaTag));

    g.appendChild(detailG);

    // Semantic zoom overview content (< 45%)
    const overviewG = svgEl("g", { class: "node-overview-group" });
    const ovWrapped = wrapCardNameFull(p.display_name, 17);
    if (ovWrapped.lines.length === 1) {
      overviewG.appendChild(svgEl("text", { class: "node-overview-name", x: CARD_W / 2, y: 31 }, ovWrapped.lines[0]));
    } else {
      overviewG.appendChild(svgEl("text", { class: "node-overview-name", x: CARD_W / 2, y: 21 }, ovWrapped.lines[0]));
      overviewG.appendChild(svgEl("text", { class: "node-overview-name", x: CARD_W / 2, y: 39 }, ovWrapped.lines[1]));
    }
    g.appendChild(overviewG);

    // Hover highlights connected orthogonal lines
    g.addEventListener("mouseenter", () => highlightRelatedEdges(pid));
    g.addEventListener("mouseleave", () => highlightRelatedEdges(state.selectedType === "person" ? state.selectedId : null));

    g.addEventListener("click", ev => {
      ev.stopPropagation();
      if (isFocusMode && pid !== layout.focusId) {
        setFocusPerson(pid, true);
        selectPerson(pid, true);
      } else {
        selectPerson(pid, false);
      }
    });
    nodeLayer.appendChild(g);
  }
  vp.appendChild(nodeLayer);
  renderNodeControls();
  vp.appendChild(badgeLayer);

  applyTransform();
}

// ===== List / Indented Tree View =====
function renderListView() {
  const inner = document.getElementById("list-inner");
  if (!inner) return;
  inner.innerHTML = "";

  const hasSearch = state.searchQuery.trim().length > 0;
  const forceOpen = new Set();
  if (hasSearch) {
    state.matchedPersonIds.forEach(mid => {
      const mp = DATA.persons[mid];
      if (mp && mp.is_spouse_node && mp.partner_of) forceOpen.add(mp.partner_of);
      const stack = [...(nonConflictParentsByChild[mid] || [])];
      while (stack.length) {
        const cur = stack.pop();
        if (!forceOpen.has(cur)) {
          forceOpen.add(cur);
          (nonConflictParentsByChild[cur] || []).forEach(par => stack.push(par));
        }
      }
    });
  }

  for (const isl of DATA.islands) {
    const members = Object.values(DATA.persons).filter(p => p.island === isl.id);
    if (!members.length) continue;

    const memberSet = new Set(members.map(m => m.id));
    const isIslandCollapsed = state.listCollapsedIslands.has(isl.id) && !hasSearch;

    const roots = members.filter(m => {
      if (m.is_spouse_node && m.partner_of && memberSet.has(m.partner_of)) return false;
      const inIslandPars = (nonConflictParentsByChild[m.id] || []).filter(par => memberSet.has(par));
      return inIslandPars.length === 0;
    });
    roots.sort((a, b) => {
      if (a.id === state.anchorId) return -1;
      if (b.id === state.anchorId) return 1;
      if (a.gen_row !== b.gen_row) return a.gen_row - b.gen_row;
      return comparePersonsChrono(a, b);
    });

    const card = document.createElement("section");
    card.className = "list-island";
    card.id = `list-island-${isl.id}`;

    const head = document.createElement("div");
    head.className = "list-island-head";
    head.style.background = isl.bg;
    head.style.borderLeft = `4px solid ${isl.accent}`;
    head.innerHTML = `
      <span style="font-size:12px;font-weight:800;color:${isl.accent};">${isIslandCollapsed ? "▸" : "▾"}</span>
      <div>
        <div class="list-island-title">${escapeHtml(isl.title)}</div>
        <div class="list-island-sub">${escapeHtml(isl.subtitle)}</div>
      </div>
      <span class="list-island-count">${members.length} personen</span>
    `;
    head.addEventListener("click", () => {
      if (state.listCollapsedIslands.has(isl.id)) state.listCollapsedIslands.delete(isl.id);
      else state.listCollapsedIslands.add(isl.id);
      renderListView();
    });
    card.appendChild(head);

    const body = document.createElement("div");
    body.className = "list-island-body" + (isIslandCollapsed ? " collapsed" : "");

    const renderedInIsland = new Set();

    function buildTreeNode(pid) {
      if (renderedInIsland.has(pid)) return null;
      renderedInIsland.add(pid);
      const p = DATA.persons[pid];
      if (!p) return null;

      const kids = (childrenByParent[pid] || []).filter(cid => memberSet.has(cid) && !renderedInIsland.has(cid));
      const hasKids = kids.length > 0;
      const isCol = hasKids && state.listCollapsed.has(pid) && !forceOpen.has(pid);

      const spouseIds = (spousesByPrimary[pid] || []).filter(sid => memberSet.has(sid));
      const spouseMatch = hasSearch && spouseIds.some(sid => state.matchedPersonIds.has(sid));
      const selfMatch = hasSearch && (state.matchedPersonIds.has(pid) || spouseMatch);

      const incomingEdges = DATA.edges.filter(e => e.edge_type === "parent_child" && e.target === pid);
      const statusForFilter = incomingEdges.length
        ? incomingEdges.some(e => state.activeStatuses.has(e.status))
        : state.activeStatuses.has(p.evidence_status);

      const nodeWrap = document.createElement("div");
      nodeWrap.className = "tree-node";

      const row = document.createElement("div");
      row.id = `list-row-${pid}`;
      row.className = "tree-row" +
        (state.selectedType === "person" && state.selectedId === pid ? " selected" : "") +
        (selfMatch ? " match" : "") +
        ((hasSearch && !selfMatch) || !statusForFilter ? " dimmed" : "");

      if (hasKids) {
        const tBtn = document.createElement("button");
        tBtn.className = "tree-toggle";
        tBtn.title = isCol ? "Tak uitklappen" : "Tak inklappen";
        tBtn.textContent = isCol ? "▸" : "▾";
        tBtn.addEventListener("click", ev => {
          ev.stopPropagation();
          if (state.listCollapsed.has(pid)) state.listCollapsed.delete(pid);
          else state.listCollapsed.add(pid);
          renderListView();
        });
        row.appendChild(tBtn);
      } else {
        const dot = document.createElement("span");
        dot.className = "tree-leaf-dot";
        dot.textContent = "•";
        row.appendChild(dot);
      }

      const nameEl = document.createElement("span");
      nameEl.className = "tree-name";
      nameEl.innerHTML = (pid === state.anchorId ? `<span class="tree-anchor-star">★ </span>` : "") + sexBadgeHtml(p.sex) + escapeHtml(p.display_name);
      row.appendChild(nameEl);

      const datesEl = document.createElement("span");
      datesEl.className = "tree-dates";
      datesEl.title = (p.date_summary && (p.date_summary.startsWith("vermeld:") || p.date_summary === "datering onbekend"))
        ? `* ? · † ? (${p.date_summary}) — * geboren · ~ gedoopt · † overleden · □ begraven · ? onbekend`
        : "* geboren · ~ gedoopt · † overleden · □ begraven · ? onbekend";
      datesEl.innerHTML = formatDateSummaryHtml(p.date_summary);
      row.appendChild(datesEl);

      const genEl = document.createElement("span");
      genEl.className = "tree-gen";
      genEl.textContent = p.gen_label;
      row.appendChild(genEl);

      if (hasKids) {
        const kidsBtn = document.createElement("button");
        kidsBtn.className = "tree-kids-pill";
        kidsBtn.textContent = `${isCol ? "▸" : "▾"} ${kids.length} ${kids.length === 1 ? "kind" : "kinderen"}`;
        kidsBtn.addEventListener("click", ev => {
          ev.stopPropagation();
          if (state.listCollapsed.has(pid)) state.listCollapsed.delete(pid);
          else state.listCollapsed.add(pid);
          renderListView();
        });
        row.appendChild(kidsBtn);
      }

      spouseIds.forEach(sid => {
        const sp = DATA.persons[sid];
        if (!sp) return;
        const chip = document.createElement("button");
        chip.className = "tree-spouse-chip";
        chip.title = "∞ Huwelijk / partner";
        chip.innerHTML = `∞ ${sexBadgeHtml(sp.sex)}${escapeHtml(sp.display_name)}`;
        chip.addEventListener("click", ev => {
          ev.stopPropagation();
          selectPerson(sid, false);
        });
        row.appendChild(chip);
      });

      const badgeWrap = document.createElement("span");
      badgeWrap.className = "tree-badges";
      const vitMeta = STATUS_META[p.vital_evidence_status] || STATUS_META.unverified;
      badgeWrap.innerHTML = `<span class="badge badge-${escapeHtml(p.vital_evidence_status)}">${escapeHtml(vitMeta.short)}</span>` +
        (p.has_conflict ? `<span class="badge badge-conflict">conflict</span>` : "");

      const focBtn = document.createElement("button");
      focBtn.className = "tree-focus-btn";
      focBtn.textContent = "Stamboom";
      focBtn.title = "Open in Stamboom (Focus-weergave)";
      focBtn.addEventListener("click", ev => {
        ev.stopPropagation();
        setFocusPerson(pid, true);
        selectPerson(pid, true);
      });
      badgeWrap.appendChild(focBtn);
      row.appendChild(badgeWrap);

      row.addEventListener("click", () => selectPerson(pid, false));
      nodeWrap.appendChild(row);

      if (hasKids) {
        const childWrap = document.createElement("div");
        childWrap.className = "tree-children" + (isCol ? " collapsed" : "");
        kids.forEach(cid => {
          const chEl = buildTreeNode(cid);
          if (chEl) childWrap.appendChild(chEl);
        });
        nodeWrap.appendChild(childWrap);
      }
      return nodeWrap;
    }

    roots.forEach(r => {
      const el = buildTreeNode(r.id);
      if (el) body.appendChild(el);
    });
    members.forEach(m => {
      if (!renderedInIsland.has(m.id) && !(m.is_spouse_node && m.partner_of && memberSet.has(m.partner_of))) {
        const el = buildTreeNode(m.id);
        if (el) body.appendChild(el);
      }
    });

    card.appendChild(body);
    inner.appendChild(card);
  }
}

// ===== Right Sidebar (Geneanet-style: Individual | Family) =====
function statusBadge(status, useShort = false) {
  const m = STATUS_META[status] || { label: status || "onbekend", short: status || "onbekend" };
  return `<span class="badge badge-${escapeHtml(status)}">${escapeHtml(useShort ? m.short : m.label)}</span>`;
}

function renderSourceList(sourceRefs) {
  if (!sourceRefs || !sourceRefs.length) {
    return `<div style="font-size:11px;color:#94a3b8;font-style:italic;">Geen bronverwijzingen opgegeven.</div>`;
  }
  return sourceRefs.map(ref => {
    const src = DATA.sources[ref.source_id] || {};
    const stype = src.source_type || "secondary";
    return `
      <div class="source-item">
        <div class="source-head">
          <span class="source-id">${escapeHtml(ref.source_id)}</span>
          <span class="badge badge-${escapeHtml(stype)}">${escapeHtml(SOURCE_TYPE_LABEL[stype] || stype)}</span>
        </div>
        <div class="source-title">${escapeHtml(src.title || ref.source_id)}</div>
        ${stype === "legacy_import" ? `<div class="source-legacy-note">Ruwe schets — alleen herkomst-/zoekhint, geen bewijs.</div>` : ""}
        ${ref.location ? `<div class="source-loc">${escapeHtml(ref.location)}</div>` : ""}
        ${src.local_path ? `<div class="source-path">${escapeHtml(src.local_path)}</div>` : ""}
      </div>
    `;
  }).join("");
}

function renderClaimCard(cid) {
  const cl = DATA.claims[cid];
  if (!cl) return "";
  const bItem = cl.backlog_ref && DATA.backlog[cl.backlog_ref];
  const positionsHtml = (cl.positions || []).map(pos => `
    <div class="position-card">
      <div class="position-label">${escapeHtml(pos.label)}</div>
      <div>${escapeHtml(pos.assertion)}</div>
      <div class="position-ev">
        ${(pos.evidence || []).map(ev => {
          const src = DATA.sources[ev.source_id] || {};
          const legacyHint = src.source_type === "legacy_import";
          return `<div><strong>${escapeHtml(ev.source_id)}</strong>${legacyHint ? ` <span class="badge badge-legacy_import">alleen hint</span>` : ""}${ev.location ? ` — ${escapeHtml(ev.location)}` : ""}${src.local_path ? `<br><span style="font-family:var(--font-mono);font-size:9px;color:#64748b;">${escapeHtml(src.local_path)}</span>` : ""}</div>`;
        }).join("")}
      </div>
    </div>
  `).join("");

  return `
    <div class="claim-card ${escapeHtml(cl.status)}">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;flex-wrap:wrap;">
        <span style="font-family:var(--font-mono);font-size:10.5px;font-weight:700;">${escapeHtml(cl.id)}</span>
        <div style="display:flex;gap:4px;align-items:center;">
          ${bItem ? `<span class="badge" style="background:#e2e8f0;color:#334155;">${escapeHtml(bItem.id)}</span>` : ""}
          ${statusBadge(cl.status, true)}
        </div>
      </div>
      <div class="claim-statement">${escapeHtml(cl.statement)}</div>
      ${positionsHtml ? `<div class="positions-grid">${positionsHtml}</div>` : ""}
      ${cl.resolution_criteria ? `<div class="resolution-box"><strong>Criterium:</strong> ${escapeHtml(cl.resolution_criteria)}</div>` : ""}
    </div>
  `;
}

function buildIndividualTabHtml(p) {
  const pid = p.id;

  // Generation strip — rendered exclusively from the BFS generation model.
  let genHtml = "";
  if (p.gen_row !== null && p.gen_row !== undefined) {
    const anchor = DATA.persons[state.anchorId];
    const anchorName = anchor ? anchor.display_name : state.anchorId;
    const relation = p.generation_local ? "lokale component" : `t.o.v. ${anchorName}`;
    genHtml = `
      <div class="gen-strip ${p.id === state.anchorId ? "anchor" : ""}">
        <strong>${escapeHtml(p.gen_tooltip_label || p.gen_label)}</strong> ${p.id === state.anchorId ? "★ — Gekozen anker" : escapeHtml(relation)}
        <div style="margin-top:3px;font-size:11px;">${escapeHtml(p.generation_basis || "")}</div>
      </div>
    `;
  }

  // Estimated birth is deliberately outside the structured vital-event list.
  const estimatedBirth = p.show_estimated_birth ? p.estimated_birth : null;
  let estimatedBirthHtml = "";
  if (estimatedBirth) {
    const estimatedRange = estimatedBirth.earliest === estimatedBirth.latest
      ? String(estimatedBirth.earliest)
      : `${estimatedBirth.earliest}–${estimatedBirth.latest}`;
    estimatedBirthHtml = `
      <div class="sb-section estimated-birth-panel">
        <div class="sb-section-label">Geschatte geboorte — werkhypothese</div>
        <div class="estimated-birth-value date-estimated">* schatting ${escapeHtml(estimatedRange)} (midden: ${escapeHtml(estimatedBirth.midpoint)})</div>
        <div class="estimated-birth-basis">${escapeHtml(estimatedBirth.basis || "")}</div>
      </div>
    `;
  }

  // Structured events list: Geboorte, Doop, Huwelijk(en), Overlijden, Begrafenis + overige
  const eventRows = [];

  function makeEventRow(label, ev, extraSub = "") {
    if (!ev) {
      return `
        <div class="ev-row">
          <div class="ev-row-head">
            <span class="ev-type-lbl">${escapeHtml(label)}</span>
            <span class="ev-date-val empty">onbekend</span>
          </div>
        </div>
      `;
    }
    const dateStr = formatEventDateFull(ev);
    const rawText = (ev.date && ev.date.raw_text) || "";
    const srcShort = (ev.sources || []).map(s => s.source_id).join(", ");
    return `
      <div class="ev-row">
        <div class="ev-row-head">
          <span class="ev-type-lbl">${escapeHtml(label)}</span>
          <span class="ev-date-val">${escapeHtml(dateStr)}</span>
        </div>
        ${extraSub ? `<div class="ev-place" style="font-weight:600;color:var(--text);">${extraSub}</div>` : ""}
        ${ev.place ? `<div class="ev-place">${escapeHtml(ev.place)}</div>` : ""}
        ${rawText ? `<div class="ev-raw">“${escapeHtml(rawText)}”</div>` : ""}
        ${ev.notes ? `<div class="ev-raw" style="font-style:normal;color:#475569;">${escapeHtml(ev.notes)}</div>` : ""}
        <div class="ev-meta">
          ${statusBadge(ev.status, true)}
          ${srcShort ? `<span class="ev-src-short">${escapeHtml(srcShort)}</span>` : ""}
        </div>
      </div>
    `;
  }

  const ve = p.vital_events || {};
  eventRows.push(makeEventRow("Geboorte", ve.birth ? DATA.events[ve.birth] : null));
  eventRows.push(makeEventRow("Doop", ve.baptism ? DATA.events[ve.baptism] : null));

  const marEvents = marriageEventsByPerson[pid] || [];
  marEvents.forEach(mev => {
    const partnerIds = (mev.person_ids || []).filter(x => x !== pid);
    const partnerNames = partnerIds.map(x => (DATA.persons[x] ? DATA.persons[x].display_name : x)).join(", ");
    eventRows.push(makeEventRow("Huwelijk", mev, partnerNames ? `∞ ${escapeHtml(partnerNames)}` : ""));
  });

  eventRows.push(makeEventRow("Overlijden", ve.death ? DATA.events[ve.death] : null));
  eventRows.push(makeEventRow("Begrafenis", ve.burial ? DATA.events[ve.burial] : null));

  // Non-marriage other events
  const nonMarOthers = (p.other_event_ids || [])
    .map(eid => DATA.events[eid])
    .filter(ev => ev && ev.event_type !== "marriage");
  nonMarOthers.forEach(ev => {
    const lbl = EVENT_TYPE_LABEL[ev.event_type] || ev.event_type;
    eventRows.push(makeEventRow(lbl, ev));
  });

  const claimsHtml = (p.claim_ids || []).map(renderClaimCard).join("");
  const variants = (p.names && p.names.variants) || [];

  return `
    ${genHtml ? `<div class="sb-section">${genHtml}</div>` : ""}
    ${estimatedBirthHtml}

    <div class="sb-section">
      <div class="sb-section-label">Gebeurtenissen</div>
      <div class="ev-list">${eventRows.join("")}</div>
    </div>

    ${claimsHtml ? `
      <div class="sb-section">
        <div class="sb-section-label">Claims &amp; conflicten (${p.claim_ids.length})</div>
        ${claimsHtml}
      </div>
    ` : ""}

    <div class="sb-section">
      <div class="notes-panel">
        <div class="notes-panel-header">
          <span>Notities</span>
          <span style="font-size:10.5px;font-weight:500;opacity:0.9;">${(p.sources || []).length} bronnen</span>
        </div>
        <div class="notes-panel-body">
          ${variants.length ? `<div class="notes-variants"><strong>Varianten:</strong> ${variants.map(escapeHtml).join(" · ")}</div>` : ""}
          ${p.notes ? `<div class="notes-text">${escapeHtml(p.notes)}</div>` : `<div style="font-style:italic;color:#94a3b8;margin-bottom:8px;">Geen aanvullende notities.</div>`}
          <div class="notes-sources-title">Bronverwijzingen</div>
          ${renderSourceList(p.sources)}
        </div>
      </div>
    </div>
  `;
}

function buildFamilyTabHtml(p) {
  const pid = p.id;

  // 1. Parents
  const parentsHtml = (p.parents || []).map(par => {
    const parObj = DATA.persons[par.person_id];
    const roleLbl = par.role === "father" ? "Vader" : (par.role === "mother" ? "Moeder" : "Ouder");
    const col = statusBorderColor(par.status);
    if (!parObj) {
      return `
        <div class="fam-card static" style="border-left-color:${col};">
          <div class="fam-info">
            <div class="fam-role">${roleLbl}</div>
            <div class="fam-name">${escapeHtml(par.person_id)}</div>
          </div>
          ${statusBadge(par.status, true)}
        </div>
      `;
    }
    return `
      <button class="fam-card" style="border-left-color:${col};" data-jump="${escapeHtml(parObj.id)}">
        <div class="fam-info">
          <div class="fam-role">${roleLbl}</div>
          <div class="fam-name">${sexBadgeHtml(parObj.sex)}${escapeHtml(parObj.display_name)}</div>
          <div class="fam-sub" title="* geboren · ~ gedoopt · † overleden · □ begraven · ? onbekend">${formatDateSummaryHtml(parObj.date_summary)}</div>
        </div>
        ${statusBadge(par.status, true)}
      </button>
    `;
  }).join("");

  // 2. Spouses (with linked marriage date if present)
  const marEvents = marriageEventsByPerson[pid] || [];
  const spousesHtml = (p.spouses || []).map(sp => {
    const spObj = sp.person_id ? DATA.persons[sp.person_id] : null;
    const matchedMar = sp.person_id
      ? marEvents.find(ev => (ev.person_ids || []).includes(sp.person_id))
      : null;
    const marInfo = matchedMar
      ? `∞ ${formatEventDateFull(matchedMar)}${matchedMar.place ? ` · ${matchedMar.place}` : ""}`
      : (spObj ? spObj.date_summary : "");
    const col = statusBorderColor(sp.status);

    if (!spObj) {
      return `
        <div class="fam-card static" style="border-left-color:${col};">
          <div class="fam-info">
            <div class="fam-role">Partner</div>
            <div class="fam-name">${escapeHtml(sp.name || "Onbekend")}</div>
            ${marInfo ? `<div class="fam-sub">${escapeHtml(marInfo)}</div>` : ""}
          </div>
          ${statusBadge(sp.status, true)}
        </div>
      `;
    }
    return `
      <button class="fam-card" style="border-left-color:${col};" data-jump="${escapeHtml(spObj.id)}">
        <div class="fam-info">
          <div class="fam-role">${escapeHtml(spObj.spouse_role_label || "Partner")}</div>
          <div class="fam-name">${sexBadgeHtml(spObj.sex)}${escapeHtml(spObj.display_name)}</div>
          ${marInfo ? `<div class="fam-sub" title="∞ huwelijk · * geboren · ~ gedoopt · † overleden · □ begraven">${matchedMar ? escapeHtml(marInfo) : formatDateSummaryHtml(marInfo)}</div>` : ""}
        </div>
        ${statusBadge(sp.status, true)}
      </button>
    `;
  }).join("");

  // 3. Children (chronologically sorted)
  const childrenEdges = DATA.edges
    .filter(e => e.edge_type === "parent_child" && e.source === pid)
    .sort((a, b) => comparePersonsChrono(DATA.persons[a.target], DATA.persons[b.target]));
  const childrenHtml = childrenEdges.map(e => {
    const ch = DATA.persons[e.target];
    if (!ch) return "";
    const col = statusBorderColor(e.status);
    return `
      <button class="fam-card" style="border-left-color:${col};" data-jump="${escapeHtml(ch.id)}">
        <div class="fam-info">
          <div class="fam-name">${sexBadgeHtml(ch.sex)}${escapeHtml(ch.display_name)}</div>
          <div class="fam-sub" title="* geboren · ~ gedoopt · † overleden · □ begraven · ? onbekend">${formatDateSummaryHtml(ch.date_summary)}</div>
        </div>
        ${statusBadge(e.status, true)}
      </button>
    `;
  }).join("");

  return `
    <div class="sb-section">
      <div class="sb-section-label">Ouders (${(p.parents || []).length})</div>
      ${parentsHtml || `<div style="font-size:11.5px;color:#94a3b8;font-style:italic;">Geen ouders gedocumenteerd.</div>`}
    </div>
    <div class="sb-section">
      <div class="sb-section-label">Partner(s) (${(p.spouses || []).length})</div>
      ${spousesHtml || `<div style="font-size:11.5px;color:#94a3b8;font-style:italic;">Geen partner gedocumenteerd.</div>`}
    </div>
    <div class="sb-section">
      <div class="sb-section-label">Kinderen (${childrenEdges.length})</div>
      ${childrenHtml || `<div style="font-size:11.5px;color:#94a3b8;font-style:italic;">Geen kinderen gedocumenteerd.</div>`}
    </div>
  `;
}

function renderSidebarForCurrentSelection() {
  if (state.selectedType === "edge" && state.selectedId) {
    renderEdgeSidebar(state.selectedId);
  } else {
    const pid = (state.selectedId && DATA.persons[state.selectedId]) ? state.selectedId : state.focusId;
    renderPersonSidebar(pid);
  }
}

function renderPersonSidebar(pid) {
  const p = DATA.persons[pid];
  if (!p) return;

  const isl = DATA.islands.find(i => i.id === p.island);

  document.getElementById("sidebar-title").innerHTML = `${sexBadgeHtml(p.sex)}${escapeHtml(p.full_name || p.display_name)}`;
  document.getElementById("sidebar-subtitle").textContent = p.id;

  const metaRow = document.getElementById("sidebar-meta-row");
  metaRow.innerHTML = `
    ${isl ? `<span class="badge badge-island"><span class="island-dot" style="background:${isl.accent};width:6px;height:6px;"></span> ${escapeHtml(isl.short_label || isl.title)}</span>` : ""}
    ${statusBadge(p.evidence_status, false)}
    ${p.living ? `<span class="badge" style="background:#fef3c7;color:#92400e;">🔒 Levend</span>` : ""}
  `;

  const actionsRow = document.getElementById("sidebar-actions");
  actionsRow.innerHTML = `
    <button class="sidebar-action-btn primary" id="sb-act-focus">Focus in stamboom</button>
    <button class="sidebar-action-btn" id="sb-act-canvas">Toon op kaart</button>
  `;
  document.getElementById("sb-act-focus").addEventListener("click", () => {
    setFocusPerson(pid, true);
    selectPerson(pid, true);
  });
  document.getElementById("sb-act-canvas").addEventListener("click", () => {
    setViewMode("canvas", true);
    focusPerson(pid);
  });

  document.getElementById("sidebar-footer").classList.remove("hidden");
  updateSidebarTabButtons();

  const body = document.getElementById("sidebar-body");
  body.innerHTML = state.sidebarTab === "family"
    ? buildFamilyTabHtml(p)
    : buildIndividualTabHtml(p);

  body.querySelectorAll("[data-jump]").forEach(btn => {
    btn.addEventListener("click", () => focusPerson(btn.getAttribute("data-jump")));
  });
}

function renderEdgeSidebar(edgeId) {
  const e = DATA.edges.find(x => x.id === edgeId);
  if (!e) return;

  const p1 = DATA.persons[e.source];
  const p2 = DATA.persons[e.target];
  const coParentEdges = e.edge_type === "parent_child"
    ? DATA.edges.filter(x => x.edge_type === "parent_child" && x.target === e.target && x.source !== e.source && spouseEdgeByPair[`${e.source}__${x.source}`])
    : [];
  const coParent = coParentEdges.length ? DATA.persons[coParentEdges[0].source] : null;

  const typeLabel = e.edge_type === "spouse"
    ? "Huwelijk / Partnerrelatie (∞)"
    : e.edge_type === "parent_child"
      ? (coParent ? "Ouderpaar → Kind" : (e.role === "father" ? "Vader → Kind" : e.role === "mother" ? "Moeder → Kind" : "Ouder → Kind"))
      : "Relatie / Claim";

  document.getElementById("sidebar-title").textContent = typeLabel;
  document.getElementById("sidebar-subtitle").textContent = coParent
    ? `${e.source} ∞ ${coParent.id} → ${e.target}`
    : `${e.source} ${e.edge_type === "spouse" ? "∞" : "↔"} ${e.target}`;

  document.getElementById("sidebar-meta-row").innerHTML = `
    ${statusBadge(e.status, false)}
    ${e.cross_island ? `<span class="badge badge-island">Tussen eilanden</span>` : ""}
  `;
  document.getElementById("sidebar-actions").innerHTML = "";
  document.getElementById("sidebar-footer").classList.add("hidden");

  const mergedEdgeSources = [...(e.sources || [])];
  if (coParentEdges.length) {
    const seen = new Set(mergedEdgeSources.map(s => `${s.source_id}||${s.location || ""}`));
    (coParentEdges[0].sources || []).forEach(s => {
      const k = `${s.source_id}||${s.location || ""}`;
      if (!seen.has(k)) { seen.add(k); mergedEdgeSources.push(s); }
    });
  }

  const body = document.getElementById("sidebar-body");
  body.innerHTML = `
    <div class="sb-section">
      <div class="sb-section-label">Verbonden personen</div>
      ${p1 ? `<button class="fam-card" style="border-left-color:${statusBorderColor(p1.evidence_status)};" data-jump="${escapeHtml(p1.id)}"><div class="fam-info"><div class="fam-name">${sexBadgeHtml(p1.sex)}${escapeHtml(p1.display_name)}</div><div class="fam-sub">${formatDateSummaryHtml(p1.date_summary)}</div></div></button>` : ""}
      ${coParent ? `<button class="fam-card" style="border-left-color:${statusBorderColor(coParent.evidence_status)};" data-jump="${escapeHtml(coParent.id)}"><div class="fam-info"><div class="fam-role">Partner</div><div class="fam-name">${sexBadgeHtml(coParent.sex)}${escapeHtml(coParent.display_name)}</div><div class="fam-sub">${formatDateSummaryHtml(coParent.date_summary)}</div></div></button>` : ""}
      ${p2 ? `<button class="fam-card" style="border-left-color:${statusBorderColor(p2.evidence_status)};" data-jump="${escapeHtml(p2.id)}"><div class="fam-info"><div class="fam-name">${sexBadgeHtml(p2.sex)}${escapeHtml(p2.display_name)}</div><div class="fam-sub">${formatDateSummaryHtml(p2.date_summary)}</div></div></button>` : ""}
    </div>

    ${e.claim_id ? `
      <div class="sb-section">
        <div class="sb-section-label">Gekoppelde claim &amp; posities</div>
        ${renderClaimCard(e.claim_id)}
      </div>
    ` : ""}

    <div class="sb-section">
      <div class="notes-panel">
        <div class="notes-panel-header">
          <span>Bronverwijzingen</span>
          <span style="font-size:10.5px;font-weight:500;opacity:0.9;">${mergedEdgeSources.length}</span>
        </div>
        <div class="notes-panel-body">
          ${renderSourceList(mergedEdgeSources)}
        </div>
      </div>
    </div>
  `;

  body.querySelectorAll("[data-jump]").forEach(btn => {
    btn.addEventListener("click", () => focusPerson(btn.getAttribute("data-jump")));
  });
}

function selectPerson(pid, skipRender = false) {
  state.selectedType = "person";
  state.selectedId = pid;
  if (!skipRender) renderActiveView();
  renderPersonSidebar(pid);
}

function selectEdge(edgeId) {
  state.selectedType = "edge";
  state.selectedId = edgeId;
  renderActiveView();
  renderEdgeSidebar(edgeId);
  if (!state.sidebarOpen) toggleSidebar(true);
}

// ===== Pan & Zoom =====
function initPanZoom() {
  const container = document.getElementById("canvas-container");
  let dragging = false;
  let startX = 0, startY = 0;
  let origX = 0, origY = 0;

  container.addEventListener("mousedown", ev => {
    if (ev.button !== 0) return;
    if (ev.target.closest(".focus-bar") || ev.target.closest(".floating-tools")) return;
    dragging = true;
    startX = ev.clientX;
    startY = ev.clientY;
    origX = state.transform.x;
    origY = state.transform.y;
    container.classList.add("dragging");
  });

  window.addEventListener("mousemove", ev => {
    if (!dragging) return;
    state.transform.x = origX + (ev.clientX - startX);
    state.transform.y = origY + (ev.clientY - startY);
    applyTransform();
  });

  window.addEventListener("mouseup", () => {
    if (!dragging) return;
    dragging = false;
    container.classList.remove("dragging");
  });

  container.addEventListener("wheel", ev => {
    ev.preventDefault();
    const rect = container.getBoundingClientRect();
    const mx = ev.clientX - rect.left;
    const my = ev.clientY - rect.top;
    const factor = ev.deltaY < 0 ? 1.12 : 0.89;
    const newK = Math.min(2.4, Math.max(0.18, state.transform.k * factor));
    const ratio = newK / state.transform.k;
    state.transform.x = mx - (mx - state.transform.x) * ratio;
    state.transform.y = my - (my - state.transform.y) * ratio;
    state.transform.k = newK;
    applyTransform();
  }, { passive: false });

  // Note: Clicking empty canvas intentionally does NOT auto-close the side panel!

  let touchId = null;
  container.addEventListener("touchstart", ev => {
    if (ev.touches.length === 1) {
      touchId = ev.touches[0].identifier;
      startX = ev.touches[0].clientX;
      startY = ev.touches[0].clientY;
      origX = state.transform.x;
      origY = state.transform.y;
    }
  }, { passive: true });
  container.addEventListener("touchmove", ev => {
    if (ev.touches.length === 1 && touchId !== null) {
      state.transform.x = origX + (ev.touches[0].clientX - startX);
      state.transform.y = origY + (ev.touches[0].clientY - startY);
      applyTransform();
    }
  }, { passive: true });
  container.addEventListener("touchend", () => { touchId = null; });
}

// ===== Search =====
function initSearch() {
  const input = document.getElementById("search-input");
  const clearBtn = document.getElementById("search-clear");
  const resultsEl = document.getElementById("search-results");

  function updateSearch() {
    const q = input.value.trim().toLowerCase();
    state.searchQuery = q;
    clearBtn.classList.toggle("visible", q.length > 0);
    state.matchedPersonIds.clear();

    if (!q) {
      resultsEl.classList.remove("open");
      resultsEl.innerHTML = "";
      renderActiveView();
      return;
    }

    const matches = Object.values(DATA.persons).filter(p => p.search_text.includes(q));
    matches.forEach(m => state.matchedPersonIds.add(m.id));
    renderActiveView();

    if (!matches.length) {
      resultsEl.innerHTML = `<div class="search-item"><span class="search-item-meta">Geen resultaten voor “${escapeHtml(input.value)}”</span></div>`;
    } else {
      resultsEl.innerHTML = matches.slice(0, 60).map(m => `
        <div class="search-item" data-pid="${escapeHtml(m.id)}">
          <div>
            <div class="search-item-name">${escapeHtml(m.display_name)}</div>
            <div class="search-item-meta">${formatDateSummaryHtml(m.date_summary)} · ${escapeHtml(m.gen_label)}</div>
          </div>
          ${statusBadge(m.evidence_status, true)}
        </div>
      `).join("");
      resultsEl.querySelectorAll("[data-pid]").forEach(item => {
        item.addEventListener("click", () => {
          resultsEl.classList.remove("open");
          focusPerson(item.getAttribute("data-pid"));
        });
      });
    }
    resultsEl.classList.add("open");
  }

  input.addEventListener("input", updateSearch);
  input.addEventListener("keydown", ev => {
    if (ev.key === "Enter" && state.matchedPersonIds.size > 0) {
      const first = [...state.matchedPersonIds][0];
      resultsEl.classList.remove("open");
      focusPerson(first);
    } else if (ev.key === "Escape") {
      input.value = "";
      updateSearch();
    }
  });
  clearBtn.addEventListener("click", () => {
    input.value = "";
    updateSearch();
    input.focus();
  });
  document.addEventListener("click", ev => {
    if (!ev.target.closest(".search-wrap")) resultsEl.classList.remove("open");
  });
}

// ===== Controls & Init =====
function initControls() {
  document.getElementById("btn-toggle-sidebar").addEventListener("click", () => toggleSidebar());
  document.getElementById("sidebar-divider-tab").addEventListener("click", () => toggleSidebar());

  // Sidebar bottom tabs: Individual | Family
  document.querySelectorAll(".sidebar-tab-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      const t = btn.getAttribute("data-sbtab");
      if (t && t !== state.sidebarTab) {
        state.sidebarTab = t;
        updateSidebarTabButtons();
        renderSidebarForCurrentSelection();
      }
    });
  });

  // Main view mode tabs: Stamboom | Lijst | Volledige kaart
  document.querySelectorAll(".mode-tab").forEach(btn => {
    btn.addEventListener("click", () => {
      const m = btn.getAttribute("data-mode");
      if (m && m !== state.viewMode) setViewMode(m, false);
    });
  });

  // Focus Back button
  document.getElementById("focus-back-btn").addEventListener("click", () => {
    if (!state.focusHistory.length) return;
    const prev = state.focusHistory.pop();
    setFocusPerson(prev, false);
    selectPerson(prev, true);
  });

  // Floating canvas controls
  document.getElementById("btn-fit").addEventListener("click", () => fitToView(1.02, 0.18));
  document.getElementById("btn-zoom-in").addEventListener("click", () => {
    state.transform.k = Math.min(2.4, state.transform.k * 1.2);
    applyTransform();
  });
  document.getElementById("btn-zoom-out").addEventListener("click", () => {
    state.transform.k = Math.max(0.18, state.transform.k * 0.82);
    applyTransform();
  });
  document.getElementById("btn-expand-all").addEventListener("click", () => {
    state.collapsed.clear();
    renderCanvasView();
  });
  document.getElementById("btn-collapse-all").addEventListener("click", () => {
    state.collapsed.clear();
    Object.values(DATA.persons).forEach(p => {
      if (!p.is_spouse_node && (childrenByParent[p.id] || []).length > 0 && (nonConflictParentsByChild[p.id] || []).length === 0) {
        state.collapsed.add(p.id);
      }
    });
    renderCanvasView();
  });

  // List view expand/collapse buttons
  document.getElementById("list-expand-all").addEventListener("click", () => {
    state.listCollapsed.clear();
    state.listCollapsedIslands.clear();
    renderListView();
  });
  document.getElementById("list-collapse-all").addEventListener("click", () => {
    Object.keys(DATA.persons).forEach(pid => {
      if ((childrenByParent[pid] || []).length > 0 && (nonConflictParentsByChild[pid] || []).length > 0) {
        state.listCollapsed.add(pid);
      }
    });
    renderListView();
  });
}

function init() {
  rebuildGenerationModel(state.focusId);
  const nPersons = Object.keys(DATA.persons).length;
  const nSources = Object.keys(DATA.sources).length;
  const nConflicts = Object.values(DATA.claims).filter(c => c.status === "conflict").length;
  const nUnverified = DATA.edges.filter(e => e.status === "unverified").length;
  const privTag = DATA.privacy_mode === "private_local"
    ? " · 🔒 Privé"
    : (DATA.privacy_mode === "public_anonymized" ? " · Geanonimiseerd" : "");
  document.getElementById("meta-summary").textContent =
    `${nPersons} personen · ${nSources} bronnen · ${nUnverified} relaties nog te verifiëren · ${nConflicts} conflicten${privTag}`;

  renderLegend();
  renderIslandNav();
  initDefaultCanvasCollapse();
  state.canvasInitialized = true;
  applySidebarOpenState();
  initPanZoom();
  initSearch();
  initControls();
  setViewMode("focus", false);
  // Immediately populate right sidebar with the default focus person
  renderPersonSidebar(state.focusId);
}

window.addEventListener("resize", () => applyTransform());
init();
</script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Genereer zelfstandige HTML-stamboomviewer uit data/")
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parent.parent),
        help="Projectroot (standaard: bovenliggende map van scripts/)",
    )
    parser.add_argument(
        "--output",
        default="site/stamboom_viewer.html",
        help="Uitvoerpad relatief t.o.v. --root (standaard: site/stamboom_viewer.html)",
    )
    priv_group = parser.add_mutually_exclusive_group()
    priv_group.add_argument(
        "--include-living",
        action="store_true",
        help="Lokale privé-build: toon personen met living: true (en laad optioneel data/private/)",
    )
    priv_group.add_argument(
        "--anonymize-living",
        action="store_true",
        help="Publieke structuur-build: vervang personen met living: true door 'Privé (levend)' zonder persoonsgegevens",
    )
    args = parser.parse_args()

    project_root = Path(args.root).resolve()
    out_path = project_root / args.output

    payload = build_payload(
        project_root,
        include_living=args.include_living,
        anonymize_living=args.anonymize_living,
    )
    if not payload["persons"]:
        sys.exit(f"FOUT: Geen personen gevonden onder {project_root / 'data' / 'persons'}")

    # Escape </script> safely inside inline JSON
    json_str = json.dumps(payload, ensure_ascii=False, indent=None).replace("</", "<\\/")
    html = HTML_TEMPLATE.replace("__DATA_JSON__", json_str)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")

    print("=== STAMBOOMVIEWER GEGENEREERD ===")
    print(f"Uitvoer:    {out_path}")
    print(f"Privacymodus: {payload['privacy_mode']}")
    print(f"Grootte:    {out_path.stat().st_size / 1024:.1f} KB")
    print(
        f"Inhoud:     {len(payload['persons'])} personen, {len(payload['edges'])} verbindingen, "
        f"{len(payload['islands'])} eilanden, {len(payload['sources'])} bronnen, {len(payload['claims'])} claims"
    )


if __name__ == "__main__":
    main()
