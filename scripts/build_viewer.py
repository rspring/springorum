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
    """Chronological sort key: birth -> baptism -> estimated birth -> earliest known date."""
    for vkey in ("birth", "baptism"):
        ev = vital_resolved.get(vkey)
        norm = normalize_iso_date(((ev or {}).get("date") or {}).get("value"))
        if norm:
            return [0, norm, pid]

    # A documented work hypothesis is still the best available birth sort key.
    # Real birth/baptism events above always take precedence over this estimate.
    estimated_birth = p.get("estimated_birth")
    if isinstance(estimated_birth, dict) and all(
        type(estimated_birth.get(field)) is int
        for field in ("earliest", "latest", "midpoint")
    ):
        return [0, f"{estimated_birth['midpoint']:04d}-00-00", pid]

    # No birth, baptism or estimated birth: sort by earliest other known date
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
<title>Springorum — Stamboomviewer</title>
<style>
  :root {
    --bg: #f6f7f9; --panel: #ffffff; --ink: #1e293b; --muted: #64748b;
    --line: #cbd5e1; --accent: #0f766e;
    --green: #16a34a; --blue: #2563eb; --gray: #475569; --red: #dc2626;
  }
  * { box-sizing: border-box; }
  html, body { margin: 0; height: 100%; background: var(--bg); color: var(--ink);
    font: 14px/1.45 "Segoe UI", system-ui, sans-serif; }
  header { display: flex; align-items: center; gap: 18px; flex-wrap: wrap;
    padding: 8px 16px; background: var(--panel); border-bottom: 1px solid var(--line); }
  header h1 { font-size: 16px; margin: 0; color: var(--accent); }
  #meta-summary { color: var(--muted); font-size: 12px; }
  .ctl { display: inline-flex; align-items: center; gap: 6px; font-size: 13px;
    background: var(--bg); border: 1px solid var(--line); border-radius: 8px; padding: 4px 8px; }
  .ctl b { min-width: 90px; display: inline-block; }
  .ctl input[type=number] { width: 44px; text-align: center; border: 1px solid var(--line);
    border-radius: 6px; padding: 2px 4px; font: inherit; background: #fff; color: var(--ink); }
  button { font: inherit; cursor: pointer; border: 1px solid var(--line); background: #fff;
    border-radius: 6px; padding: 2px 9px; color: var(--ink); }
  button:hover { background: var(--bg); }
  main { display: flex; height: calc(100% - 49px); }
  #canvas-container { flex: 1; position: relative; overflow: hidden; }
  #tree-svg { width: 100%; height: 100%; display: block; cursor: grab; }
  #tree-svg:active { cursor: grabbing; }
  #sidebar { width: 340px; border-left: 1px solid var(--line); background: var(--panel);
    overflow-y: auto; padding: 14px 16px; display: none; }
  #sidebar.open { display: block; }
  #sidebar h2 { font-size: 15px; margin: 0 0 2px; }
  #sidebar .sub { color: var(--muted); font-size: 12px; margin-bottom: 10px; }
  #sidebar h3 { font-size: 12px; text-transform: uppercase; letter-spacing: .04em;
    color: var(--muted); margin: 14px 0 4px; border-bottom: 1px solid var(--line); padding-bottom: 2px; }
  #sidebar ul { margin: 4px 0; padding-left: 0; list-style: none; }
  #sidebar li { margin: 2px 0; }
  #sidebar a { color: var(--blue); cursor: pointer; text-decoration: none; }
  #sidebar a:hover { text-decoration: underline; }
  .badge { display: inline-block; font-size: 11px; border-radius: 8px; padding: 1px 8px;
    border: 1px solid var(--line); background: var(--bg); }
  .badge.proven_primary { color: var(--green); border-color: var(--green); }
  .badge.secondary_only { color: var(--blue); border-color: var(--blue); }
  .badge.unverified, .badge.legacy_import { color: var(--gray); }
  .badge.hypothesis { color: var(--gray); border-style: dashed; }
  .badge.conflict { color: var(--red); border-color: var(--red); border-style: dashed; }
  #legend { position: absolute; left: 12px; bottom: 12px; background: var(--panel);
    border: 1px solid var(--line); border-radius: 8px; padding: 8px 10px; font-size: 11px; color: var(--muted); }
  #legend .sw { display: inline-block; vertical-align: middle; margin-right: 6px; }
  /* SVG */
  .gen-line { stroke: #e2e8f0; stroke-width: 1; }
  .gen-label { fill: #94a3b8; font-size: 11px; }
  .node-card { fill: #fff; stroke: #cbd5e1; stroke-width: 1.5; }
  /* kaart-rand in de kleur van het bewijs: groen = primair, blauw = secundair, grijs = onbewezen */
  .node-card.ev-proven_primary { stroke: #16a34a; }
  .node-card.ev-secondary_only { stroke: #2563eb; }
  .node-card.ev-gray { stroke: #64748b; }
  .node-group.sex-male .node-card { border-left: 3px solid #93c5fd; }
  .node-group.sex-female .node-card { border-left: 3px solid #f9a8d4; }
  .node-group.focus .node-card { stroke-width: 3; fill: #f0fdfa; }
  .node-group.selected .node-card { stroke-width: 2.5; }
  .node-group { cursor: pointer; }
  .node-name { font-size: 13px; font-weight: 600; fill: #0f172a; }
  .node-surname { font-size: 12px; fill: #334155; }
  .node-dates { font-size: 11px; fill: #64748b; }
  .node-name, .node-surname, .node-dates { overflow-wrap: break-word; word-break: break-word; }
  .rel { fill: none; stroke-linecap: round; stroke-linejoin: round; }
  .rel-neutral { fill: none; stroke: #94a3b8; stroke-width: 1.5; }
  /* hypothese-claim-splines: amber, gestippeld, in eigen voorgrondlaag boven de kaarten */
  .hyp-spline { fill: none; stroke: #d97706; stroke-width: 2; stroke-dasharray: 7 5; stroke-linecap: round; }
  .hyp-hit { fill: none; stroke: transparent; stroke-width: 14; pointer-events: stroke; cursor: pointer; }
  .badge.hyp { color: #d97706; border-color: #d97706; border-style: dashed; }
  .claim-pos { margin: 8px 0; padding: 6px 10px; background: #fffbeb; border-left: 3px solid #d97706; border-radius: 4px; }
  .claim-pos p { margin: 4px 0; font-size: 12px; }
</style>
</head>
<body>
<header>
  <h1>Springorum stamboom</h1>
  <span id="meta-summary"></span>
  <span class="ctl">Focus: <b id="focus-name"></b></span>
  <span class="ctl">Voorouders
    <button data-step="up" data-d="-1">−</button>
    <input id="depth-up" type="number" min="0" max="10" value="3">
    <button data-step="up" data-d="1">+</button>
  </span>
  <span class="ctl">Afstammelingen
    <button data-step="down" data-d="-1">−</button>
    <input id="depth-down" type="number" min="0" max="10" value="2">
    <button data-step="down" data-d="1">+</button>
  </span>
  <span class="ctl">
    <button id="zoom-out" title="Uitzoomen">−</button>
    <button id="zoom-in" title="Inzoomen">+</button>
    <button id="zoom-fit" title="Alles passend">⊡</button>
  </span>
</header>
<main>
  <div id="canvas-container">
    <svg id="tree-svg" xmlns="http://www.w3.org/2000/svg">
      <g id="viewport"></g>
    </svg>
    <div id="legend"></div>
  </div>
  <aside id="sidebar"></aside>
</main>
<script>
const DATA = __DATA_JSON__;

// ===== Constantes & statusstijlen =====
const CARD_W = 200, CARD_H = 64, H_GAP = 48, COUPLE_GAP = 24, V_GAP = 132, MARGIN_X = 70, MARGIN_TOP = 80;
const PARTNER_LANE_DY = 10; // verticale afstand tussen opeenvolgende partner-banen in de kaartband
const COMB_BUS_DY = 14;     // verticale afstand tussen kinderbalken van opeenvolgende huwelijken
const ANCHOR_ID = DATA.persons["reinhard_springorum_1593"] ? "reinhard_springorum_1593" : Object.keys(DATA.persons)[0];

const STATUS_META = {
  proven_primary: { label: "Primair bewezen",  w: 2,   c: "#16a34a", dash: "" },
  secondary_only: { label: "Secundair",         w: 2,   c: "#2563eb", dash: "" },
  unverified:     { label: "Onbewezen / GEDCOM", w: 1,  c: "#475569", dash: "" },
  legacy_import:  { label: "Legacy-import",     w: 1,   c: "#475569", dash: "" },
  hypothesis:     { label: "Hypothese",         w: 1,   c: "#64748b", dash: "5 4" },
  conflict:       { label: "Conflict",          w: 1.5, c: "#dc2626", dash: "5 4" },
  neutral:        { label: "",                  w: 1.5, c: "#94a3b8", dash: "" },
};
function statusStyle(s) { return STATUS_META[s] || STATUS_META.unverified; }

const state = {
  focusId: ANCHOR_ID,
  depthUp: 3,
  depthDown: 2,
  selectedId: null,
  selectedClaim: null,
  transform: { x: 40, y: 30, k: 1 },
  justDragged: false,
};

// ===== Lookups uit DATA =====
const parentLinks = {};  // kind -> [{pid, role, status}]
const childrenLinks = {}; // ouder -> [{pid, status}]
const spouseLinks = {};  // pid -> [{pid, status}] (per paar samengevoegd)
const edgeById = {};
Object.keys(DATA.persons).forEach(pid => { parentLinks[pid] = []; childrenLinks[pid] = []; spouseLinks[pid] = []; });

DATA.edges.forEach(e => { edgeById[e.id] = e; });
Object.values(DATA.persons).forEach(p => {
  (p.parents || []).forEach(par => {
    if (par.person_id && DATA.persons[par.person_id]) {
      parentLinks[p.id].push({ pid: par.person_id, role: par.role || "parent", status: par.status || "unverified" });
    }
  });
});
DATA.edges.forEach(e => {
  if (e.edge_type === "parent_child" && DATA.persons[e.source] && DATA.persons[e.target]) {
    if (!childrenLinks[e.source].some(c => c.pid === e.target)) {
      childrenLinks[e.source].push({ pid: e.target, status: e.status });
    }
  } else if (e.edge_type === "spouse" && DATA.persons[e.source] && DATA.persons[e.target]) {
    [ [e.source, e.target], [e.target, e.source] ].forEach(([a, b]) => {
      const ex = spouseLinks[a].find(s => s.pid === b);
      if (ex) {
        // sterkste status wint (conflict > proven > secondary > hypothesis > unverified)
        const rank = { conflict: 4, proven_primary: 3, secondary_only: 2, hypothesis: 1, unverified: 0, legacy_import: 0 };
        if ((rank[e.status] || 0) > (rank[ex.status] || 0)) ex.status = e.status;
      } else {
        spouseLinks[a].push({ pid: b, status: e.status || "unverified" });
      }
    });
  }
});

function comparePersonsChrono(a, b) {
  const ka = (a && a.birth_sort_key) || [2, "9999-99-99", a ? a.id : ""];
  const kb = (b && b.birth_sort_key) || [2, "9999-99-99", b ? b.id : ""];
  if (ka[0] !== kb[0]) return ka[0] - kb[0];
  if (ka[1] !== kb[1]) return ka[1].localeCompare(kb[1]);
  return ka[2].localeCompare(kb[2]);
}
const chronoIds = ids => ids.map(id => DATA.persons[id]).filter(Boolean).sort(comparePersonsChrono).map(p => p.id);

function weakestStatus(statuses) {
  const rank = { proven_primary: 0, secondary_only: 1, unverified: 2, legacy_import: 2, hypothesis: 3, conflict: 4 };
  if (!statuses.length) return "unverified";
  let worst = "proven_primary", wr = -1;
  statuses.forEach(s => { const r = rank[s] !== undefined ? rank[s] : 2; if (r > wr) { wr = r; worst = s; } });
  return worst;
}
// Sterkste status wint — zelfde ranking als de spouse-merge hierboven
// (conflict > proven_primary > secondary_only > unverified/legacy > hypothesis).
// Wordt gebruikt voor GEDEELDE lijnstukken (stam/balk): als er minstens één
// kind met primair bewijs aan hangt, is het gemeenschappelijke stuk groen.
function strongestStatus(statuses) {
  const rank = { conflict: 4, proven_primary: 3, secondary_only: 2, unverified: 1, legacy_import: 1, hypothesis: 0 };
  if (!statuses.length) return "neutral";
  let best = "hypothesis", br = -1;
  statuses.forEach(s => { const r = rank[s] !== undefined ? rank[s] : 1; if (r > br) { br = r; best = s; } });
  return best;
}

// ===== Kaartdatum: alleen jaartallen =====
function yearOfEvent(eid) {
  if (!eid || !DATA.events[eid]) return null;
  const m = /(\d{4})/.exec(String((DATA.events[eid].date || {}).value || ""));
  return m ? m[1] : null;
}
function circaOfEvent(eid) {
  return Boolean(eid && DATA.events[eid] && (DATA.events[eid].date || {}).precision === "circa");
}
function cardDates(p) {
  let start = null, startCa = false;
  const b = p.vital_events.birth || p.vital_events.baptism;
  if (b) { start = yearOfEvent(b); startCa = circaOfEvent(b); }
  if (!start && p.show_estimated_birth && p.estimated_birth) { start = String(p.estimated_birth.midpoint); startCa = true; }
  let end = null, endCa = false;
  const d = p.vital_events.death || p.vital_events.burial;
  if (d) { end = yearOfEvent(d); endCa = circaOfEvent(d); }
  return { start, startCa, end, endCa };
}

// ===== Rij-labels =====
const UP_NAMES = { 1: "Ouders", 2: "Grootouders", 3: "Overgrootouders", 4: "Betovergrootouders", 5: "Achterovergrootouders" };
const DOWN_NAMES = { 1: "Kinderen", 2: "Kleinkinderen", 3: "Achterkleinkinderen", 4: "Achterachterkleinkinderen" };
function rowLabel(r) {
  if (r === 0) return "Focus";
  if (r < 0) return UP_NAMES[-r] || `Generatie ${r}`;
  return DOWN_NAMES[r] || `Generatie +${r}`;
}
// Rij 0 = focus; negatieve rijen (voorouders) erboven, positieve (afstammelingen) eronder.
// layoutOff is een globale layout-verschuiving (ankerpunt), NIET de pan/zoom-transform:
// zo blijft een kaart op exact dezelfde canvas-positie staan bij klik/selectie.
// De Y-offset wordt in rowY() meegenomen; de X-offset als post-pass onderin computeTree().
let layoutOff = { x: 0, y: 0 };
function rowY(r) { return MARGIN_TOP + (state.depthUp + r) * V_GAP + layoutOff.y; }

// ===== Layout: focusboom =====
function computeTree() {
  const focus = state.focusId;
  const nodes = new Map(); // pid -> {x, y, row, cx, cy}
  const links = [];        // {kind, ...} met person-id's; coordinaten bij render
  const setNode = (pid, x, row) => {
    const y = rowY(row);
    nodes.set(pid, { pid, x, y, row, cx: x + CARD_W / 2, cy: y + CARD_H / 2 });
  };
  // headOfMap: van elk koppel-blok is de head de geplaatste persoon zelf; partners
  // wijzen naar hun head. blockOf: afstammelingen van één huwelijk delen één
  // block-id (nodig voor de collision-sweep: een hele kam schuift als geheel mee)
  const headOfMap = {};
  const blockOf = {};

  // --- Middenrij: (half)broers/zussen + focus + partner(s) ---
  const pars = (parentLinks[focus] || []).filter(p => DATA.persons[p.pid]);
  const parentIds = new Set(pars.map(p => p.pid));
  const sibSet = new Set();
  parentIds.forEach(pid => (childrenLinks[pid] || []).forEach(c => sibSet.add(c.pid)));
  sibSet.delete(focus);
  const siblings = chronoIds([...sibSet]);
  // Partners in deklarierte huwelijksvolgorde (YAML-volgorde van spouses),
  // aangevuld met eventuele extra partner-links uit edges.
  const pSpouses = (DATA.persons[focus].spouses || []).map(s => s.person_id).filter(id => DATA.persons[id]);
  const pSet = new Set(pSpouses);
  (spouseLinks[focus] || []).forEach(s => { if (DATA.persons[s.pid] && !pSet.has(s.pid)) { pSpouses.push(s.pid); pSet.add(s.pid); } });
  const partners = pSpouses;
  // Binnen het echtpaarcluster staan mannen vóór vrouwen. De onderlinge
  // volgorde binnen elk geslacht blijft gelijk aan de YAML-/huwelijksvolgorde.
  // Bij onbekend geslacht of slechts één geslacht blijft alles ongemoeid.
  const couple = [focus, ...partners];
  const coupleSexes = couple.map(pid => DATA.persons[pid].sex);
  const orderedCouple = coupleSexes.every(sex => sex === "male" || sex === "female")
    ? couple
        .map((pid, index) => ({ pid, index, sex: DATA.persons[pid].sex }))
        .sort((a, b) => (a.sex === b.sex ? a.index - b.index : a.sex === "male" ? -1 : 1))
        .map(entry => entry.pid)
    : couple;
  // Het hele echtpaar-cluster (focus + partners, in de gebruikelijke
  // man-vóór-vrouw-volgorde) staat op de chronologische plek van de focus tussen
  // de (half)broers/zussen — anders "springt" de focus bij elke klik naar het
  // einde van de rij.
  const coupleSet = new Set([focus, ...partners]);
  // Broers/zussen krijgen óók altijd hun partner(s) naast zich op de focusrij
  // (zelfde man-vóór-vrouw-volgorde als bij de focus). Een partner die al in
  // het focus-cluster zit of zelf een getoonde broer/zus is, wordt niet dubbel
  // geplaatst.
  const siblingPartners = {}; // sib -> [partnerIds]
  const siblingGroups = {};     // sib -> [sib, ...partners] in man-vóór-vrouw volgorde
  const usedAsPartner = new Set(coupleSet);
  siblings.forEach(sib => {
    const sp = [];
    (DATA.persons[sib].spouses || []).forEach(s => {
      if (DATA.persons[s.person_id] && !usedAsPartner.has(s.person_id) && !sibSet.has(s.person_id)) { sp.push(s.person_id); usedAsPartner.add(s.person_id); }
    });
    (spouseLinks[sib] || []).forEach(s => {
      if (DATA.persons[s.pid] && !usedAsPartner.has(s.pid) && !sibSet.has(s.pid) && !sp.includes(s.pid)) { sp.push(s.pid); usedAsPartner.add(s.pid); }
    });
    const grp = [sib, ...sp];
    const sexes = grp.map(pid => DATA.persons[pid].sex);
    const ord = sexes.every(s => s === "male" || s === "female")
      ? grp.map((pid, i) => ({ pid, i, sex: DATA.persons[pid].sex }))
          .sort((a, b) => (a.sex === b.sex ? a.i - b.i : a.sex === "male" ? -1 : 1))
          .map(e => e.pid)
      : grp;
    siblingGroups[sib] = ord;
    siblingPartners[sib] = ord.filter(p => p !== sib); // de broer/zus zelf niet als "partner"
  });
  // Middenrij als groepen: het focus-cluster en per broer/zus een eigen
  // koppelgroep, op de chronologische plek van de persoon tussen de anderen.
  const middleGroups = [];
  chronoIds([...sibSet, focus]).forEach(pid => {
    if (pid === focus) middleGroups.push(orderedCouple);
    else middleGroups.push(siblingGroups[pid]);
  });
  const middle = [];
  const groupOf = new Map();
  middleGroups.forEach((g, gi) => g.forEach(pid => { middle.push(pid); groupOf.set(pid, gi); }));
  let mx = MARGIN_X;
  // Binnen een koppelgroep compact (COUPLE_GAP); tussen groepen losser (H_GAP).
  middle.forEach((pid, i) => {
    setNode(pid, mx, 0);
    const sameGroup = i + 1 < middle.length && groupOf.get(middle[i + 1]) === groupOf.get(pid);
    mx += CARD_W + (sameGroup ? COUPLE_GAP : H_GAP);
  });
  partners.forEach(p => { headOfMap[p] = focus; });
  Object.keys(siblingPartners).forEach(sib => siblingPartners[sib].forEach(p => { headOfMap[p] = sib; }));
  const midKids = [...siblings, focus]; // kaarten die aan de ouderbalk hangen
  const focusCx = nodes.get(focus).cx;
  // Banen worden bepaald door de visuele afstand tot de focus, niet door de
  // positie in de YAML-lijst: partners kunnen nu ook links van de focus staan.
  const partnerIndex = new Map(partners.map((pid, index) => [pid, index]));
  const partnerLaneRank = new Map(
    [...partners]
      .sort((a, b) => {
        const distanceA = Math.abs(nodes.get(a).cx - focusCx);
        const distanceB = Math.abs(nodes.get(b).cx - focusCx);
        return distanceA - distanceB || partnerIndex.get(a) - partnerIndex.get(b);
      })
      .map((pid, index) => [pid, index])
  );

  // --- Voorouders (boven) ---
  // Breedte van het voorouderblok boven een persoon (inclusief eigen kaart).
  function ancWidth(pid, depth) {
    if (depth <= 1 || !DATA.persons[pid]) return CARD_W;
    const ps = (parentLinks[pid] || []).filter(p => DATA.persons[p.pid]);
    if (!ps.length) return CARD_W;
    const w = ps.map(p => ancWidth(p.pid, depth - 1)).reduce((a, b) => a + b, 0) + (ps.length - 1) * COUPLE_GAP;
    return Math.max(CARD_W, w);
  }
  // Per-rij register van geplaatste voorouderblokken, voor de collision-check:
  // tussen twee verschillende blokken op dezelfde rij altijd minimaal H_GAP.
  const rowUnits = {}; // row -> [{minX, maxX}]
  function unitWidth(ps, depth) {
    const coupleW = ps.length === 2 ? 2 * CARD_W + COUPLE_GAP : CARD_W;
    if (depth <= 1) return coupleW;
    const parts = ps.map(p => Math.max(ancWidth(p.pid, depth - 1), CARD_W));
    const w = parts.reduce((a, b) => a + b, 0) + (ps.length - 1) * COUPLE_GAP;
    return Math.max(coupleW, w);
  }
  function layoutParents(ps, depth, anchorCx, row, childIds, dir = 1) {
    if (!ps.length || depth < 1) return;
    const W = unitWidth(ps, depth);
    // collision-check: schuif het blok van de al geplaatste blokken op deze rij
    // weg (standaard naar rechts; dir=-1 schuift naar links) als het binnen
    // H_GAP zou komen. De subboom erboven schuift mee, omdat die op dit blok
    // gecentreerd wordt.
    let cx = anchorCx;
    (rowUnits[row] || []).forEach(u => {
      if (dir >= 0) {
        if (cx - W / 2 < u.maxX + H_GAP) cx = u.maxX + H_GAP + W / 2;
      } else {
        if (cx + W / 2 > u.minX - H_GAP) cx = u.minX - H_GAP - W / 2;
      }
    });
    (rowUnits[row] = rowUnits[row] || []).push({ minX: cx - W / 2, maxX: cx + W / 2 });
    const placed = [];
    if (ps.length === 2) {
      // Een ouderpaar is één onsplitsbaar blok: exact COUPLE_GAP tussen de
      // kaarten, ongeacht hoe breed de eigen voorouderblokken zijn.
      const pcx0 = cx - (CARD_W + COUPLE_GAP) / 2;
      const pcx1 = cx + (CARD_W + COUPLE_GAP) / 2;
      setNode(ps[0].pid, pcx0 - CARD_W / 2, row);
      setNode(ps[1].pid, pcx1 - CARD_W / 2, row);
      placed.push({ link: ps[0], pcx: pcx0 }, { link: ps[1], pcx: pcx1 });
      if (depth > 1) {
        const gps0 = (parentLinks[ps[0].pid] || []).filter(q => DATA.persons[q.pid]);
        const gps1 = (parentLinks[ps[1].pid] || []).filter(q => DATA.persons[q.pid]);
        if (gps0.length) layoutParents(gps0, depth - 1, pcx0, row - 1, [ps[0].pid], dir);
        if (gps1.length) layoutParents(gps1, depth - 1, pcx1, row - 1, [ps[1].pid], dir);
      }
    } else {
      const pcx = cx;
      setNode(ps[0].pid, pcx - CARD_W / 2, row);
      placed.push({ link: ps[0], pcx });
      if (depth > 1) {
        const gps = (parentLinks[ps[0].pid] || []).filter(q => DATA.persons[q.pid]);
        if (gps.length) layoutParents(gps, depth - 1, pcx, row - 1, [ps[0].pid], dir);
      }
    }
    const childRow = row + 1;
    const busY = (rowY(row) + CARD_H + rowY(childRow)) / 2;
    const coupleX = placed.length === 2 ? (placed[0].pcx + placed[1].pcx) / 2 : placed[0].pcx;
    links.push({ kind: "ancBus", parents: placed.map(o => o.link), coupleX, busY, childIds, childRow });
  }
  if (state.depthUp >= 1 && pars.length) {
    const spanL = nodes.get(midKids[0]).cx;
    const spanR = nodes.get(midKids[midKids.length - 1]).cx;
    layoutParents(pars, state.depthUp, (spanL + spanR) / 2, -1, midKids);
  }
  // Voorouders van de partner(s): elke partner krijgt een eigen voorouderblok
  // boven zijn kaart, op dezelfde rijen als de eigen voorouders. Bij collision
  // schuift het blok van de focus weg: een partner links van de focus schuift
  // naar links (dir=-1), rechts van de focus naar rechts.
  if (state.depthUp >= 1) {
    partners
      .slice()
      .sort((a, b) => nodes.get(a).cx - nodes.get(b).cx)
      .forEach(pid => {
        const pPars = (parentLinks[pid] || []).filter(p => DATA.persons[p.pid]);
        if (!pPars.length) return;
        layoutParents(pPars, state.depthUp, nodes.get(pid).cx, -1, [pid], nodes.get(pid).cx < focusCx ? -1 : 1);
      });
  }

  // --- Afstammelingen (onder): per huwelijk een kam onder het huwelijkspunt ---
  // Partners van een persoon die in data zitten (de focus zelf uitgezonderd).
  function partnersOf(pid) {
    return (DATA.persons[pid].spouses || []).map(s => s.person_id)
      .filter(id => DATA.persons[id] && id !== state.focusId);
  }
  // Breedte van het blok van een persoon: eigen kaart + partnerkaart(en) + subboom.
  function descWidth(pid, depth) {
    if (!DATA.persons[pid]) return CARD_W;
    const ownW = CARD_W + partnersOf(pid).length * (CARD_W + COUPLE_GAP);
    if (depth <= 0) return ownW;
    const kids = chronoIds((childrenLinks[pid] || []).map(c => c.pid)).filter(k => DATA.persons[k]);
    if (!kids.length) return ownW;
    const w = kids.map(k => descWidth(k, depth - 1)).reduce((a, b) => a + b, 0) + (kids.length - 1) * H_GAP;
    return Math.max(ownW, w);
  }
  // Plaatst een persoon + eventuele partner(s) als één blok gecentreerd op cx
  // (COUPLE_GAP binnen het blok), en recursief de kinderen eronder — elk kind
  // dus mét eigen partner(s) zichtbaar.
  function placeDescUnit(pid, cx, row, depth, block) {
    const partners = partnersOf(pid).filter(id => !nodes.has(id));
    const w = CARD_W + partners.length * (CARD_W + COUPLE_GAP);
    let px = cx - w / 2;
    setNode(pid, px, row);
    px += CARD_W + COUPLE_GAP;
    partners.forEach(sp => { setNode(sp, px, row); px += CARD_W + COUPLE_GAP; });
    partners.forEach(sp => { headOfMap[sp] = pid; });
    if (block !== undefined) { blockOf[pid] = block; partners.forEach(sp => { blockOf[sp] = block; }); }
    if (depth <= 0) return partners;
    const kids = chronoIds((childrenLinks[pid] || []).map(c => c.pid)).filter(k => DATA.persons[k]);
    if (!kids.length) return partners;
    const widths = kids.map(k => descWidth(k, depth - 1));
    const total = widths.reduce((a, b) => a + b, 0) + (kids.length - 1) * H_GAP;
    const busY = (rowY(row) + CARD_H + rowY(row + 1)) / 2;
    const childPartners = {};
    let kx = cx - total / 2;
    kids.forEach((k, i) => {
      childPartners[k] = placeDescUnit(k, kx + widths[i] / 2, row + 1, depth - 1, block);
      kx += widths[i] + H_GAP;
    });
    links.push({ kind: "descBus", parent: pid, partners, children: kids, childPartners, busY, childRow: row + 1 });
    return partners;
  }
  if (state.depthDown >= 1) {
    // groepeer kinderen van focus per partner
    const groups = partners.map(pid => ({ partner: pid, children: [] }));
    groups.push({ partner: null, children: [] });
    (childrenLinks[focus] || []).forEach(c => {
      const others = (parentLinks[c.pid] || []).map(p => p.pid).filter(id => id !== focus);
      const g = groups.find(gr => gr.partner && others.includes(gr.partner)) || groups[groups.length - 1];
      g.children.push(c.pid);
    });
    const active = groups.filter(g => g.children.length).map(g => ({ ...g, children: chronoIds(g.children) }));
    const rowBottom = rowY(0) + CARD_H;
    const rowCy = rowY(0) + CARD_H / 2;
    const nPartners = partners.length;
    const focusIdx = middle.indexOf(focus);
    // De kam-stam vertrekt uit de ZICHTBARE gap direct naast de partnerkaart
    // (aan de focus-zijde) — nooit vanachter een tussenliggende kaart. Bij een
    // partner zonder partnerkaart (null-groep) vanaf het midden van de focus.
    const stemXOf = g => {
      if (!g.partner) return focusCx;
      const pi = middle.indexOf(g.partner);
      if (pi < focusIdx) {
        const l = nodes.get(middle[pi]);
        const r = nodes.get(middle[pi + 1]);
        return (l.x + CARD_W + r.x) / 2;
      }
      const l = nodes.get(middle[pi - 1]);
      const r = nodes.get(middle[pi]);
      return (l.x + CARD_W + r.x) / 2;
    };
    // Elke kam hangt direct aan zijn stam (de zichtbare gap naast de
    // partnerkaart, aan de focus-zijde) en groeit vandaar VAN DE FOCUS WEG:
    // een blok links van de focus loopt naar links (rechterkind pal onder de
    // stam), een blok rechts van de focus naar rechts (linkerkind pal onder de
    // stam). Een enkel kind staat pal onder de stam; een groep zonder
    // partnerkaart centreert onder de focus. Elke groep krijgt een eigen lane
    // onder de kaarten én een eigen balk-baan (busY), zodat lijnen van
    // verschillende huwelijken elkaar nooit kruisen of in elkaar overvloeien.
    active.sort((a, b) => stemXOf(a) - stemXOf(b));
    active.forEach((g, gi) => {
      const widths = g.children.map(k => descWidth(k, state.depthDown - 1));
      const kidsW = widths.reduce((a, b) => a + b, 0) + (g.children.length - 1) * H_GAP;
      const stemX = stemXOf(g);
      const n = g.children.length;
      let kx;
      if (!g.partner) kx = focusCx - kidsW / 2; // geen partnerkaart: centreer onder de focus
      else if (n === 1) kx = stemX - widths[0] / 2; // enkel kind: pal onder de stam
      else if (active.length === 1) kx = stemX - kidsW / 2; // enig blok: gecentreerd onder de stam
      else kx = stemX - kidsW + widths[n - 1] / 2; // meerdere blokken: rechterkant op de stam, naar links (kruisingsvrij t.o.v. latere stammen)
      const laneY = rowBottom + 6 + gi * 10; // per-groep lane onder de kaarten
      const busY = (rowBottom + rowY(1)) / 2 + gi * COMB_BUS_DY; // per-groep balk-baan
      // Partnerlijn per partner op een eigen baan in de kaartband: de verste
      // partner op kaartniveau (cy), elke dichtere partner een baan steeds net
      // lager. Bij één partner gewoon op cy.
      let lineY;
      if (g.partner) {
        const laneRank = partnerLaneRank.get(g.partner) || 0;
        lineY = nPartners > 1 ? rowCy + (nPartners - 1 - laneRank) * PARTNER_LANE_DY : rowCy;
      } else {
        lineY = rowBottom; // kam zonder partnerkaart: vanaf de onderkant van de focus
      }
      const childPartners = {};
      const blockId = "g" + gi;
      g.children.forEach((k, i) => {
        childPartners[k] = placeDescUnit(k, kx + widths[i] / 2, 1, state.depthDown - 1, blockId);
        kx += widths[i] + H_GAP;
      });
      links.push({ kind: "marriage", a: focus, b: g.partner, lineY, stemX, laneY, combCX: stemX, busY, children: g.children, childPartners, childRow: 1 });
    });
    // Collision-sweep over de afstammeling-rijen, per KAM-BLOK (één huwelijk incl.
    // partners en subboom): blokken mogen niet over elkaar heen vallen. Bij overlap
    // schuift het hele blok minimaal naar rechts.
    const blockMembers = {}; // block-id -> [node, ...] (alle rijen)
    nodes.forEach((n, pid) => {
      const b = blockOf[pid] !== undefined ? blockOf[pid] : (headOfMap[pid] || pid);
      (blockMembers[b] = blockMembers[b] || []).push(n);
    });
    const shiftBlock = (b, dx) => (blockMembers[b] || []).forEach(n => { n.x += dx; n.cx += dx; });
    for (let r = 1; r <= state.depthDown; r++) {
      const byBlock = {};
      [...nodes.values()].filter(n => n.row === r).forEach(n => {
        const b = blockOf[n.pid] !== undefined ? blockOf[n.pid] : (headOfMap[n.pid] || n.pid);
        (byBlock[b] = byBlock[b] || []).push(n);
      });
      const blocks = Object.keys(byBlock)
        .map(b => ({ b, minX: Math.min(...byBlock[b].map(m => m.x)), maxX: Math.max(...byBlock[b].map(m => m.x + CARD_W)) }))
        .sort((a, b2) => a.minX - b2.minX);
      let prevMax = null;
      blocks.forEach(u => {
        if (prevMax !== null && u.minX < prevMax + COUPLE_GAP) {
          shiftBlock(u.b, prevMax + COUPLE_GAP - u.minX);
          u.minX = prevMax + COUPLE_GAP;
          u.maxX = Math.max(...blockMembers[u.b].map(m => m.x + CARD_W));
        }
        prevMax = Math.max(prevMax === null ? -Infinity : prevMax, u.maxX);
      });
    }
  }

  // Partnerlijn op de focusrij ook zonder (zichtbare) kinderen — anders ontbreekt
  // het verbindingsstreepje tussen focus en partner als er geen kam aan hangt
  // (marriage-links worden anders alleen voor groepen mét kinderen aangemaakt).
  partners.forEach(pid => {
    if (links.some(L => L.kind === "marriage" && L.b === pid)) return;
    const rowCy0 = rowY(0) + CARD_H / 2;
    const laneRank = partnerLaneRank.get(pid) || 0;
    const lineY = partners.length > 1 ? rowCy0 + (partners.length - 1 - laneRank) * PARTNER_LANE_DY : rowCy0;
    links.push({ kind: "marriage", a: focus, b: pid, lineY, stemX: focusCx, laneY: rowY(0) + CARD_H + 6, combCX: focusCx, busY: (rowY(0) + CARD_H + rowY(1)) / 2, children: [], childPartners: {}, childRow: 1 });
  });

  // Partnerlijn op de focusrij voor élke broer/zus met partner (altijd tonen).
  // Bij meerdere partners: verste partner op kaartniveau (cy), elke dichtere
  // partner een baan steeds net lager — zelfde regel als bij de focus.
  Object.keys(siblingPartners).forEach(sib => {
    const ps = siblingPartners[sib];
    if (!ps.length || !nodes.has(sib)) return;
    const rowCy0 = rowY(0) + CARD_H / 2;
    const sibCx = nodes.get(sib).cx;
    const rankOf = new Map([...ps]
      .sort((a, b) => Math.abs(nodes.get(a).cx - sibCx) - Math.abs(nodes.get(b).cx - sibCx))
      .map((p, i) => [p, i]));
    ps.forEach(p => {
      if (links.some(L => L.kind === "marriage" && L.b === p)) return;
      const lineY = ps.length > 1 ? rowCy0 + (ps.length - 1 - (rankOf.get(p) || 0)) * PARTNER_LANE_DY : rowCy0;
      links.push({ kind: "marriage", a: sib, b: p, lineY, stemX: sibCx, laneY: rowY(0) + CARD_H + 6, combCX: sibCx, busY: (rowY(0) + CARD_H + rowY(1)) / 2, children: [], childPartners: {}, childRow: 1 });
    });
  });

  // Hypothese-claim-edges (edge_clm_*): beide gerelateerden zichtbaar houden, ook
  // cross-island — de partner die niet in de focusboom zit, komt als losse kaart
  // op dezelfde rij, rechts van de rechtse kaart van die rij.
  DATA.edges.forEach(e => {
    if (!(e.id || "").startsWith("edge_clm_") || e.status !== "hypothesis") return;
    if (!DATA.persons[e.source] || !DATA.persons[e.target]) return;
    const hasA = nodes.has(e.source), hasB = nodes.has(e.target);
    if (hasA === hasB) return; // beide zichtbaar, of geen van beide in beeld
    const vis = hasA ? e.source : e.target;
    const miss = hasA ? e.target : e.source;
    const vn = nodes.get(vis);
    const rowMax = Math.max(...[...nodes.values()].filter(n => n.row === vn.row).map(n => n.x + CARD_W));
    setNode(miss, rowMax + H_GAP, vn.row);
    // Partner(s) van de bijgezette kaart óók tonen op dezelfde rij
    // (COUPLE_GAP ernaast, eigen huwelijkslijn per partner).
    const mSp = [];
    (DATA.persons[miss].spouses || []).forEach(s => {
      if (DATA.persons[s.person_id] && !nodes.has(s.person_id) && s.person_id !== focus) mSp.push(s.person_id);
    });
    (spouseLinks[miss] || []).forEach(s => {
      if (DATA.persons[s.pid] && !nodes.has(s.pid) && s.pid !== focus && !mSp.includes(s.pid)) mSp.push(s.pid);
    });
    let px = rowMax + H_GAP + CARD_W + COUPLE_GAP;
    mSp.forEach(sp => { setNode(sp, px, vn.row); headOfMap[sp] = miss; px += CARD_W + COUPLE_GAP; });
    const mCx = nodes.get(miss).cx;
    const mRank = new Map([...mSp].sort((a, b) => Math.abs(nodes.get(a).cx - mCx) - Math.abs(nodes.get(b).cx - mCx)).map((p, i) => [p, i]));
    mSp.forEach(sp => {
      const rowCy = rowY(vn.row) + CARD_H / 2;
      const lineY = mSp.length > 1 ? rowCy + (mSp.length - 1 - (mRank.get(sp) || 0)) * PARTNER_LANE_DY : rowCy;
      links.push({ kind: "marriage", a: miss, b: sp, lineY, stemX: mCx, laneY: rowY(vn.row) + CARD_H + 6, combCX: mCx, busY: (rowY(vn.row) + CARD_H + rowY(vn.row + 1)) / 2, children: [], childPartners: {}, childRow: vn.row + 1 });
    });
  });

  // Anker-offset (klik/selectie) als globale X-verschuiving toepassen over alle
  // nodes en link-coördinaten; de Y-offset zit al in rowY() verwerkt.
  nodes.forEach(n => { n.x += layoutOff.x; n.cx += layoutOff.x; });
  links.forEach(L => {
    if (typeof L.coupleX === "number") L.coupleX += layoutOff.x;
    if (typeof L.stemX === "number") L.stemX += layoutOff.x;
    if (typeof L.combCX === "number") L.combCX += layoutOff.x;
  });

  return { nodes, links };
}

// ===== SVG helpers =====
function svgEl(tag, attrs = {}, text = null) {
  const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, String(v));
  if (text !== null) el.textContent = text;
  return el;
}
function elbow(points, r = 6) {
  // orthogonaal pad met kleine afgeronde hoekjes
  if (points.length < 2) return "";
  const p = points;
  let d = `M ${p[0][0]} ${p[0][1]}`;
  for (let i = 1; i < p.length; i++) {
    const [x, y] = p[i];
    if (i < p.length - 1) {
      const [px, py] = p[i - 1];
      const [nx, ny] = p[i + 1];
      const din = Math.max(Math.abs(x - px), Math.abs(y - py));
      const dout = Math.max(Math.abs(nx - x), Math.abs(ny - y));
      const rr = Math.min(r, din / 2, dout / 2);
      const sx = px === x ? 0 : Math.sign(x - px);
      const sy = py === y ? 0 : Math.sign(y - py);
      const ex = nx === x ? 0 : Math.sign(nx - x);
      const ey = ny === y ? 0 : Math.sign(ny - y);
      d += ` L ${x - sx * rr} ${y - sy * rr}`;
      d += ` Q ${x} ${y} ${x + ex * rr} ${y + ey * rr}`;
    } else {
      d += ` L ${x} ${y}`;
    }
  }
  return d;
}

// ===== Render =====
let bounds = { minX: 0, minY: 0, maxX: 1000, maxY: 1000 };

function render() {
  const vp = document.getElementById("viewport");
  vp.innerHTML = "";
  bounds = { minX: Infinity, minY: Infinity, maxX: -Infinity, maxY: -Infinity };
  const track = (x, y) => {
    bounds.minX = Math.min(bounds.minX, x); bounds.maxX = Math.max(bounds.maxX, x);
    bounds.minY = Math.min(bounds.minY, y); bounds.maxY = Math.max(bounds.maxY, y);
  };

  const tree = computeTree();
  // midden (X) van een koppel-blok: persoon + partner(s), uit de live node-posities
  // (na eventuele collision-sweep), zodat balk/drops altijd op het koppel aansluiten
  const coupleCXOf = (pid, partners) => {
    const ns = [pid, ...(partners || [])].map(m => tree.nodes.get(m)).filter(Boolean);
    if (!ns.length) return 0;
    return (Math.min(...ns.map(n => n.x)) + Math.max(...ns.map(n => n.x + CARD_W))) / 2;
  };
  // korte huwelijkslijn(en) tussen opeenvolgende kaarten van een koppel, op halve kaart hoogte
  const drawCoupleLines = mates => {
    for (let i = 0; i + 1 < mates.length; i++) {
      const A = tree.nodes.get(mates[i]), B = tree.nodes.get(mates[i + 1]);
      if (!A || !B) continue;
      const sp = (spouseLinks[mates[i]] || []).find(s => s.pid === mates[i + 1]);
      drawRel(`M ${A.x + CARD_W} ${A.cy} L ${B.x} ${A.cy}`, sp ? sp.status : "neutral",
        linkTitle(mates[i], mates[i + 1], sp ? sp.status : "unverified", "huwelijk"));
      track(A.x + CARD_W, A.cy); track(B.x, A.cy);
    }
  };
  const edgeLayer = svgEl("g", { id: "layer-edges" });
  const nodeLayer = svgEl("g", { id: "layer-nodes" });
  const axisLayer = svgEl("g", { id: "layer-axis" });
  const hypLayer = svgEl("g", { id: "layer-hyp" }); // voorgrondlaag boven de kaarten

  // Alleen generatie-labels aan de zijkant; de achtergrond blijft schoon/effen
  // (geen horizontale/verticale gridlijnen over het canvas).
  for (let r = -state.depthUp; r <= state.depthDown; r++) {
    const y = rowY(r) + CARD_H / 2;
    axisLayer.appendChild(svgEl("text", { class: "gen-label", x: 10, y: y - CARD_H / 2 - 6 }, rowLabel(r)));
    track(8, y);
  }

  // --- verbindingslijnen ---
  function drawRel(d, status, title) {
    const st = statusStyle(status);
    const g = svgEl("g", { class: "rel-group" });
    if (title) g.appendChild(svgEl("title", {}, title));
    g.appendChild(svgEl("path", { class: "rel", d, "stroke-width": 8, stroke: "transparent", fill: "none" }));
    g.appendChild(svgEl("path", {
      class: "rel", d,
      stroke: st.c, "stroke-width": st.w,
      "stroke-dasharray": st.dash || "none",
    }));
    edgeLayer.appendChild(g);
  }
  const linkTitle = (a, b, status, role) =>
    `${DATA.persons[a].display_name} — ${DATA.persons[b].display_name}\n${role}: ${statusStyle(status).label}`;

  tree.links.forEach(L => {
    if (L.kind === "ancBus") {
      const childCxs = L.childIds.map(id => nodes_cx(tree, id));
      const busMin = Math.min(L.coupleX, ...childCxs);
      const busMax = Math.max(L.coupleX, ...childCxs);
      const parentRow = L.childRow - 1;
      const parentBottom = rowY(parentRow) + CARD_H;
      const parentCy = rowY(parentRow) + CARD_H / 2;
      const childTop = rowY(L.childRow);
      // Per-kind status van de verticale drop; de GEDEELDE stam/balk krijgt de
      // sterkste status onder alle kinderen aan deze balk (groen dominant, dan
      // blauw, dan grijs).
      const dropSt = {};
      L.childIds.forEach(cid => { dropSt[cid] = weakestStatus((parentLinks[cid] || []).map(p => p.status)); });
      const busSt = strongestStatus(L.childIds.map(cid => dropSt[cid]));
      const busTitle = `gedeelde ouderbalk: ${statusStyle(busSt).label}`;
      if (L.parents.length === 2) {
        // 1. één korte horizontale lijn tussen beide ouderkaartjes, op halve hoogte
        const pa = tree.nodes.get(L.parents[0].pid);
        const pb = tree.nodes.get(L.parents[1].pid);
        const left = pa.cx <= pb.cx ? pa : pb;
        const right = pa.cx <= pb.cx ? pb : pa;
        const sp = (spouseLinks[L.parents[0].pid] || []).find(s => s.pid === L.parents[1].pid);
        const spStatus = sp ? sp.status : "neutral";
        drawRel(`M ${left.x + CARD_W} ${parentCy} L ${right.x} ${parentCy}`, spStatus,
          linkTitle(L.parents[0].pid, L.parents[1].pid, sp ? sp.status : "unverified", "huwelijk"));
        // 2. de kinderlijn vertrekt exact in het midden van die horizontale ouderlijn
        drawRel(elbow([[L.coupleX, parentCy], [L.coupleX, L.busY], [busMax, L.busY]]), busSt, busTitle);
      } else {
        // losse ouder: recht vanaf het midden van de onderkant van die ene kaart
        const p0 = tree.nodes.get(L.parents[0].pid);
        drawRel(elbow([[p0.cx, parentBottom], [p0.cx, L.busY], [busMax, L.busY]]), busSt, busTitle);
      }
      drawRel(elbow([[L.coupleX, L.busY], [busMin, L.busY]]), busSt, busTitle);
      // drops naar elk kind, recht op het midden van de bovenkant van het kindkaartje
      L.childIds.forEach(cid => {
        const ccx = tree.nodes.get(cid).cx;
        drawRel(`M ${ccx} ${L.busY} L ${ccx} ${childTop}`, dropSt[cid], linkTitle(cid, L.parents[0].pid, dropSt[cid], "ouder → kind"));
        track(ccx, childTop);
      });
      track(L.coupleX, L.busY);
    } else if (L.kind === "descBus") {
      const coupleX = coupleCXOf(L.parent, L.partners); // midden van ouderpaar-blok
      drawCoupleLines([L.parent, ...(L.partners || [])]); // streepje tussen het ouderpaar
      // ALTIJD het midden van de kindkaart zelf — óók als het kind een partner
      // heeft (de drop loopt dan níét naar het verbindingsstreepje van kind+partner)
      const childCxs = L.children.map(cid => nodes_cx(tree, cid));
      const busMin = Math.min(coupleX, ...childCxs);
      const busMax = Math.max(coupleX, ...childCxs);
      const parentRow = L.childRow - 1;
      const parentBottom = rowY(parentRow) + CARD_H;
      const parentCy = rowY(parentRow) + CARD_H / 2;
      const childTop = rowY(L.childRow);
      // Gedeelde stam/balk: sterkste status onder alle kinderen aan deze balk.
      const dropSt = {};
      L.children.forEach(cid => { dropSt[cid] = weakestStatus((parentLinks[cid] || []).filter(p => p.pid === L.parent).map(p => p.status)); });
      const busSt = strongestStatus(L.children.map(cid => dropSt[cid]));
      const busTitle = `gedeelde ouderbalk: ${statusStyle(busSt).label}`;
      // stam vertrekt uit het verbindingsstreepje (midden koppel) als de ouder een
      // partnerkaart heeft, anders uit het midden van de onderkant van de kaart
      const hasMates = (L.partners || []).length > 0;
      const tx = hasMates ? coupleX : tree.nodes.get(L.parent).cx;
      const ty = hasMates ? parentCy : parentBottom;
      drawRel(elbow([[tx, ty], [tx, L.busY], [busMax, L.busY]]), busSt, busTitle);
      drawRel(elbow([[tx, L.busY], [busMin, L.busY]]), busSt, busTitle);
      L.children.forEach((cid, i) => {
        const ccx = childCxs[i];
        drawCoupleLines([cid, ...((L.childPartners || {})[cid] || [])]); // streepje binnen elk kind-koppel
        drawRel(`M ${ccx} ${L.busY} L ${ccx} ${childTop}`, dropSt[cid], linkTitle(L.parent, cid, dropSt[cid], "ouder → kind"));
        track(ccx, childTop);
      });
      track(coupleX, L.busY);
    } else if (L.kind === "marriage") {
      const a = tree.nodes.get(L.a), b = L.b ? tree.nodes.get(L.b) : null;
      const st = L.b ? weakestStatus((spouseLinks[L.a] || []).filter(s => s.pid === L.b).map(s => s.status)) : "unverified";
      if (b) {
        // Verbind de dichtstbijzijnde kaartkanten, ongeacht of de partner links
        // of rechts van de focus staat. Bij meerdere partners loopt elke lijn
        // op een eigen baan; de edge-laag ligt onder de node-laag, zodat
        // tussenliggende kaarten het achterliggende lijngedeelte afdekken.
        const focusIsLeft = a.cx <= b.cx;
        const startX = focusIsLeft ? a.x + CARD_W : a.x;
        const endX = focusIsLeft ? b.x : b.x + CARD_W;
        drawRel(`M ${startX} ${L.lineY} L ${endX} ${L.lineY}`, st, linkTitle(L.a, L.b, st, "huwelijk"));
        track(startX, L.lineY);
        track(endX, L.lineY);
      }
      // kam: stam uit de ZICHTBARE gap naast de partner (op de partnerlijn) naar
      // beneden, via de eigen lane onder de kaarten naar het kam-midden, dan
      // naar de eigen balk-baan; drops naar alléén de eigen kinderen.
      // ALTIJD het midden van de kindkaart zelf — óók als het kind een partner
      // heeft (de drop loopt dan níét naar het verbindingsstreepje van kind+partner)
      const childCxs = L.children.map(cid => nodes_cx(tree, cid));
      if (childCxs.length) {
        const busMin = Math.min(L.combCX, ...childCxs);
        const busMax = Math.max(L.combCX, ...childCxs);
        const childTop = rowY(L.childRow);
        // Gedeelde kam (stam + balk): sterkste status onder alle kinderen van
        // dit huwelijk; de drops houden hun eigen per-kind status.
        const dropSt = {};
        L.children.forEach(cid => { dropSt[cid] = weakestStatus((parentLinks[cid] || []).map(p => p.status)); });
        const busSt = strongestStatus(L.children.map(cid => dropSt[cid]));
        const busTitle = `gedeelde kinderbalk: ${statusStyle(busSt).label}`;
        drawRel(elbow([[L.stemX, L.lineY], [L.stemX, L.laneY], [L.combCX, L.laneY], [L.combCX, L.busY], [busMax, L.busY]]), busSt, busTitle);
        drawRel(elbow([[L.combCX, L.busY], [busMin, L.busY]]), busSt, busTitle);
        L.children.forEach((cid, i) => {
          const ccx = childCxs[i];
          drawCoupleLines([cid, ...((L.childPartners || {})[cid] || [])]); // streepje binnen elk kind-koppel
          drawRel(`M ${ccx} ${L.busY} L ${ccx} ${childTop}`, dropSt[cid], linkTitle(L.a, cid, dropSt[cid], "ouder → kind"));
          track(ccx, childTop);
        });
        track(L.stemX, L.laneY);
        track(L.combCX, L.busY);
      }
    }
  });

  // --- kaarten ---
  tree.nodes.forEach((box, pid) => {
    const p = DATA.persons[pid];
    const g = svgEl("g", {
      class: "node-group" + (p.sex === "male" ? " sex-male" : p.sex === "female" ? " sex-female" : "") +
        (pid === state.focusId ? " focus" : "") + (pid === state.selectedId ? " selected" : ""),
      transform: `translate(${box.x}, ${box.y})`,
    });
    const genTxt = p.generation !== null && p.generation !== undefined
      ? `Gen. ${p.generation}`
      : (p.estimated_generation ? `Gen. ~${p.estimated_generation.value} ±${p.estimated_generation.margin || 0} (schatting)` : "");
    g.appendChild(svgEl("title", {}, `${p.full_name || p.display_name}\n${p.date_summary}\n${genTxt}\nBewijs: ${statusStyle(p.evidence_status).label}`));
    // randkleur = bewijsstatus van de persoon (groen/blauw/grijs)
    const evClass = p.evidence_status === "proven_primary" ? "ev-proven_primary"
      : p.evidence_status === "secondary_only" ? "ev-secondary_only" : "ev-gray";
    g.appendChild(svgEl("rect", { class: "node-card " + evClass, width: CARD_W, height: CARD_H, rx: 6 }));
    const d = cardDates(p);
    const startTxt = d.start === null ? "?" : (d.startCa ? `ca ${d.start}` : d.start);
    const endTxt = d.end === null ? "?" : (d.endCa ? `ca ${d.end}` : d.end);
    // SVG-tekst breekt niet automatisch af: lange waarden afkappen met ellipsis
    // (volledige naam staat in de tooltip), zodat tekst nooit buiten de kaart loopt.
    const trunc = (s, n) => (s && s.length > n ? s.slice(0, n - 1) + "…" : (s || ""));
    // geslachtssymbool direct vóór de voornaam (♂ blauw, ♀ roze; onbekend = geen symbool)
    const sexSym = p.sex === "male" ? { ch: "♂", c: "#2563eb" } : p.sex === "female" ? { ch: "♀", c: "#ec4899" } : null;
    const nameEl = svgEl("text", { class: "node-name", x: 10, y: 22 }, "");
    if (sexSym) nameEl.appendChild(svgEl("tspan", { fill: sexSym.c }, sexSym.ch + " "));
    nameEl.appendChild(svgEl("tspan", {}, trunc(p.names.given || p.display_name, sexSym ? 23 : 26)));
    g.appendChild(nameEl);
    g.appendChild(svgEl("text", { class: "node-surname", x: 10, y: 38 }, trunc(p.names.surname || "", 28)));
    const dt = svgEl("text", { class: "node-dates", x: 10, y: 54 }, "");
    if (d.startCa && d.start !== null) {
      dt.appendChild(svgEl("tspan", { "font-style": "italic" }, `ca ${d.start}`));
    } else {
      dt.appendChild(svgEl("tspan", {}, startTxt));
    }
    dt.appendChild(svgEl("tspan", {}, " – "));
    if (d.endCa && d.end !== null) {
      dt.appendChild(svgEl("tspan", { "font-style": "italic" }, `ca ${d.end}`));
    } else {
      dt.appendChild(svgEl("tspan", {}, endTxt));
    }
    g.appendChild(dt);
    g.addEventListener("click", ev => {
      ev.stopPropagation();
      if (state.justDragged) { state.justDragged = false; return; } // dit was een pan, geen klik
      setFocus(pid);
    });
    nodeLayer.appendChild(g);
    track(box.x, box.y);
    track(box.x + CARD_W, box.y + CARD_H);
  });

  // --- hypothese-claim-splines (edge_clm_* met status hypothesis) ---
  // Kubische Bézier van kaartrand naar kaartrand in een aparte voorgrondlaag
  // BOVEN de kaarten. De boog ligt in de rij-/kolom-gap, zodat geen kaarttekst
  // wordt bedekt; de spline eindigt exact op de kaartrand en is klikbaar
  // (tooltip "Hypothese", opent de claim in het detailpaneel).
  DATA.edges.forEach(e => {
    if (!(e.id || "").startsWith("edge_clm_") || e.status !== "hypothesis") return;
    const A = tree.nodes.get(e.source), B = tree.nodes.get(e.target);
    if (!A || !B) return;
    const cl = DATA.claims[e.claim_id] || {};
    const dx = B.cx - A.cx, dy = B.cy - A.cy;
    const L = 34;
    let pA, pB, c1, c2;
    if (Math.abs(dx) >= Math.abs(dy)) {
      // horizontale verbinding via de zijkanten; boog in de gap boven/onder de rij
      pA = dx >= 0 ? [A.x + CARD_W, A.cy] : [A.x, A.cy];
      pB = dx >= 0 ? [B.x, B.cy] : [B.x + CARD_W, B.cy];
      const dirY = Math.min(A.cy, B.cy) > rowY(-state.depthUp) + 40 ? -1 : 1;
      c1 = [pA[0], pA[1] + dirY * L];
      c2 = [pB[0], pB[1] + dirY * L];
    } else {
      // verticale verbinding via onder/bovenkant; boog opzij in de kolom-gap
      pA = dy >= 0 ? [A.cx, A.y + CARD_H] : [A.cx, A.y];
      pB = dy >= 0 ? [B.cx, B.y] : [B.cx, B.y + CARD_H];
      const dirX = Math.min(A.cx, B.cx) > MARGIN_X + CARD_W + 40 ? -1 : 1;
      c1 = [pA[0] + dirX * L, pA[1]];
      c2 = [pB[0] + dirX * L, pB[1]];
    }
    const d = `M ${pA[0]} ${pA[1]} C ${c1[0]} ${c1[1]} ${c2[0]} ${c2[1]} ${pB[0]} ${pB[1]}`;
    const g = svgEl("g", { class: "hyp-claim", "data-claim": e.claim_id || "" });
    g.appendChild(svgEl("title", {}, `Hypothese: ${DATA.persons[e.source].display_name} ↔ ${DATA.persons[e.target].display_name}\n${cl.statement || e.claim_id || ""}`));
    g.appendChild(svgEl("path", { class: "hyp-hit", d }));
    g.appendChild(svgEl("path", { class: "hyp-spline", d }));
    g.addEventListener("click", ev => {
      ev.stopPropagation();
      if (state.justDragged) { state.justDragged = false; return; } // was een pan
      state.selectedClaim = e.claim_id || null;
      renderSidebar();
    });
    hypLayer.appendChild(g);
    track(Math.min(pA[0], pB[0], c1[0], c2[0]), Math.min(pA[1], pB[1], c1[1], c2[1]));
    track(Math.max(pA[0], pB[0], c1[0], c2[0]), Math.max(pA[1], pB[1], c1[1], c2[1]));
  });

  vp.appendChild(axisLayer);
  vp.appendChild(edgeLayer);
  vp.appendChild(nodeLayer);
  vp.appendChild(hypLayer); // splines als laatste: voorgrond boven de kaarten
  applyTransform();

  document.getElementById("focus-name").textContent = DATA.persons[state.focusId].display_name;
  renderSidebar();
}

function nodes_cx(tree, pid) { return tree.nodes.get(pid).cx; }

// ===== Pan & zoom =====
function applyTransform() {
  const t = state.transform;
  document.getElementById("viewport").setAttribute("transform", `translate(${t.x}, ${t.y}) scale(${t.k})`);
}
function initPanZoom() {
  const svg = document.getElementById("tree-svg");
  const container = document.getElementById("canvas-container");
  let drag = null;
  svg.addEventListener("mousedown", ev => {
    drag = { x: ev.clientX, y: ev.clientY, tx: state.transform.x, ty: state.transform.y, moved: false };
  });
  window.addEventListener("mousemove", ev => {
    if (!drag) return;
    const dx = ev.clientX - drag.x;
    const dy = ev.clientY - drag.y;
    if (Math.abs(dx) + Math.abs(dy) > 4) drag.moved = true;
    if (!drag.moved) return; // kleine verschuiving = klik, geen pan
    // Pannen wijzigt ALLEEN de translatie; de zoomfactor k blijft onaangeraakt.
    state.transform.x = drag.tx + dx;
    state.transform.y = drag.ty + dy;
    applyTransform();
  });
  window.addEventListener("mouseup", () => {
    // Was dit een echte pan? Dan mag de click die volgt géén focus-wissel veroorzaken.
    if (drag && drag.moved) {
      state.justDragged = true;
      // Wordt de muis boven lege canvas losgelaten, dan volgt er géén click op een
      // kaart die de vlag consumeert — ruim hem dan zelf op, anders slik de volgende
      // klik hem op en moet je twee keer klikken. (Een click vuurt vóór deze timeout.)
      setTimeout(() => { state.justDragged = false; }, 0);
    }
    drag = null;
  });
  svg.addEventListener("wheel", ev => {
    ev.preventDefault();
    const rect = container.getBoundingClientRect();
    const mx = ev.clientX - rect.left, my = ev.clientY - rect.top;
    const f = ev.deltaY < 0 ? 1.12 : 1 / 1.12;
    const k2 = Math.min(2.5, Math.max(0.2, state.transform.k * f));
    state.transform.x = mx - (mx - state.transform.x) * (k2 / state.transform.k);
    state.transform.y = my - (my - state.transform.y) * (k2 / state.transform.k);
    state.transform.k = k2;
    applyTransform();
  }, { passive: false });
  document.getElementById("zoom-in").addEventListener("click", () => { state.transform.k = Math.min(2.5, state.transform.k * 1.2); applyTransform(); });
  document.getElementById("zoom-out").addEventListener("click", () => { state.transform.k = Math.max(0.2, state.transform.k / 1.2); applyTransform(); });
  document.getElementById("zoom-fit").addEventListener("click", fitToView);
}
function fitToView() {
  const container = document.getElementById("canvas-container");
  const cw = container.clientWidth || 800, ch = container.clientHeight || 600;
  const w = Math.max(1, bounds.maxX - bounds.minX), h = Math.max(1, bounds.maxY - bounds.minY);
  const k = Math.min(2, Math.max(0.2, Math.min(cw / (w + 80), ch / (h + 80))));
  state.transform = { k, x: (cw - w * k) / 2 - bounds.minX * k, y: (ch - h * k) / 2 - bounds.minY * k };
  applyTransform();
}

// ===== Bediening: focus + generatietellers =====
// Anker de volgende render zo dat `pid` op exact dezelfde canvas-positie blijft
// als `prevPos` (de positie in de huidige layout). Zo verplaatst een klik/selectie
// de kaart niet op het canvas; alleen de rest van de boom schuift mee.
function keepPositionFrom(prevPos, pid) {
  if (!prevPos) return; // persoon nu niet in beeld: layout-offset ongemoeid laten
  layoutOff = { x: 0, y: 0 };
  const nf = computeTree().nodes.get(pid); // positie in de nieuwe layout, zonder offset
  if (nf) layoutOff = { x: prevPos.cx - nf.cx, y: prevPos.cy - nf.cy };
}
function setFocus(pid) {
  if (!DATA.persons[pid]) return;
  const prevPos = computeTree().nodes.get(pid); // positie in de HUIDIGE layout (oude focus)
  state.focusId = pid;
  state.selectedId = pid;
  state.selectedClaim = null; // klik op een kaart sluit een geopende claim
  keepPositionFrom(prevPos, pid);
  // Pan/zoom (state.transform) én de canvas-positie van de kaart blijven bewust
  // ongewijzigd bij focuswissel; fitten kan met de ⊡-knop.
  render();
}
function initControls() {
  const up = document.getElementById("depth-up");
  const down = document.getElementById("depth-down");
  up.value = state.depthUp;
  down.value = state.depthDown;
  const apply = () => {
    // eerst de huidige positie van de focus-kaart onthouden (oude diepte)...
    const prevPos = computeTree().nodes.get(state.focusId);
    state.depthUp = Math.max(0, Math.min(10, parseInt(up.value, 10) || 0));
    state.depthDown = Math.max(0, Math.min(10, parseInt(down.value, 10) || 0));
    up.value = state.depthUp;
    down.value = state.depthDown;
    // ...daarna de nieuwe layout verankeren: ook bij een diepte-wijziging blijft
    // de focus-kaart op zijn canvas-positie staan
    keepPositionFrom(prevPos, state.focusId);
    render();
  };
  document.querySelectorAll("[data-step]").forEach(btn => {
    btn.addEventListener("click", () => {
      const inp = btn.dataset.step === "up" ? up : down;
      inp.value = Math.max(0, Math.min(10, (parseInt(inp.value, 10) || 0) + parseInt(btn.dataset.d, 10)));
      apply();
    });
  });
  up.addEventListener("change", apply);
  down.addEventListener("change", apply);
}

// ===== Detailpaneel =====
function genLabel(p) {
  if (p.generation !== null && p.generation !== undefined) return `Gen. ${p.generation}${p.id === ANCHOR_ID ? " (★ anker)" : ""}`;
  if (p.estimated_generation) return `Gen. ~${p.estimated_generation.value} ±${p.estimated_generation.margin || 0} (schatting)`;
  return "Generatie onbekend";
}
function esc(s) {
  return String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}
function personLink(pid, label) {
  const p = DATA.persons[pid];
  return `<li><a data-focus="${pid}">${esc(label || (p ? p.display_name : pid))}</a></li>`;
}
// Detailpaneel voor een hypothese-claim (via klik op een amber spline):
// statement, gerelateerden, alle positions met bronverwijzingen (evidence).
function renderClaimPanel(cid) {
  const sb = document.getElementById("sidebar");
  const c = DATA.claims[cid];
  if (!c) { state.selectedClaim = null; renderSidebar(); return; }
  let html = `<h2>Hypothese-claim</h2>`;
  html += `<div class="sub">${esc(cid)}${c.backlog_ref ? " · " + esc(c.backlog_ref) : ""}</div>`;
  html += `<span class="badge hyp">Hypothese</span> `;
  html += `<button id="sb-close-claim">Terug naar persoon</button>`;
  html += `<h3>Statement</h3><p>${esc(c.statement || "")}</p>`;
  html += `<h3>Gerelateerden</h3><ul>${[c.subject_id, c.related_id].filter(Boolean).map(personLink).join("")}</ul>`;
  html += `<h3>Posities</h3>`;
  html += (c.positions || []).map((pos, i) => `
    <div class="claim-pos"><b>${i + 1}. ${esc(pos.label || "")}</b>
    <p>${esc(pos.assertion || "")}</p>
    <ul>${(pos.evidence || []).map(ev => {
      const src = DATA.sources[ev.source_id];
      return `<li><b>${esc(ev.source_id)}</b>${src && src.title ? " — " + esc(src.title) : ""}<br><span class="sub">${esc(ev.location || "")}</span></li>`;
    }).join("")}</ul></div>`).join("");
  if (c.resolution_criteria) html += `<h3>Oploscriteria</h3><p>${esc(c.resolution_criteria)}</p>`;
  sb.innerHTML = html;
  sb.classList.add("open");
  sb.querySelectorAll("a[data-focus]").forEach(a => a.addEventListener("click", () => setFocus(a.dataset.focus)));
  const cb = document.getElementById("sb-close-claim");
  if (cb) cb.addEventListener("click", () => { state.selectedClaim = null; renderSidebar(); });
}
function renderSidebar() {
  const sb = document.getElementById("sidebar");
  if (state.selectedClaim && DATA.claims[state.selectedClaim]) { renderClaimPanel(state.selectedClaim); return; }
  const pid = state.selectedId;
  if (!pid || !DATA.persons[pid]) { sb.classList.remove("open"); sb.innerHTML = ""; return; }
  const p = DATA.persons[pid];
  const st = statusStyle(p.evidence_status);
  let html = `<h2>${esc(p.full_name || p.display_name)}</h2>`;
  html += `<div class="sub">${esc(p.date_summary)} · ${esc(genLabel(p))}</div>`;
  html += `<span class="badge ${p.evidence_status}">${st.label}</span> `;
  html += `<button id="sb-focus">Focus op deze persoon</button>`;
  html += `<h3>Ouders</h3><ul>${(p.parents || []).map(par => personLink(par.person_id, `${par.role === "father" ? "Vader" : par.role === "mother" ? "Moeder" : "Ouder"}: ${par.name || (DATA.persons[par.person_id] || {}).display_name || par.person_id}`)).join("") || "<li>—</li>"}</ul>`;
  html += `<h3>Partner(s)</h3><ul>${(p.spouses || []).map(sp => personLink(sp.person_id, sp.name)).join("") || "<li>—</li>"}</ul>`;
  const kids = chronoIds((childrenLinks[pid] || []).map(c => c.pid));
  html += `<h3>Kinderen</h3><ul>${kids.map(k => personLink(k)).join("") || "<li>—</li>"}</ul>`;
  const evRows = [];
  ["birth", "baptism", "death", "burial"].forEach(k => {
    const eid = p.vital_events[k];
    if (eid && DATA.events[eid]) {
      const ev = DATA.events[eid];
      evRows.push(`<li><b>${{ birth: "Geboorte", baptism: "Doop", death: "Overlijden", burial: "Begrafenis" }[k]}:</b> ${esc((ev.date || {}).raw_text || (ev.date || {}).value || "?")}${ev.place ? `, ${esc(ev.place)}` : ""} <span class="badge ${ev.status}">${statusStyle(ev.status).label}</span></li>`);
    }
  });
  if (evRows.length) html += `<h3>Levensgebeurtenissen</h3><ul>${evRows.join("")}</ul>`;
  if (p.other_event_ids && p.other_event_ids.length) {
    html += `<h3>Overige gebeurtenissen</h3><ul>${p.other_event_ids.map(eid => {
      const ev = DATA.events[eid];
      return ev ? `<li>${esc(ev.event_type)}: ${esc((ev.date || {}).raw_text || (ev.date || {}).value || "?")}</li>` : "";
    }).join("")}</ul>`;
  }
  if (p.sources && p.sources.length) {
    html += `<h3>Bronnen</h3><ul>${p.sources.map(s => {
      const src = DATA.sources[s.source_id];
      return `<li><b>${esc(s.source_id)}</b>${src && src.title ? ` — ${esc(src.title)}` : ""}<br><span class="sub">${esc(s.location || "")}</span></li>`;
    }).join("")}</ul>`;
  }
  if (p.claim_ids && p.claim_ids.length) {
    html += `<h3>Claims</h3><ul>${p.claim_ids.map(cid => {
      const c = DATA.claims[cid];
      return `<li><span class="badge ${c ? c.status : "unverified"}">${c ? statusStyle(c.status).label : ""}</span> ${esc(cid)}</li>`;
    }).join("")}</ul>`;
  }
  if (p.notes) html += `<h3>Notities</h3><div>${esc(p.notes)}</div>`;
  sb.innerHTML = html;
  sb.classList.add("open");
  sb.querySelectorAll("a[data-focus]").forEach(a => a.addEventListener("click", () => setFocus(a.dataset.focus)));
  const fb = document.getElementById("sb-focus");
  if (fb) fb.addEventListener("click", () => setFocus(pid));
}

// ===== Legenda =====
function renderLegend() {
  const lg = document.getElementById("legend");
  const items = [
    ["#16a34a", 2, "", "Primair bewezen", false],
    ["#2563eb", 2, "", "Secundair", false],
    ["#475569", 1, "", "Onbewezen / GEDCOM", false],
    ["#64748b", 1, "5 4", "Hypothese / conflict", false],
    ["#d97706", 2, "7 5", "Hypothese-claim (spline, klikbaar)", false],
    ["#16a34a", 2, "", "kaart-rand: primair bewezen", true],
    ["#2563eb", 2, "", "kaart-rand: secundair", true],
    ["#64748b", 1.5, "", "kaart-rand: onbewezen", true],
  ];
  lg.innerHTML = items.map(([c, w, dash, label, card]) => card
    ? `<div><svg width="34" height="12"><rect x="1" y="1" width="30" height="10" rx="3" fill="#fff" stroke="${c}" stroke-width="${w}" /></svg>${label}</div>`
    : `<div><svg width="34" height="6"><line x1="0" y1="3" x2="34" y2="3" stroke="${c}" stroke-width="${w}"${dash ? ` stroke-dasharray="${dash}"` : ""} /></svg>${label}</div>`
  ).join("");
}

// ===== Init =====
function init() {
  const nP = Object.keys(DATA.persons).length;
  const nU = DATA.edges.filter(e => e.status === "unverified" || e.status === "legacy_import").length;
  const nC = Object.values(DATA.claims).filter(c => c.status === "conflict").length;
  document.getElementById("meta-summary").textContent =
    `${nP} personen · ${DATA.edges.length} relaties · ${nU} onbewezen · ${nC} conflicten · gegenereerd ${DATA.generated_at}`;
  renderLegend();
  initPanZoom();
  initControls();
  render();
  fitToView();
}
window.addEventListener("resize", applyTransform);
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
