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

        # Short lifespan label strictly distinguishing birth/baptism & death/burial
        start_lbl = None
        if vital_resolved["birth"]:
            start_lbl = f"geb. {format_date_short(vital_resolved['birth'])}"
        elif vital_resolved["baptism"]:
            start_lbl = f"ged. {format_date_short(vital_resolved['baptism'])}"

        end_lbl = None
        if vital_resolved["death"]:
            end_lbl = f"† {format_date_short(vital_resolved['death'])}"
        elif vital_resolved["burial"]:
            end_lbl = f"begr. {format_date_short(vital_resolved['burial'])}"

        ap = p.get("active_period") or {}
        if start_lbl and end_lbl:
            date_summary = f"{start_lbl} – {end_lbl}"
        elif start_lbl:
            date_summary = start_lbl
        elif end_lbl:
            date_summary = end_lbl
        elif ap.get("first_mention") and ap.get("last_mention") and ap["first_mention"] != ap["last_mention"]:
            date_summary = f"verm. {extract_year(ap['first_mention'])}–{extract_year(ap['last_mention'])}"
        elif ap.get("first_mention"):
            date_summary = f"verm. {extract_year(ap['first_mention'])}"
        else:
            date_summary = "datering onbekend"

        # Effective generation row (integer)
        if p.get("generation") is not None:
            gen_row = int(p["generation"])
            gen_label = f"Gen. {gen_row}" + (" ★" if gen_row == 0 else "")
            gen_is_estimated = False
        else:
            est = p.get("estimated_generation") or {}
            gen_row = int(est.get("value", 0))
            margin = est.get("margin", 1)
            gen_label = f"Gen. ~{gen_row} (±{margin})"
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
            vital_evidence_status = "secondary_only"

        evidence_status = "conflict" if has_conflict else vital_evidence_status

        birth_sort_key = compute_birth_sort_key(pid, p, vital_resolved, other_events)

        is_living = p.get("living") is True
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
                "gen_row": gen_row,
                "gen_label": gen_label,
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
                "evidence_status": "secondary_only",
                "vital_evidence_status": "secondary_only",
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
                "gen_row": gen_row,
                "gen_label": gen_label,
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

    def lineage_priority(pid: str) -> tuple[int, int, int, str]:
        ep = enriched_persons[pid]
        has_parents = 1 if any(par.get("person_id") in persons for par in ep["parents"]) else 0
        has_fixed_gen = 1 if ep["generation"] is not None else 0
        is_springorum = 1 if "springorum" in ((ep["names"].get("surname") or "").lower()) else 0
        return (has_parents, has_fixed_gen, is_springorum, pid)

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
            seen_src_keys: set[tuple[str, str]] = set()
            for owner_id, target_id in ((primary_id, spouse_id), (spouse_id, primary_id)):
                for s_entry in persons[owner_id].get("spouses") or []:
                    if s_entry.get("person_id") == target_id:
                        for sr in s_entry.get("sources") or []:
                            k = (str(sr.get("source_id") or ""), str(sr.get("location") or ""))
                            if k not in seen_src_keys:
                                seen_src_keys.add(k)
                                merged_sources.append(sr)

            cid = sp.get("claim_id")
            if cid:
                seen_claim_edges.add(cid)
            edges.append({
                "id": f"edge_sp_{primary_id}__{spouse_id}",
                "edge_type": "spouse",
                "source": primary_id,
                "target": spouse_id,
                "role": "spouse",
                "status": sp.get("status", "secondary_only"),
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

    # Add open identity / sibling / spouse conflict or hypothesis edges between two persons from claims
    for cid, cl in claims.items():
        if cid in seen_claim_edges:
            continue
        subj = cl.get("subject_id")
        rel = cl.get("related_id")
        if (
            subj in persons
            and rel in persons
            and cl.get("claim_type") in ("identity", "sibling", "spouse", "branch_link")
            and cl.get("status") in ("conflict", "hypothesis")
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
    --bg: #f6f5f0;
    --surface: #ffffff;
    --surface-muted: #f8fafc;
    --border: #e2e8f0;
    --text: #0f172a;
    --text-muted: #475569;
    --text-light: #64748b;

    --c-proven: #15803d;
    --c-proven-bg: #dcfce7;
    --c-secondary: #1d4ed8;
    --c-secondary-bg: #dbeafe;
    --c-hypothesis: #d97706;
    --c-hypothesis-bg: #fef3c7;
    --c-conflict: #dc2626;
    --c-conflict-bg: #fee2e2;

    --radius: 10px;
    --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.08);
    --shadow-md: 0 6px 20px rgba(15, 23, 42, 0.10);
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

  /* Layout */
  .app {
    display: flex;
    flex-direction: column;
    width: 100%;
    height: 100%;
  }

  /* Topbar */
  .topbar {
    display: flex;
    flex-direction: column;
    gap: 8px;
    padding: 9px 16px;
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    box-shadow: var(--shadow-sm);
    z-index: 30;
  }
  .topbar-row {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
  }

  .brand {
    display: flex;
    flex-direction: column;
    margin-right: 4px;
  }
  .brand-title {
    font-size: 15px;
    font-weight: 700;
    letter-spacing: -0.01em;
    color: var(--text);
  }
  .brand-sub {
    font-size: 11px;
    color: var(--text-light);
  }

  /* View mode tabs */
  .mode-tabs {
    display: inline-flex;
    background: #f1f5f9;
    padding: 3px;
    border-radius: 9px;
    border: 1px solid var(--border);
    gap: 2px;
  }
  .mode-tab {
    border: none;
    background: transparent;
    color: var(--text-muted);
    padding: 5px 11px;
    border-radius: 6px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.15s, color 0.15s, box-shadow 0.15s;
    white-space: nowrap;
  }
  .mode-tab:hover { color: var(--text); }
  .mode-tab.active {
    background: #ffffff;
    color: var(--text);
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.12);
  }

  /* Quick island navigation */
  .island-nav {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    flex-wrap: wrap;
  }
  .island-nav-label {
    font-size: 11px;
    font-weight: 600;
    color: var(--text-light);
    margin-right: 2px;
  }
  .island-btn {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 5px 10px;
    border-radius: 999px;
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--text);
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.15s, border-color 0.15s, transform 0.1s;
    white-space: nowrap;
  }
  .island-btn:hover {
    background: #f8fafc;
    border-color: #94a3b8;
  }
  .island-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    flex-shrink: 0;
  }

  .zoom-readout {
    font-size: 11px;
    font-family: var(--font-mono);
    color: var(--text-muted);
    min-width: 40px;
    text-align: center;
  }
  .zoom-readout.overview {
    color: #b45309;
    font-weight: 700;
  }

  /* Search box */
  .search-wrap {
    position: relative;
    flex: 1 1 220px;
    max-width: 320px;
  }
  .search-input {
    width: 100%;
    padding: 7px 30px 7px 12px;
    border: 1px solid var(--border);
    border-radius: 8px;
    font-size: 13px;
    background: var(--surface-muted);
    color: var(--text);
    outline: none;
    transition: border-color 0.15s, background 0.15s;
  }
  .search-input:focus {
    border-color: #3b82f6;
    background: #fff;
  }
  .search-clear {
    position: absolute;
    right: 6px;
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
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    box-shadow: var(--shadow-md);
    max-height: 300px;
    overflow-y: auto;
    display: none;
    z-index: 50;
  }
  .search-results.open { display: block; }
  .search-item {
    padding: 8px 12px;
    cursor: pointer;
    border-bottom: 1px solid #f1f5f9;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
  }
  .search-item:last-child { border-bottom: none; }
  .search-item:hover { background: #f1f5f9; }
  .search-item-name { font-size: 13px; font-weight: 600; }
  .search-item-meta { font-size: 11px; color: var(--text-light); }

  /* Legend filter bar */
  .legend {
    display: flex;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
  }
  .legend-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 10px;
    border-radius: 999px;
    border: 1px solid var(--border);
    background: var(--surface);
    font-size: 12px;
    font-weight: 500;
    cursor: pointer;
    user-select: none;
    transition: opacity 0.15s, transform 0.1s, box-shadow 0.15s;
  }
  .legend-pill:hover { box-shadow: var(--shadow-sm); }
  .legend-pill.inactive { opacity: 0.38; text-decoration: line-through; }
  .legend-line { width: 22px; height: 10px; flex-shrink: 0; }
  .legend-count {
    font-size: 10px;
    font-family: var(--font-mono);
    padding: 1px 5px;
    border-radius: 999px;
    background: #f1f5f9;
    color: var(--text-muted);
  }

  /* Controls */
  .controls {
    display: flex;
    align-items: center;
    gap: 6px;
    margin-left: auto;
  }
  .btn {
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--text);
    padding: 6px 10px;
    border-radius: 7px;
    font-size: 12px;
    font-weight: 500;
    cursor: pointer;
    transition: background 0.15s, border-color 0.15s;
  }
  .btn:hover { background: #f1f5f9; border-color: #cbd5e1; }
  .btn-icon { width: 30px; padding: 6px 0; text-align: center; font-weight: 700; }

  /* Workspace */
  .workspace {
    position: relative;
    flex: 1;
    display: flex;
    overflow: hidden;
  }

  /* Canvas */
  .canvas-container {
    position: relative;
    flex: 1;
    overflow: hidden;
    cursor: grab;
    background-color: var(--bg);
    background-image: radial-gradient(#cbd5e1 1px, transparent 1px);
    background-size: 24px 24px;
  }
  .canvas-container.dragging { cursor: grabbing; }
  svg#tree-svg {
    width: 100%;
    height: 100%;
    display: block;
  }

  /* SVG elements */
  .island-box {
    rx: 16;
    ry: 16;
    stroke-width: 1.5;
  }
  .island-title {
    font-size: 14px;
    font-weight: 700;
    fill: #0f172a;
  }
  .island-subtitle {
    font-size: 11px;
    fill: #475569;
  }

  .gen-line {
    stroke: #e2e8f0;
    stroke-width: 1;
    stroke-dasharray: 4 4;
  }
  .gen-label {
    font-size: 11px;
    font-family: var(--font-mono);
    fill: #64748b;
    font-weight: 600;
  }
  .gen-label.anchor {
    fill: #0f766e;
    font-weight: 700;
  }

  /* Node cards */
  .node-group { cursor: pointer; }
  .node-card {
    fill: #ffffff;
    stroke: #cbd5e1;
    stroke-width: 1.5;
    rx: 10;
    ry: 10;
    filter: drop-shadow(0 2px 4px rgba(15, 23, 42, 0.07));
    transition: stroke 0.15s, stroke-width 0.15s;
  }
  .node-group:hover .node-card {
    stroke: #3b82f6;
    stroke-width: 2.2;
  }
  .node-group.selected .node-card {
    stroke: #0f172a;
    stroke-width: 2.8;
    filter: drop-shadow(0 4px 12px rgba(15, 23, 42, 0.18));
  }
  .node-group.anchor .node-card {
    stroke: #0f766e;
    stroke-width: 2.4;
    fill: #f0fdfa;
  }
  .node-group.spouse-node .node-card {
    fill: #faf5ff;
    stroke: #c084fc;
    stroke-width: 1.5;
  }
  .node-group.spouse-node:hover .node-card {
    stroke: #9333ea;
    stroke-width: 2.2;
  }
  .node-group.spouse-node.selected .node-card {
    stroke: #581c87;
    stroke-width: 2.6;
  }
  .node-group.spouse-node .node-name {
    fill: #3b0764;
    font-weight: 600;
  }
  .spouse-pill-bg {
    fill: #f3e8ff;
    stroke: #d8b4fe;
    stroke-width: 1;
    rx: 7;
    ry: 7;
  }
  .spouse-pill-text {
    font-size: 9.5px;
    font-weight: 700;
    fill: #6b21a8;
    text-anchor: middle;
    dominant-baseline: central;
  }
  .node-group.unlinked .node-card {
    stroke-dasharray: 5 3;
  }
  .node-group.dimmed { opacity: 0.22; }
  .node-group.match .node-card {
    stroke: #f59e0b;
    stroke-width: 3;
  }
  .node-group.focus-center .node-card {
    stroke: #2563eb;
    stroke-width: 3.2;
    fill: #eff6ff;
    filter: drop-shadow(0 5px 14px rgba(37, 99, 235, 0.22));
  }

  .node-name {
    font-size: 12.2px;
    font-weight: 700;
    fill: #0f172a;
  }
  .node-name-sub {
    font-size: 11px;
    font-weight: 600;
    fill: #334155;
  }
  .node-dates {
    font-size: 10.5px;
    fill: #475569;
  }
  .node-gen {
    font-size: 10px;
    font-family: var(--font-mono);
    fill: #475569;
  }
  .node-conflict-dot {
    fill: #dc2626;
  }
  .node-conflict-txt {
    font-size: 10px;
    font-weight: 700;
    fill: #ffffff;
    text-anchor: middle;
  }

  /* Semantic zoom (< 45%) overview styling */
  .node-overview-group { display: none; }
  .node-status-strip { display: none; }
  svg#tree-svg.zoom-overview .node-detail-group { display: none; }
  svg#tree-svg.zoom-overview .node-overview-group { display: block; }
  svg#tree-svg.zoom-overview .node-status-strip { display: block; }
  svg#tree-svg.zoom-overview .edge-badge-group { display: none; }
  svg#tree-svg.zoom-overview .island-subtitle { display: none; }
  .node-overview-name {
    font-size: 16.5px;
    font-weight: 800;
    fill: #0f172a;
    text-anchor: middle;
    dominant-baseline: central;
  }
  .node-group.spouse-node .node-overview-name {
    fill: #4c1d95;
  }

  /* Focus breadcrumb bar */
  .focus-bar {
    position: absolute;
    left: 14px;
    top: 14px;
    right: 14px;
    max-width: calc(100% - 28px);
    display: none;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    padding: 8px 12px;
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(6px);
    border: 1px solid var(--border);
    border-radius: 10px;
    box-shadow: var(--shadow-sm);
    z-index: 15;
  }
  .focus-bar.visible { display: flex; }
  .focus-back-btn {
    border: 1px solid var(--border);
    background: var(--surface-muted);
    color: var(--text);
    padding: 4px 10px;
    border-radius: 7px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
  }
  .focus-back-btn:hover:not(:disabled) { background: #e2e8f0; }
  .focus-back-btn:disabled { opacity: 0.4; cursor: not-allowed; }
  .focus-crumbs {
    display: flex;
    align-items: center;
    gap: 4px;
    flex-wrap: wrap;
    font-size: 12px;
  }
  .focus-crumb {
    border: none;
    background: transparent;
    color: #2563eb;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    padding: 2px 5px;
    border-radius: 5px;
  }
  .focus-crumb:hover { background: #eff6ff; text-decoration: underline; }
  .focus-crumb.current {
    color: var(--text);
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    cursor: default;
    text-decoration: none;
  }
  .focus-crumb-sep { color: #94a3b8; font-size: 11px; }
  .focus-scope-pill {
    margin-left: auto;
    font-size: 11px;
    color: var(--text-muted);
    background: #f1f5f9;
    padding: 3px 9px;
    border-radius: 999px;
  }

  /* List / Tree View */
  .list-container {
    display: none;
    flex: 1;
    overflow-y: auto;
    padding: 18px 22px 60px;
    background: var(--bg);
  }
  .list-container.visible { display: block; }
  .list-inner {
    max-width: 1120px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 16px;
  }
  .list-island {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    box-shadow: var(--shadow-sm);
    overflow: hidden;
  }
  .list-island-head {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 11px 16px;
    border-bottom: 1px solid var(--border);
    cursor: pointer;
    user-select: none;
  }
  .list-island-title {
    font-size: 14px;
    font-weight: 700;
    color: var(--text);
  }
  .list-island-sub {
    font-size: 11.5px;
    color: var(--text-muted);
  }
  .list-island-count {
    margin-left: auto;
    font-size: 11px;
    font-family: var(--font-mono);
    background: rgba(255, 255, 255, 0.8);
    padding: 2px 8px;
    border-radius: 999px;
    border: 1px solid var(--border);
    color: var(--text-muted);
  }
  .list-island-body {
    padding: 8px 12px 12px;
  }
  .list-island-body.collapsed { display: none; }

  .tree-node { margin: 1px 0; }
  .tree-row {
    display: flex;
    align-items: center;
    gap: 7px;
    padding: 5px 8px;
    border-radius: 7px;
    cursor: pointer;
    transition: background 0.12s;
    flex-wrap: wrap;
  }
  .tree-row:hover { background: #f1f5f9; }
  .tree-row.selected { background: #dbeafe; outline: 1px solid #93c5fd; }
  .tree-row.match { background: #fef3c7; outline: 1px solid #f59e0b; }
  .tree-row.dimmed { opacity: 0.35; }
  .tree-toggle {
    width: 20px;
    height: 20px;
    border: none;
    background: transparent;
    color: var(--text-muted);
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
    border-radius: 4px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }
  .tree-toggle:hover { background: #e2e8f0; color: var(--text); }
  .tree-leaf-dot {
    width: 20px;
    text-align: center;
    color: #cbd5e1;
    font-size: 11px;
    flex-shrink: 0;
  }
  .tree-name {
    font-size: 13px;
    font-weight: 700;
    color: var(--text);
  }
  .tree-anchor-star {
    color: #0f766e;
    font-weight: 800;
  }
  .tree-dates {
    font-size: 11.5px;
    color: var(--text-muted);
  }
  .tree-gen {
    font-size: 10.5px;
    font-family: var(--font-mono);
    color: var(--text-light);
    background: #f1f5f9;
    padding: 1px 6px;
    border-radius: 5px;
  }
  .tree-spouse-chip {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    font-size: 11.5px;
    font-weight: 600;
    color: #6b21a8;
    background: #faf5ff;
    border: 1px solid #d8b4fe;
    padding: 1px 7px;
    border-radius: 999px;
    cursor: pointer;
  }
  .tree-spouse-chip:hover { background: #f3e8ff; border-color: #a855f7; }
  .tree-badges {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    margin-left: auto;
  }
  .tree-focus-btn {
    border: 1px solid var(--border);
    background: #ffffff;
    color: var(--text-muted);
    font-size: 11px;
    font-weight: 600;
    padding: 2px 7px;
    border-radius: 6px;
    cursor: pointer;
  }
  .tree-focus-btn:hover { border-color: #2563eb; color: #2563eb; background: #eff6ff; }
  .tree-children {
    margin-left: 20px;
    padding-left: 10px;
    border-left: 1px solid #e2e8f0;
  }
  .tree-children.collapsed { display: none; }

  /* Collapse button */
  .collapse-btn { cursor: pointer; }
  .collapse-circle {
    fill: #ffffff;
    stroke: #475569;
    stroke-width: 1.5;
  }
  .collapse-btn:hover .collapse-circle {
    fill: #0f172a;
    stroke: #0f172a;
  }
  .collapse-text {
    font-size: 11px;
    font-weight: 700;
    fill: #0f172a;
    text-anchor: middle;
    dominant-baseline: central;
    pointer-events: none;
  }
  .collapse-btn:hover .collapse-text { fill: #ffffff; }

  /* Prominent expandable children / parents hint pills (Focus & collapsed Canvas branches) */
  .expand-hint-btn { cursor: pointer; }
  .expand-hint-bg {
    fill: #eff6ff;
    stroke: #2563eb;
    stroke-width: 1.6;
    filter: drop-shadow(0 1px 3px rgba(37, 99, 235, 0.18));
    transition: fill 0.15s, stroke 0.15s;
  }
  .expand-hint-text {
    font-size: 10.5px;
    font-weight: 700;
    fill: #1d4ed8;
    text-anchor: middle;
    dominant-baseline: central;
    pointer-events: none;
  }
  .expand-hint-btn:hover .expand-hint-bg {
    fill: #2563eb;
    stroke: #1d4ed8;
  }
  .expand-hint-btn:hover .expand-hint-text { fill: #ffffff; }

  .expand-up-bg {
    fill: #f0fdfa;
    stroke: #0f766e;
    stroke-width: 1.4;
    transition: fill 0.15s, stroke 0.15s;
  }
  .expand-up-text {
    font-size: 10px;
    font-weight: 700;
    fill: #0f766e;
    text-anchor: middle;
    dominant-baseline: central;
    pointer-events: none;
  }
  .expand-hint-btn:hover .expand-up-bg {
    fill: #0f766e;
    stroke: #115e59;
  }
  .expand-hint-btn:hover .expand-up-text { fill: #ffffff; }

  .tree-kids-pill {
    display: inline-flex;
    align-items: center;
    gap: 3px;
    font-size: 11px;
    font-weight: 700;
    color: #1d4ed8;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    padding: 1px 7px;
    border-radius: 999px;
    cursor: pointer;
  }
  .tree-kids-pill:hover {
    background: #2563eb;
    border-color: #1d4ed8;
    color: #ffffff;
  }

  /* Edges */
  .edge-group { cursor: pointer; }
  .edge-hit {
    fill: none;
    stroke: transparent;
    stroke-width: 16;
  }
  .edge-path {
    fill: none;
    stroke-width: 2.4;
    stroke-linecap: round;
    stroke-linejoin: round;
    transition: stroke-width 0.15s, opacity 0.15s;
  }
  .edge-group:hover .edge-path,
  .edge-group.selected .edge-path {
    stroke-width: 4;
  }
  .edge-group.dimmed { opacity: 0.14; }
  .edge-proven_primary { stroke: var(--c-proven); }
  .edge-secondary_only { stroke: var(--c-secondary); }
  .edge-hypothesis { stroke: var(--c-hypothesis); stroke-dasharray: 3 5; stroke-width: 2.6; }
  .edge-conflict { stroke: var(--c-conflict); stroke-dasharray: 8 5; stroke-width: 2.6; }
  .edge-marriage {
    fill: none;
    stroke: #7c3aed;
    stroke-width: 1.5;
    stroke-linecap: round;
  }
  .edge-group:hover .edge-marriage,
  .edge-group.selected .edge-marriage {
    stroke: #5b21b6;
    stroke-width: 2.3;
  }
  .marriage-badge-bg {
    fill: #faf5ff;
    stroke: #a855f7;
    stroke-width: 1.3;
  }
  .marriage-badge-text {
    font-size: 11px;
    font-weight: 700;
    fill: #6b21a8;
    text-anchor: middle;
    dominant-baseline: central;
  }
  .couple-stem {
    fill: none;
    stroke: #94a3b8;
    stroke-width: 1.8;
    stroke-linecap: round;
  }
  .legend-static {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 10px;
    border-radius: 999px;
    border: 1px solid #d8b4fe;
    background: #faf5ff;
    font-size: 12px;
    font-weight: 500;
    color: #6b21a8;
  }

  .edge-badge-bg {
    fill: #fee2e2;
    stroke: #dc2626;
    stroke-width: 1.2;
    rx: 9;
    ry: 9;
  }
  .edge-badge-text {
    font-size: 10px;
    font-weight: 700;
    fill: #991b1b;
    text-anchor: middle;
    dominant-baseline: central;
  }
  .edge-badge-hyp-bg {
    fill: #fef3c7;
    stroke: #d97706;
    stroke-width: 1.2;
    rx: 9;
    ry: 9;
  }
  .edge-badge-hyp-text {
    font-size: 10px;
    font-weight: 700;
    fill: #92400e;
    text-anchor: middle;
    dominant-baseline: central;
  }

  /* Floating canvas hint */
  .canvas-hint {
    position: absolute;
    left: 14px;
    bottom: 14px;
    background: rgba(255, 255, 255, 0.92);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 6px 10px;
    font-size: 11px;
    color: var(--text-muted);
    box-shadow: var(--shadow-sm);
    pointer-events: none;
  }

  /* Side panel */
  .sidebar {
    width: 440px;
    max-width: 92vw;
    background: var(--surface);
    border-left: 1px solid var(--border);
    box-shadow: -4px 0 20px rgba(15, 23, 42, 0.08);
    display: flex;
    flex-direction: column;
    transform: translateX(100%);
    transition: transform 0.2s ease;
    position: absolute;
    right: 0;
    top: 0;
    bottom: 0;
    z-index: 25;
  }
  .sidebar.open { transform: translateX(0); }

  .sidebar-header {
    padding: 16px 18px 12px;
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 10px;
  }
  .sidebar-title {
    margin: 0;
    font-size: 17px;
    font-weight: 700;
    line-height: 1.25;
  }
  .sidebar-subtitle {
    margin-top: 4px;
    font-size: 12px;
    color: var(--text-light);
    font-family: var(--font-mono);
  }
  .sidebar-close {
    border: 1px solid var(--border);
    background: var(--surface-muted);
    color: var(--text-muted);
    width: 28px;
    height: 28px;
    border-radius: 7px;
    cursor: pointer;
    font-size: 16px;
    flex-shrink: 0;
  }
  .sidebar-close:hover { background: #e2e8f0; color: var(--text); }

  .sidebar-body {
    flex: 1;
    overflow-y: auto;
    padding: 16px 18px 28px;
  }

  .section { margin-bottom: 18px; }
  .section-title {
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--text-light);
    margin: 0 0 8px;
  }

  /* Badges */
  .badge {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 2px 8px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 600;
  }
  .badge-proven_primary { background: var(--c-proven-bg); color: var(--c-proven); }
  .badge-secondary_only { background: var(--c-secondary-bg); color: var(--c-secondary); }
  .badge-hypothesis { background: var(--c-hypothesis-bg); color: #92400e; }
  .badge-conflict { background: var(--c-conflict-bg); color: var(--c-conflict); }
  .badge-primary { background: #dcfce7; color: #166534; }
  .badge-secondary { background: #dbeafe; color: #1e40af; }
  .badge-manuscript { background: #f3e8ff; color: #6b21a8; }
  .badge-online_database { background: #f1f5f9; color: #475569; }
  .badge-dna { background: #fce7f3; color: #9d174d; }

  /* Vital events 2x2 grid */
  .vitals-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
  }
  .vital-card {
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 9px 10px;
    background: var(--surface-muted);
  }
  .vital-card.known { background: #ffffff; }
  .vital-label {
    font-size: 10.5px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: var(--text-light);
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 4px;
  }
  .vital-date {
    font-size: 13px;
    font-weight: 700;
    color: var(--text);
  }
  .vital-empty {
    font-size: 12px;
    font-style: italic;
    color: #94a3b8;
  }
  .vital-place {
    font-size: 11px;
    color: var(--text-muted);
    margin-top: 2px;
  }
  .vital-raw {
    font-size: 10.5px;
    color: var(--text-light);
    margin-top: 3px;
    font-style: italic;
  }

  /* Generation box */
  .gen-box {
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 12px;
    background: #f8fafc;
    font-size: 12.5px;
    line-height: 1.45;
  }
  .gen-box.anchor {
    background: #f0fdfa;
    border-color: #99f6e4;
  }

  /* Link buttons inside sidebar */
  .person-link {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 9px;
    border: 1px solid var(--border);
    border-radius: 7px;
    background: #fff;
    color: var(--text);
    font-size: 12.5px;
    font-weight: 600;
    cursor: pointer;
    margin: 2px 4px 4px 0;
  }
  .person-link:hover { border-color: #3b82f6; background: #eff6ff; }

  /* Source cards */
  .source-item {
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 8px 10px;
    margin-bottom: 6px;
    background: #fff;
    font-size: 12px;
  }
  .source-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 6px;
    margin-bottom: 3px;
  }
  .source-id {
    font-family: var(--font-mono);
    font-size: 11px;
    font-weight: 700;
    color: #0f172a;
  }
  .source-title { color: var(--text-muted); font-size: 11.5px; }
  .source-loc {
    margin-top: 3px;
    font-size: 11px;
    color: #1e40af;
    font-weight: 500;
  }
  .source-path {
    margin-top: 2px;
    font-family: var(--font-mono);
    font-size: 10px;
    color: var(--text-light);
    word-break: break-all;
  }

  /* Claim & side-by-side positions */
  .claim-card {
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 11px 12px;
    margin-bottom: 10px;
    background: #fff;
  }
  .claim-card.conflict {
    border-color: #fca5a5;
    background: #fff5f5;
  }
  .claim-card.hypothesis {
    border-color: #fcd34d;
    background: #fffbeb;
  }
  .claim-statement {
    font-size: 12.5px;
    font-weight: 600;
    margin: 6px 0 8px;
    line-height: 1.4;
  }
  .positions-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
    gap: 8px;
    margin-top: 8px;
  }
  .position-card {
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 8px 9px;
    font-size: 11.5px;
    line-height: 1.4;
  }
  .position-label {
    font-weight: 700;
    font-size: 11px;
    color: #0f172a;
    margin-bottom: 4px;
    padding-bottom: 3px;
    border-bottom: 1px solid #f1f5f9;
  }
  .position-ev {
    margin-top: 6px;
    padding-top: 4px;
    border-top: 1px dashed #e2e8f0;
    font-size: 10.5px;
    color: var(--text-muted);
  }
  .resolution-box {
    margin-top: 8px;
    padding: 7px 9px;
    background: rgba(255,255,255,0.85);
    border-left: 3px solid #64748b;
    font-size: 11.5px;
    color: var(--text-muted);
  }
  .notes-box {
    font-size: 12.5px;
    line-height: 1.5;
    color: var(--text-muted);
    background: #f8fafc;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 9px 11px;
  }
</style>
</head>
<body>
<div class="app">
  <header class="topbar">
    <div class="topbar-row">
      <div class="brand">
        <div class="brand-title">Springorum — Stamboomviewer</div>
        <div class="brand-sub" id="meta-summary">Laden…</div>
      </div>

      <div class="mode-tabs" id="mode-tabs" role="tablist" aria-label="Weergavemodus">
        <button class="mode-tab active" data-mode="focus" role="tab" title="Focuspersoon met 2 generaties omhoog en 2 omlaag">🎯 Focus</button>
        <button class="mode-tab" data-mode="list" role="tab" title="Compacte verticaal ingesprongen boomlijst">📋 Lijst</button>
        <button class="mode-tab" data-mode="canvas" role="tab" title="Volledige kaart met alle 3 eilanden en orthogonale lijnen">🗺️ Volledige kaart</button>
      </div>

      <div class="island-nav" id="island-nav" title="Spring direct naar eiland"></div>

      <div class="search-wrap">
        <input id="search-input" class="search-input" type="text" placeholder="Zoek op naam, variant of jaartal (bijv. 1625, Sibertus)…" autocomplete="off">
        <button id="search-clear" class="search-clear" title="Wis zoekopdracht">&times;</button>
        <div id="search-results" class="search-results"></div>
      </div>
    </div>

    <div class="topbar-row">
      <div class="legend" id="legend-bar" title="Klik om relatietypes te filteren"></div>

      <div class="controls">
        <button class="btn" id="btn-expand-all" title="Alle takken uitklappen">Alles +</button>
        <button class="btn" id="btn-collapse-all" title="Subtakken inklappen">Alles −</button>
        <button class="btn btn-icon" id="btn-zoom-out" title="Uitzoomen">−</button>
        <span class="zoom-readout" id="zoom-readout" title="Huidig zoomniveau (< 45% schakelt overzichtsmodus in)">100%</span>
        <button class="btn btn-icon" id="btn-zoom-in" title="Inzoomen">+</button>
        <button class="btn" id="btn-fit" title="Passend in venster">Passend</button>
      </div>
    </div>
  </header>

  <main class="workspace">
    <div class="canvas-container" id="canvas-container">
      <div class="focus-bar" id="focus-bar">
        <button class="focus-back-btn" id="focus-back-btn" disabled title="Vorige focuspersoon">← Terug</button>
        <div class="focus-crumbs" id="focus-crumbs"></div>
        <span class="focus-scope-pill" id="focus-scope-pill">2 gen. omhoog · 2 gen. omlaag · klik op kaart om te focussen</span>
      </div>
      <svg id="tree-svg" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <marker id="arrow-proven_primary" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#15803d"/>
          </marker>
          <marker id="arrow-secondary_only" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#1d4ed8"/>
          </marker>
          <marker id="arrow-hypothesis" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
          </marker>
          <marker id="arrow-conflict" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#dc2626"/>
          </marker>
        </defs>
        <g id="viewport"></g>
      </svg>
      <div class="canvas-hint" id="canvas-hint">Sleep om te pannen · Scroll om te zoomen · Klik op persoon om te focussen of lijn voor bronnen</div>
    </div>

    <div class="list-container" id="list-container">
      <div class="list-inner" id="list-inner"></div>
    </div>

    <aside class="sidebar" id="sidebar">
      <div class="sidebar-header">
        <div>
          <h2 class="sidebar-title" id="sidebar-title">Details</h2>
          <div class="sidebar-subtitle" id="sidebar-subtitle"></div>
        </div>
        <button class="sidebar-close" id="sidebar-close" title="Sluiten">&times;</button>
      </div>
      <div class="sidebar-body" id="sidebar-body"></div>
    </aside>
  </main>
</div>

<script>
const DATA = __DATA_JSON__;

const STATUS_META = {
  proven_primary: { label: "Primair bewezen", short: "primair",   color: "#15803d", dash: "" },
  secondary_only: { label: "Secundaire bron", short: "secundair", color: "#1d4ed8", dash: "" },
  hypothesis:     { label: "Hypothese",       short: "hypothese", color: "#d97706", dash: "3 5" },
  conflict:       { label: "Conflict",        short: "conflict",  color: "#dc2626", dash: "8 5" },
};

const SOURCE_TYPE_LABEL = {
  primary: "Primaire bron",
  secondary: "Secundaire literatuur",
  manuscript: "Manuscript",
  online_database: "Online / Website",
  dna: "DNA",
};

const DEFAULT_FOCUS_ID = DATA.persons["reinhard_springorum_1593"]
  ? "reinhard_springorum_1593"
  : Object.keys(DATA.persons)[0];

const state = {
  viewMode: "focus", // "focus" | "list" | "canvas"
  focusId: DEFAULT_FOCUS_ID,
  focusHistory: [], // stack of previous focusIds for Back & breadcrumbs
  activeStatuses: new Set(["proven_primary", "secondary_only", "hypothesis", "conflict"]),
  collapsed: new Set(), // canvas collapsed nodes
  listCollapsed: new Set(), // list collapsed nodes
  listCollapsedIslands: new Set(),
  canvasInitialized: false,
  selectedType: null, // "person" | "edge"
  selectedId: null,
  searchQuery: "",
  matchedPersonIds: new Set(),
  transform: { x: 40, y: 40, k: 0.9 },
  layout: null,
};

// Build adjacency maps (including all parent_child edges, spouses, and claim links)
const allParentsByChild = {};
const allChildrenByParent = {};
const allSpousesOf = {};

// Chronological birth -> fallback baptism -> rightmost comparator
function comparePersonsChrono(a, b) {
  const ka = (a && a.birth_sort_key) || [2, "9999-99-99", a ? a.id : ""];
  const kb = (b && b.birth_sort_key) || [2, "9999-99-99", b ? b.id : ""];
  if (ka[0] !== kb[0]) return ka[0] - kb[0];
  if (ka[1] !== kb[1]) return ka[1].localeCompare(kb[1]);
  return ka[2].localeCompare(kb[2]);
}

// Build non-conflict parent->children adjacency & spouse lookup
const childrenByParent = {};
const nonConflictParentsByChild = {};
const spouseEdgeByPair = {};
const spousesByPrimary = {};

Object.keys(DATA.persons).forEach(pid => {
  childrenByParent[pid] = [];
  nonConflictParentsByChild[pid] = [];
  spousesByPrimary[pid] = [];
  allParentsByChild[pid] = [];
  allChildrenByParent[pid] = [];
  allSpousesOf[pid] = [];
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

// Sort every parent's children chronologically (birth -> fallback baptism -> undated rightmost)
Object.keys(childrenByParent).forEach(pid => {
  childrenByParent[pid].sort((aId, bId) => comparePersonsChrono(DATA.persons[aId], DATA.persons[bId]));
  allChildrenByParent[pid].sort((aId, bId) => comparePersonsChrono(DATA.persons[aId], DATA.persons[bId]));
});

function initDefaultCanvasCollapse() {
  // Collapse deep sub-branches from gen_row >= 5 so the full canvas starts clean & immediately readable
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
  // Hide children if their lineage parent is collapsed/hidden, and hide married-in spouses when their partner is hidden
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
      // Ignore married-in spouse parents when checking whether the lineage parent is collapsed/hidden
      const lineagePars = pars.filter(parId => !(DATA.persons[parId] && DATA.persons[parId].is_spouse_node));
      const checkPars = lineagePars.length ? lineagePars : pars;
      const allBlocked = checkPars.every(par => state.collapsed.has(par) || hidden.has(par));
      if (allBlocked) {
        hidden.add(pid);
        changed = true;
      }
    }
  }
  return hidden;
}

// Layout geometry constants
const CARD_W = 256;
const CARD_H = 98;
const COL_GAP = 60;
const SPOUSE_GAP = 44;
const ROW_H = 176;
const ISLAND_PAD_X = 36;
const ISLAND_PAD_TOP = 64;
const ISLAND_PAD_BOT = 36;
const ISLAND_GAP = 140;
const LEFT_AXIS_W = 104;

function computeLayout() {
  const hidden = getHiddenPersons();
  const visiblePersons = Object.values(DATA.persons).filter(p => !hidden.has(p.id));
  const visibleIds = new Set(visiblePersons.map(p => p.id));

  const allRows = visiblePersons.map(p => p.gen_row);
  const minRow = allRows.length ? Math.min(...allRows) : -6;
  const maxRow = allRows.length ? Math.max(...allRows) : 4;

  const nodePos = {};
  const coupleMidpoints = {}; // key: "primaryId__spouseId" -> { x, y, primaryId, spouseId }
  const islandBoxes = [];
  let cursorX = LEFT_AXIS_W + 24;

  for (const isl of DATA.islands) {
    const members = visiblePersons.filter(p => p.island === isl.id);
    if (!members.length) continue;

    // Group members by gen_row
    const byRow = {};
    members.forEach(m => {
      if (!byRow[m.gen_row]) byRow[m.gen_row] = [];
      byRow[m.gen_row].push(m);
    });

    const rows = Object.keys(byRow).map(Number).sort((a, b) => a - b);

    // Build horizontal units per row: each primary person + attached married-in spouse(s) side-by-side
    const unitsByRow = {};
    const rowWidths = {};

    rows.forEach(r => {
      const rowSet = new Set(byRow[r].map(m => m.id));
      const attachedSpouses = new Set();
      const units = [];

      byRow[r].forEach(m => {
        if (m.is_spouse_node && m.partner_of && rowSet.has(m.partner_of)) {
          attachedSpouses.add(m.id);
        }
      });

      byRow[r].forEach(m => {
        if (attachedSpouses.has(m.id)) return;
        const mySpouses = (spousesByPrimary[m.id] || [])
          .filter(spId => attachedSpouses.has(spId))
          .map(spId => DATA.persons[spId]);
        const unitMembers = [m, ...mySpouses];
        const width = unitMembers.length * CARD_W + (unitMembers.length - 1) * SPOUSE_GAP;
        units.push({
          primary: m,
          members: unitMembers,
          width,
        });
      });

      unitsByRow[r] = units;
      const totalRowW = units.reduce((acc, u) => acc + u.width, 0) + Math.max(0, units.length - 1) * COL_GAP;
      rowWidths[r] = totalRowW;
    });

    const innerW = Math.max(...rows.map(r => rowWidths[r]), 260);
    const boxW = innerW + ISLAND_PAD_X * 2;
    const islMinRow = Math.min(...rows);
    const islMaxRow = Math.max(...rows);
    const topY = (islMinRow - minRow) * ROW_H + 30;
    const botY = (islMaxRow - minRow) * ROW_H + 30 + ISLAND_PAD_TOP + CARD_H + ISLAND_PAD_BOT;

    // Position rows top-down so child rows group by parent X and sort siblings chronologically
    rows.forEach(r => {
      const units = unitsByRow[r];

      // Determine parent anchor X for each unit (if parent already placed in an earlier row)
      function parentAnchorX(u) {
        const pars = (nonConflictParentsByChild[u.primary.id] || []).filter(pid => nodePos[pid] && visibleIds.has(pid));
        if (!pars.length) return null;
        // Prefer couple midpoint if both parents form a positioned couple
        if (pars.length >= 2) {
          for (const a of pars) {
            for (const b of pars) {
              if (a !== b && coupleMidpoints[`${a}__${b}`]) {
                return coupleMidpoints[`${a}__${b}`].x;
              }
            }
          }
        }
        const sum = pars.reduce((acc, pid) => acc + nodePos[pid].cx, 0);
        return sum / pars.length;
      }

      units.sort((ua, ub) => {
        if (ua.primary.id === "reinhard_springorum_1593") return -1;
        if (ub.primary.id === "reinhard_springorum_1593") return 1;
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

      // Center row under its parents' mean X when all units share positioned parents, clamped inside island
      const anchoredXs = units.map(parentAnchorX).filter(x => x !== null);
      let startX = minStartX + (innerW - rowW) / 2;
      if (anchoredXs.length === units.length && anchoredXs.length > 0) {
        const meanParentX = anchoredXs.reduce((a, b) => a + b, 0) / anchoredXs.length;
        startX = Math.max(minStartX, Math.min(maxStartX, meanParentX - rowW / 2));
      }

      const y = (r - minRow) * ROW_H + 30 + ISLAND_PAD_TOP;
      let ux = startX;
      units.forEach(u => {
        let mx = ux;
        u.members.forEach((m, idx) => {
          nodePos[m.id] = {
            x: mx,
            y,
            cx: mx + CARD_W / 2,
            cy: y + CARD_H / 2,
          };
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

  const totalW = cursorX + 40;
  const totalH = (maxRow - minRow + 1) * ROW_H + 140;

  return { mode: "canvas", hidden, nodePos, coupleMidpoints, islandBoxes, minRow, maxRow, totalW, totalH };
}

function computeFocusSubset(focusId) {
  const included = new Set();
  if (!focusId || !DATA.persons[focusId]) return included;

  const addWithSpouses = (pid) => {
    if (!pid || !DATA.persons[pid]) return;
    included.add(pid);
    (allSpousesOf[pid] || []).forEach(sp => included.add(sp));
  };

  // Focus person + spouse(s)
  addWithSpouses(focusId);

  // Up to 2 generations UP (parents + grandparents, including conflict parent links)
  const genUp1 = new Set();
  (allParentsByChild[focusId] || []).forEach(par => {
    genUp1.add(par);
    addWithSpouses(par);
  });
  genUp1.forEach(par => {
    (allParentsByChild[par] || []).forEach(gp => {
      addWithSpouses(gp);
    });
  });

  // Up to 2 generations DOWN (children + grandchildren of focus person and their spouse(s))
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
      (allChildrenByParent[pid] || []).forEach(gc => {
        addWithSpouses(gc);
      });
    });
  });

  // Direct cross-island identity / sibling / branch_link claim counterparts of focusId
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

  const allRows = visiblePersons.map(p => p.gen_row);
  const minRow = allRows.length ? Math.min(...allRows) : 0;
  const maxRow = allRows.length ? Math.max(...allRows) : 0;

  const byRow = {};
  visiblePersons.forEach(p => {
    if (!byRow[p.gen_row]) byRow[p.gen_row] = [];
    byRow[p.gen_row].push(p);
  });
  const rows = Object.keys(byRow).map(Number).sort((a, b) => a - b);

  // Build horizontal couple/person units per row
  const unitsByRow = {};
  const rowWidths = {};

  rows.forEach(r => {
    const rowSet = new Set(byRow[r].map(m => m.id));
    const attached = new Set();
    const units = [];

    // Pair spouses in the same row side-by-side (prefer focusId or lineage primary on the left)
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

  const innerW = Math.max(...rows.map(r => rowWidths[r]), 520);
  const topOffset = 82; // leave clean room for the floating Focus breadcrumb bar
  const baseLeft = LEFT_AXIS_W + 44;

  const nodePos = {};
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

  const totalW = baseLeft + innerW + 80;
  const totalH = (maxRow - minRow + 1) * ROW_H + topOffset + 70;
  return {
    mode: "focus",
    focusId,
    hidden: new Set(),
    nodePos,
    coupleMidpoints,
    islandBoxes: [],
    minRow,
    maxRow,
    totalW,
    totalH,
    topOffset,
  };
}

function svgEl(tag, attrs = {}, text = null) {
  const el = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [k, v] of Object.entries(attrs)) {
    el.setAttribute(k, String(v));
  }
  if (text !== null) el.textContent = text;
  return el;
}

function truncate(str, max) {
  return str && str.length > max ? str.slice(0, max - 1) + "…" : (str || "");
}

function wrapCardName(str, maxLine = 27) {
  const s = (str || "").trim();
  if (s.length <= maxLine) return [s];
  // Prefer splitting cleanly before a trailing contextual parenthetical like '(koster Henrichenburg)'
  const parenIdx = s.indexOf(" (");
  if (parenIdx > 0 && parenIdx <= maxLine) {
    return [s.slice(0, parenIdx), truncate(s.slice(parenIdx + 1), maxLine + 3)];
  }
  // Otherwise break at last space within maxLine
  const cut = s.lastIndexOf(" ", maxLine);
  if (cut > 0) {
    return [s.slice(0, cut), truncate(s.slice(cut + 1), maxLine + 2)];
  }
  return [truncate(s, maxLine)];
}

function renderLegend() {
  const bar = document.getElementById("legend-bar");
  bar.innerHTML = "";
  const counts = { proven_primary: 0, secondary_only: 0, hypothesis: 0, conflict: 0 };
  DATA.edges.forEach(e => {
    if (e.edge_type !== "spouse" && counts[e.status] !== undefined) counts[e.status]++;
  });

  for (const [key, meta] of Object.entries(STATUS_META)) {
    const pill = document.createElement("button");
    pill.className = "legend-pill" + (state.activeStatuses.has(key) ? "" : " inactive");
    pill.innerHTML = `
      <svg class="legend-line" viewBox="0 0 22 10">
        <line x1="1" y1="5" x2="21" y2="5" stroke="${meta.color}" stroke-width="2.6" stroke-linecap="round" ${meta.dash ? `stroke-dasharray="${meta.dash}"` : ""}/>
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

  // Visual key for marriage / partner link
  const marriageKey = document.createElement("span");
  marriageKey.className = "legend-static";
  marriageKey.title = "Horizontale huwelijkslijn tussen partners; kinderen ontspringen onder ∞";
  marriageKey.innerHTML = `
    <svg class="legend-line" viewBox="0 0 22 10">
      <line x1="1" y1="3.2" x2="21" y2="3.2" stroke="#7c3aed" stroke-width="1.5"/>
      <line x1="1" y1="6.8" x2="21" y2="6.8" stroke="#7c3aed" stroke-width="1.5"/>
    </svg>
    <span>∞ Huwelijk / Partner</span>
  `;
  bar.appendChild(marriageKey);
}

function renderIslandNav() {
  const nav = document.getElementById("island-nav");
  nav.innerHTML = `<span class="island-nav-label">Eilanden:</span>`;
  for (const isl of DATA.islands) {
    const btn = document.createElement("button");
    btn.className = "island-btn";
    btn.title = `Spring naar ${isl.title}`;
    btn.innerHTML = `<span class="island-dot" style="background:${isl.accent};"></span><span>${escapeHtml(isl.short_label || isl.title)}</span>`;
    btn.addEventListener("click", () => jumpToIsland(isl.id));
    nav.appendChild(btn);
  }
}

function applyTransform() {
  const vp = document.getElementById("viewport");
  const svg = document.getElementById("tree-svg");
  const { x, y, k } = state.transform;
  vp.setAttribute("transform", `translate(${x}, ${y}) scale(${k})`);

  // Semantic zoom: hide fine details & emphasize name + evidence bar when zoomed out < 45%
  const isOverview = k < 0.45;
  svg.classList.toggle("zoom-overview", isOverview);

  const readout = document.getElementById("zoom-readout");
  if (readout) {
    readout.textContent = `${Math.round(k * 100)}%`;
    readout.classList.toggle("overview", isOverview);
    readout.title = isOverview
      ? "Overzichtsmodus actief (< 45%): detailregels verborgen, klik kaart voor zijpaneel"
      : "Huidig zoomniveau (< 45% schakelt overzichtsmodus in)";
  }
}

function fitToView(maxScale = 1.05, minScale = 0.25) {
  if (!state.layout) return;
  const container = document.getElementById("canvas-container");
  const cw = container.clientWidth || window.innerWidth;
  const ch = container.clientHeight || (window.innerHeight - 110);
  const { totalW, totalH } = state.layout;
  const pad = 28;
  const k = Math.min((cw - pad * 2) / totalW, (ch - pad * 2) / totalH, maxScale);
  const clampedK = Math.max(minScale, k);
  state.transform = {
    k: clampedK,
    x: (cw - totalW * clampedK) / 2,
    y: Math.max(16, (ch - totalH * clampedK) / 2),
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
  const cw = container.clientWidth || window.innerWidth;
  const ch = container.clientHeight || (window.innerHeight - 110);
  const pad = 34;
  const k = Math.min((cw - pad * 2) / box.w, (ch - pad * 2) / box.h, 0.98);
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

  // Canvas mode: ensure island box exists and center smoothly on it
  if (!state.layout || state.layout.mode !== "canvas") {
    renderCanvasView();
  }
  fitToIsland(islandId);
}

function updateToolbarForMode() {
  document.querySelectorAll(".mode-tab").forEach(btn => {
    btn.classList.toggle("active", btn.getAttribute("data-mode") === state.viewMode);
  });

  const isList = state.viewMode === "list";
  const isFocus = state.viewMode === "focus";
  document.getElementById("canvas-container").style.display = isList ? "none" : "block";
  document.getElementById("list-container").classList.toggle("visible", isList);
  document.getElementById("focus-bar").classList.toggle("visible", isFocus);

  // Show expand/collapse buttons in Canvas & List; zoom/fit buttons in Focus & Canvas
  document.getElementById("btn-expand-all").style.display = isFocus ? "none" : "";
  document.getElementById("btn-collapse-all").style.display = isFocus ? "none" : "";
  document.getElementById("btn-zoom-out").style.display = isList ? "none" : "";
  document.getElementById("zoom-readout").style.display = isList ? "none" : "";
  document.getElementById("btn-zoom-in").style.display = isList ? "none" : "";
  document.getElementById("btn-fit").style.display = isList ? "none" : "";

  const hint = document.getElementById("canvas-hint");
  if (hint) {
    hint.textContent = isFocus
      ? "Focus-weergave (2 gen. omhoog & omlaag) · Klik op een andere persoon om te focussen · Sleep/scroll om te bewegen"
      : "Volledige kaart · Sleep om te pannen · Scroll om te zoomen (< 45% = overzichtsmodus) · Klik op persoon of lijn voor bronnen";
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
      // Start full canvas at a readable zoom centered on the active focus person's island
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
    btn.textContent = truncate(p.display_name, 28);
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
    fitToView(1.0, 0.45);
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
    // Expand island & all ancestors in list view, then scroll row into view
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
    (nonConflictParentsByChild[cur] || []).forEach(p => toVisit.push(p));
  }
  if (expandedAny || !state.layout || state.layout.mode !== "canvas") renderCanvasView();

  const pos = state.layout && state.layout.nodePos[pid];
  if (pos) {
    const container = document.getElementById("canvas-container");
    const sidebarW = 440;
    const availW = Math.max(container.clientWidth - sidebarW, 300);
    const ch = container.clientHeight;
    const targetK = Math.max(state.transform.k, 0.88);
    state.transform = {
      k: targetK,
      x: availW / 2 - pos.cx * targetK,
      y: ch / 2 - pos.cy * targetK,
    };
    applyTransform();
  }
  selectPerson(pid, false);
}

function renderGraph() {
  renderActiveView();
}

function renderSvgLayout(layout) {
  const vp = document.getElementById("viewport");
  vp.innerHTML = "";

  const isFocusMode = layout.mode === "focus";
  const hasSearch = state.searchQuery.trim().length > 0;
  const baseTopOffset = isFocusMode ? (layout.topOffset || 82) : (30 + ISLAND_PAD_TOP);

  // 1. Horizontal generation axis guide lines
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

  // 2. Disconnected Island cards (Canvas mode)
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
      x: box.x + 18,
      y: box.y + 25,
    }, box.title));
    islandGroup.appendChild(svgEl("text", {
      class: "island-subtitle",
      x: box.x + 18,
      y: box.y + 42,
    }, box.subtitle));
  }
  vp.appendChild(islandGroup);

  // 3. Edges (with 90-degree orthogonal family bus lines!)
  const edgeLayer = svgEl("g", { class: "layer-edges" });

  // Identify shared children of visible horizontal couples so their lines descend from the couple midpoint
  const coupleChildSkipEdges = new Set();
  const coupleChildOrigin = {};
  const coupleHasVisibleChildren = new Set();

  const pcEdgesByChild = {};
  DATA.edges.forEach(e => {
    if (e.edge_type === "parent_child" && e.status !== "conflict" && layout.nodePos[e.source] && layout.nodePos[e.target]) {
      if (!pcEdgesByChild[e.target]) pcEdgesByChild[e.target] = [];
      pcEdgesByChild[e.target].push(e);
    }
  });

  for (const [childId, cEdges] of Object.entries(pcEdgesByChild)) {
    if (cEdges.length < 2) continue;
    for (let i = 0; i < cEdges.length; i++) {
      for (let j = i + 1; j < cEdges.length; j++) {
        const ea = cEdges[i];
        const eb = cEdges[j];
        const mid = layout.coupleMidpoints[`${ea.source}__${eb.source}`];
        if (!mid) continue;
        const primaryEdge = ea.source === mid.primaryId ? ea : eb;
        const spouseEdge = ea.source === mid.primaryId ? eb : ea;
        coupleChildSkipEdges.add(spouseEdge.id);
        coupleChildOrigin[primaryEdge.id] = {
          x: mid.x,
          y: mid.y + 11,
          primaryId: mid.primaryId,
          spouseId: mid.spouseId,
          partnerEdge: spouseEdge,
        };
        if (state.activeStatuses.has(primaryEdge.status)) {
          coupleHasVisibleChildren.add(`${mid.primaryId}__${mid.spouseId}`);
        }
      }
    }
  }

  // Group orthogonal parent_child edges by family & parent row to compute staggered horizontal family bus Y
  const familyBucketsByRow = {}; // parentRowY -> Map(famKey -> { famKey, ox, minChildY })
  const edgeFamilyMeta = {}; // edge.id -> { ox, oy, famKey, parentRowY }

  for (const e of DATA.edges) {
    if (coupleChildSkipEdges.has(e.id)) continue;
    if (e.edge_type !== "parent_child") continue;
    if (!state.activeStatuses.has(e.status)) continue;
    const p1 = layout.nodePos[e.source];
    const p2 = layout.nodePos[e.target];
    if (!p1 || !p2) continue;
    const treatSameTree = isFocusMode || !e.cross_island;
    if (!treatSameTree || (p2.y - p1.y) < 20) continue;

    const coupleOrig = coupleChildOrigin[e.id];
    const famKey = coupleOrig
      ? `couple__${coupleOrig.primaryId}__${coupleOrig.spouseId}`
      : `single__${e.source}`;
    const ox = coupleOrig ? coupleOrig.x : p1.cx;
    const oy = coupleOrig ? (coupleOrig.y + 13) : (p1.y + CARD_H);
    const parentRowY = Math.round(p1.y);

    edgeFamilyMeta[e.id] = { ox, oy, famKey, parentRowY };
    if (!familyBucketsByRow[parentRowY]) familyBucketsByRow[parentRowY] = {};
    if (!familyBucketsByRow[parentRowY][famKey]) {
      familyBucketsByRow[parentRowY][famKey] = { famKey, ox, minChildY: p2.y };
    } else {
      familyBucketsByRow[parentRowY][famKey].minChildY = Math.min(familyBucketsByRow[parentRowY][famKey].minChildY, p2.y);
    }
  }

  // Assign clean staggered busY per family on each parent row so parallel horizontal buses never overlap
  const familyBusY = {}; // `${parentRowY}::${famKey}` -> busY
  for (const [rowYStr, famMap] of Object.entries(familyBucketsByRow)) {
    const parentRowY = Number(rowYStr);
    const fams = Object.values(famMap).sort((a, b) => a.ox - b.ox);
    const count = fams.length;
    fams.forEach((f, idx) => {
      const corridorTop = parentRowY + CARD_H + 20;
      const corridorBot = Math.max(corridorTop + 8, f.minChildY - 18);
      const span = Math.min(36, corridorBot - corridorTop);
      let busY;
      if (count <= 1) {
        busY = (corridorTop + corridorBot) / 2;
      } else {
        const slot = idx % Math.min(count, 6);
        const denom = Math.max(1, Math.min(count, 6) - 1);
        busY = corridorTop + (slot / denom) * span;
      }
      familyBusY[`${parentRowY}::${f.famKey}`] = busY;
    });
  }

  for (const e of DATA.edges) {
    if (coupleChildSkipEdges.has(e.id)) continue;
    if (e.edge_type !== "spouse" && !state.activeStatuses.has(e.status)) continue;
    const p1 = layout.nodePos[e.source];
    const p2 = layout.nodePos[e.target];
    if (!p1 || !p2) continue;

    const g = svgEl("g", {
      class: "edge-group" +
        (state.selectedType === "edge" && state.selectedId === e.id ? " selected" : "") +
        (hasSearch && !state.matchedPersonIds.has(e.source) && !state.matchedPersonIds.has(e.target) ? " dimmed" : ""),
    });

    // Horizontal double marriage line with ∞ badge
    if (e.edge_type === "spouse") {
      const leftToRight = p1.cx <= p2.cx;
      const x1 = leftToRight ? p1.x + CARD_W : p1.x;
      const x2 = leftToRight ? p2.x : p2.x + CARD_W;
      const y = (p1.cy + p2.cy) / 2;
      const mx = (x1 + x2) / 2;

      g.appendChild(svgEl("path", { class: "edge-hit", d: `M ${x1} ${y} L ${x2} ${y}` }));
      g.appendChild(svgEl("line", { class: "edge-marriage", x1, y1: y - 2.4, x2, y2: y - 2.4 }));
      g.appendChild(svgEl("line", { class: "edge-marriage", x1, y1: y + 2.4, x2, y2: y + 2.4 }));

      if (coupleHasVisibleChildren.has(`${e.source}__${e.target}`) || coupleHasVisibleChildren.has(`${e.target}__${e.source}`)) {
        g.appendChild(svgEl("line", {
          class: "couple-stem",
          x1: mx,
          y1: y + 10,
          x2: mx,
          y2: y + 24,
        }));
      }

      g.appendChild(svgEl("circle", {
        class: "marriage-badge-bg",
        cx: mx,
        cy: y,
        r: 10.5,
      }));
      g.appendChild(svgEl("text", {
        class: "marriage-badge-text",
        x: mx,
        y: y + 0.5,
      }, "∞"));

      g.addEventListener("click", ev => {
        ev.stopPropagation();
        selectEdge(e.id);
      });
      edgeLayer.appendChild(g);
      continue;
    }

    let dPath = "";
    let midX = 0, midY = 0;
    const fmeta = edgeFamilyMeta[e.id];

    if (fmeta) {
      // 90-degree orthogonal connector using shared horizontal family bus line
      const { ox, oy, famKey, parentRowY } = fmeta;
      const x2 = p2.cx;
      const y2 = p2.y;
      const busY = familyBusY[`${parentRowY}::${famKey}`];
      if (Math.abs(ox - x2) < 1) {
        dPath = `M ${ox} ${oy} L ${x2} ${y2}`;
        midX = x2;
        midY = (oy + y2) / 2;
      } else {
        dPath = `M ${ox} ${oy} L ${ox} ${busY} L ${x2} ${busY} L ${x2} ${y2}`;
        midX = x2;
        midY = (busY + y2) / 2;
      }
    } else if (e.edge_type === "parent_child" && (isFocusMode || !e.cross_island)) {
      // Same-row parent->child (estimated_generation rounding): clean 90-degree side connector
      const leftToRight = p1.cx <= p2.cx;
      const x1 = leftToRight ? p1.x + CARD_W : p1.x;
      const y1 = p1.cy;
      const x2 = leftToRight ? p2.x : p2.x + CARD_W;
      const y2 = p2.cy;
      const midHoriz = (x1 + x2) / 2;
      dPath = `M ${x1} ${y1} L ${midHoriz} ${y1} L ${midHoriz} ${y2} L ${x2} ${y2}`;
      midX = midHoriz;
      midY = y1 - 14;
    } else if (e.edge_type === "identity") {
      // Cross-island identity claim arc: soar cleanly OVER intermediate cards
      const x1 = p1.cx;
      const y1 = p1.y;
      const x2 = p2.cx;
      const y2 = p2.y;
      const archY = Math.min(y1, y2) - 56;
      dPath = `M ${x1} ${y1} C ${x1} ${archY}, ${x2} ${archY}, ${x2} ${y2}`;
      midX = (x1 + x2) / 2;
      midY = archY + 12;
    } else {
      // Other cross-island conflict arc
      const leftToRight = p1.cx <= p2.cx;
      const x1 = leftToRight ? p1.x + CARD_W : p1.x;
      const y1 = p1.cy;
      const x2 = leftToRight ? p2.x : p2.x + CARD_W;
      const y2 = p2.cy;
      const bend = Math.min(110, Math.abs(x2 - x1) * 0.35 + 24);
      const lift = 24;
      const cx1 = leftToRight ? x1 + bend : x1 - bend;
      const cx2 = leftToRight ? x2 - bend : x2 + bend;
      dPath = `M ${x1} ${y1} C ${cx1} ${y1 + lift}, ${cx2} ${y2 + lift}, ${x2} ${y2}`;
      midX = (x1 + x2) / 2;
      midY = (y1 + y2) / 2 + lift * 0.72;
    }

    const markerAttr = e.edge_type === "parent_child"
      ? { "marker-end": `url(#arrow-${e.status})` }
      : {};

    g.appendChild(svgEl("path", { class: "edge-hit", d: dPath }));
    g.appendChild(svgEl("path", {
      class: `edge-path edge-${e.status}`,
      d: dPath,
      ...markerAttr,
    }));

    if (e.status === "conflict") {
      const lbl = e.edge_type === "identity" ? "⚠ Identiteitsconflict" : "⚠ Conflict";
      const bw = lbl.length * 6.3 + 16;
      const bg = svgEl("g", { class: "edge-badge-group" });
      bg.appendChild(svgEl("rect", {
        class: "edge-badge-bg",
        x: midX - bw / 2,
        y: midY - 10,
        width: bw,
        height: 20,
      }));
      bg.appendChild(svgEl("text", {
        class: "edge-badge-text",
        x: midX,
        y: midY,
      }, lbl));
      g.appendChild(bg);
    } else if (e.status === "hypothesis") {
      const lbl = "? Hypothese";
      const bw = 74;
      const bg = svgEl("g", { class: "edge-badge-group" });
      bg.appendChild(svgEl("rect", {
        class: "edge-badge-hyp-bg",
        x: midX - bw / 2,
        y: midY - 9,
        width: bw,
        height: 18,
      }));
      bg.appendChild(svgEl("text", {
        class: "edge-badge-hyp-text",
        x: midX,
        y: midY,
      }, lbl));
      g.appendChild(bg);
    }

    g.addEventListener("click", ev => {
      ev.stopPropagation();
      selectEdge(e.id);
    });
    edgeLayer.appendChild(g);
  }
  vp.appendChild(edgeLayer);

  // 4. Person nodes
  const nodeLayer = svgEl("g", { class: "layer-nodes" });
  const islandAccentMap = {};
  DATA.islands.forEach(i => { islandAccentMap[i.id] = i.accent; });

  for (const [pid, pos] of Object.entries(layout.nodePos)) {
    const p = DATA.persons[pid];
    const isAnchor = pid === "reinhard_springorum_1593";
    const isFocusCenter = isFocusMode && pid === layout.focusId;
    const isSpouse = Boolean(p.is_spouse_node);
    const isSelected = state.selectedType === "person" && state.selectedId === pid;
    const isMatch = hasSearch && state.matchedPersonIds.has(pid);
    const isDimmed = hasSearch && !isMatch;
    const isUnlinked = !isSpouse && p.gen_is_estimated && (nonConflictParentsByChild[pid] || []).length === 0 && (childrenByParent[pid] || []).length === 0;
    const statusColor = (STATUS_META[p.evidence_status] || STATUS_META.secondary_only).color;

    const classes = ["node-group"];
    if (isAnchor) classes.push("anchor");
    if (isFocusCenter) classes.push("focus-center");
    if (isSpouse) classes.push("spouse-node");
    if (isSelected) classes.push("selected");
    if (isMatch) classes.push("match");
    if (isDimmed) classes.push("dimmed");
    if (isUnlinked) classes.push("unlinked");

    const g = svgEl("g", {
      class: classes.join(" "),
      transform: `translate(${pos.x}, ${pos.y})`,
    });

    // Native tooltip with full summary (especially handy in semantic zoom overview)
    const statusText = (STATUS_META[p.evidence_status] || {}).label || p.evidence_status;
    g.appendChild(svgEl("title", {}, `${p.full_name || p.display_name}\n${p.date_summary} · ${p.gen_label}\nBewijsniveau: ${statusText}`));

    g.appendChild(svgEl("rect", {
      class: "node-card",
      width: CARD_W,
      height: CARD_H,
    }));

    // Left accent bar: lavender for married-in spouses vs. island accent for lineage members
    g.appendChild(svgEl("rect", {
      x: 0,
      y: 0,
      width: isSpouse ? 4 : 6,
      height: CARD_H,
      rx: 2,
      fill: isSpouse ? "#c084fc" : (islandAccentMap[p.island] || "#64748b"),
    }));

    // Full-width colored evidence status strip shown at semantic zoom (< 45%)
    g.appendChild(svgEl("rect", {
      class: "node-status-strip",
      x: 0,
      y: CARD_H - 12,
      width: CARD_W,
      height: 12,
      rx: 3,
      fill: statusColor,
    }));

    // Normal detail content (hidden when zoomed out < 45%)
    const detailG = svgEl("g", { class: "node-detail-group" });
    const nameLines = wrapCardName(p.display_name, 29);
    const rawDates = p.date_summary || "";
    const dateLines = (rawDates.includes(" – ") && rawDates.length > 28)
      ? rawDates.split(" – ")
      : [rawDates];

    if (nameLines.length === 1 && dateLines.length === 1) {
      detailG.appendChild(svgEl("text", { class: "node-name", x: 15, y: 26 }, nameLines[0]));
      detailG.appendChild(svgEl("text", { class: "node-dates", x: 15, y: 50 }, dateLines[0]));
      detailG.appendChild(svgEl("text", { class: "node-gen", x: 15, y: 80 }, p.gen_label));
    } else if (nameLines.length === 1 && dateLines.length > 1) {
      detailG.appendChild(svgEl("text", { class: "node-name", x: 15, y: 23 }, nameLines[0]));
      detailG.appendChild(svgEl("text", { class: "node-dates", x: 15, y: 44 }, dateLines[0]));
      detailG.appendChild(svgEl("text", { class: "node-dates", x: 15, y: 59 }, dateLines[1]));
      detailG.appendChild(svgEl("text", { class: "node-gen", x: 15, y: 83 }, p.gen_label));
    } else if (nameLines.length > 1 && dateLines.length === 1) {
      detailG.appendChild(svgEl("text", { class: "node-name", x: 15, y: 21 }, nameLines[0]));
      const secondIsParen = nameLines[1].startsWith("(");
      detailG.appendChild(svgEl("text", { class: secondIsParen ? "node-name-sub" : "node-name", x: 15, y: 36 }, nameLines[1]));
      detailG.appendChild(svgEl("text", { class: "node-dates", x: 15, y: 58 }, dateLines[0]));
      detailG.appendChild(svgEl("text", { class: "node-gen", x: 15, y: 83 }, p.gen_label));
    } else {
      detailG.appendChild(svgEl("text", { class: "node-name", x: 15, y: 19 }, nameLines[0]));
      const secondIsParen = nameLines[1].startsWith("(");
      detailG.appendChild(svgEl("text", { class: secondIsParen ? "node-name-sub" : "node-name", x: 15, y: 33 }, nameLines[1]));
      detailG.appendChild(svgEl("text", { class: "node-dates", x: 15, y: 51 }, dateLines[0]));
      detailG.appendChild(svgEl("text", { class: "node-dates", x: 15, y: 65 }, dateLines[1]));
      detailG.appendChild(svgEl("text", { class: "node-gen", x: 15, y: 85 }, p.gen_label));
    }

    // Small evidence status dot bottom-right (or before spouse pill)
    detailG.appendChild(svgEl("circle", {
      cx: isSpouse ? 12 : (CARD_W - 14),
      cy: isSpouse ? (CARD_H - 8) : (CARD_H - 14),
      r: 4,
      fill: statusColor,
      opacity: 0.9,
    }));

    if (isSpouse) {
      const roleLbl = p.spouse_role_label || "Partner";
      const pw = roleLbl.length * 6.0 + 14;
      detailG.appendChild(svgEl("rect", {
        class: "spouse-pill-bg",
        x: CARD_W - pw - 8,
        y: CARD_H - 23,
        width: pw,
        height: 16,
      }));
      detailG.appendChild(svgEl("text", {
        class: "spouse-pill-text",
        x: CARD_W - pw / 2 - 8,
        y: CARD_H - 15,
      }, roleLbl));
    }
    g.appendChild(detailG);

    // Semantic zoom overview content: bold readable name only (shown < 45%)
    const overviewG = svgEl("g", { class: "node-overview-group" });
    const ovLines = wrapCardName(p.display_name, 20);
    if (ovLines.length === 1) {
      overviewG.appendChild(svgEl("text", {
        class: "node-overview-name",
        x: CARD_W / 2,
        y: 43,
      }, ovLines[0]));
    } else {
      overviewG.appendChild(svgEl("text", {
        class: "node-overview-name",
        x: CARD_W / 2,
        y: 31,
      }, ovLines[0]));
      overviewG.appendChild(svgEl("text", {
        class: "node-overview-name",
        x: CARD_W / 2,
        y: 53,
      }, truncate(ovLines[1], 21)));
    }
    g.appendChild(overviewG);

    // Conflict indicator badge on top-right of card
    if (p.has_conflict) {
      g.appendChild(svgEl("circle", {
        class: "node-conflict-dot",
        cx: CARD_W - 14,
        cy: 14,
        r: 8,
      }));
      g.appendChild(svgEl("text", {
        class: "node-conflict-txt",
        x: CARD_W - 14,
        y: 17.5,
      }, "!"));
    }

    // Focus mode hints: clearly show hidden children (down) and hidden parents (up) outside the 2-gen window
    if (isFocusMode && !isSpouse) {
      const attachedSpouseId = (allSpousesOf[pid] || []).find(spId => layout.coupleMidpoints[`${pid}__${spId}`]);
      const cMid = attachedSpouseId ? layout.coupleMidpoints[`${pid}__${attachedSpouseId}`] : null;

      // Collect hidden children of pid (and of attached visible spouse) not currently visible in Focus view
      const childSet = new Set(allChildrenByParent[pid] || []);
      if (attachedSpouseId) {
        (allChildrenByParent[attachedSpouseId] || []).forEach(cid => childSet.add(cid));
      }
      const hiddenKids = [...childSet].filter(cid => !layout.nodePos[cid]);
      if (hiddenKids.length > 0) {
        const lbl = `▾ ${hiddenKids.length} ${hiddenKids.length === 1 ? "kind" : "kinderen"}`;
        const pw = Math.max(76, lbl.length * 6.5 + 16);
        const btnTx = cMid ? (cMid.x - pos.x) : (CARD_W / 2);
        const btnTy = cMid ? (CARD_H + 8) : (CARD_H + 6);
        const hintG = svgEl("g", {
          class: "expand-hint-btn",
          transform: `translate(${btnTx}, ${btnTy})`,
        });
        hintG.appendChild(svgEl("title", {}, `${hiddenKids.length} verborgen ${hiddenKids.length === 1 ? "kind" : "kinderen"} — klik om op ${p.display_name} te focussen`));
        hintG.appendChild(svgEl("rect", {
          class: "expand-hint-bg",
          x: -pw / 2,
          y: -10.5,
          width: pw,
          height: 21,
          rx: 10.5,
        }));
        hintG.appendChild(svgEl("text", {
          class: "expand-hint-text",
          x: 0,
          y: 0.5,
        }, lbl));
        hintG.addEventListener("click", ev => {
          ev.stopPropagation();
          setFocusPerson(pid, true);
          selectPerson(pid, true);
        });
        g.appendChild(hintG);
      }

      // Collect hidden parents of pid not currently visible in Focus view
      const hiddenPars = (allParentsByChild[pid] || []).filter(parId => !layout.nodePos[parId]);
      if (hiddenPars.length > 0) {
        const lbl = `▴ ${hiddenPars.length === 1 ? "1 ouder" : hiddenPars.length + " ouders"}`;
        const pw = Math.max(70, lbl.length * 6.4 + 14);
        const upG = svgEl("g", {
          class: "expand-hint-btn",
          transform: `translate(${CARD_W / 2}, -6)`,
        });
        upG.appendChild(svgEl("title", {}, `${hiddenPars.length} verborgen ${hiddenPars.length === 1 ? "ouder" : "ouders"} — klik om op ${p.display_name} te focussen`));
        upG.appendChild(svgEl("rect", {
          class: "expand-up-bg",
          x: -pw / 2,
          y: -10,
          width: pw,
          height: 20,
          rx: 10,
        }));
        upG.appendChild(svgEl("text", {
          class: "expand-up-text",
          x: 0,
          y: 0.5,
        }, lbl));
        upG.addEventListener("click", ev => {
          ev.stopPropagation();
          setFocusPerson(pid, true);
          selectPerson(pid, true);
        });
        g.appendChild(upG);
      }
    }

    // Collapse / expand toggle (Canvas mode only)
    const directChildren = (!isFocusMode && !isSpouse) ? (childrenByParent[pid] || []) : [];
    if (directChildren.length > 0) {
      const isCol = state.collapsed.has(pid);
      const hiddenDescCount = isCol ? [...getDescendants(pid)].filter(id => !(DATA.persons[id] && DATA.persons[id].is_spouse_node)).length : 0;

      const attachedSpouseId = (spousesByPrimary[pid] || []).find(spId => layout.coupleMidpoints[`${pid}__${spId}`]);
      const cMid = attachedSpouseId ? layout.coupleMidpoints[`${pid}__${attachedSpouseId}`] : null;
      const btnTx = cMid ? (cMid.x - pos.x) : (CARD_W / 2);
      const btnTy = cMid ? (CARD_H / 2 + 26) : (CARD_H + 4);

      if (isCol) {
        const lbl = directChildren.length === hiddenDescCount
          ? `▾ ${directChildren.length} ${directChildren.length === 1 ? "kind" : "kinderen"}`
          : `▾ ${directChildren.length} kind. (+${hiddenDescCount})`;
        const pw = Math.max(82, lbl.length * 6.4 + 16);
        const btnG = svgEl("g", {
          class: "expand-hint-btn",
          transform: `translate(${btnTx}, ${btnTy})`,
        });
        btnG.appendChild(svgEl("title", {}, `${directChildren.length} directe kinderen (${hiddenDescCount} nakomelingen in totaal) — klik om uit te klappen`));
        btnG.appendChild(svgEl("rect", {
          class: "expand-hint-bg",
          x: -pw / 2,
          y: -11,
          width: pw,
          height: 22,
          rx: 11,
        }));
        btnG.appendChild(svgEl("text", {
          class: "expand-hint-text",
          x: 0,
          y: 0.5,
        }, lbl));
        btnG.addEventListener("click", ev => {
          ev.stopPropagation();
          state.collapsed.delete(pid);
          renderCanvasView();
        });
        g.appendChild(btnG);
      } else {
        const btnG = svgEl("g", {
          class: "collapse-btn",
          transform: `translate(${btnTx}, ${cMid ? (CARD_H / 2 + 24) : CARD_H})`,
        });
        btnG.appendChild(svgEl("title", {}, `Klap ${directChildren.length} ${directChildren.length === 1 ? "kind" : "kinderen"} in`));
        btnG.appendChild(svgEl("circle", {
          class: "collapse-circle",
          cx: 0,
          cy: 0,
          r: 10,
        }));
        btnG.appendChild(svgEl("text", {
          class: "collapse-text",
          x: 0,
          y: 0,
        }, "−"));
        btnG.addEventListener("click", ev => {
          ev.stopPropagation();
          state.collapsed.add(pid);
          renderCanvasView();
        });
        g.appendChild(btnG);
      }
    }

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

  applyTransform();
}

// List / Indented Tree View
function renderListView() {
  const inner = document.getElementById("list-inner");
  if (!inner) return;
  inner.innerHTML = "";

  const hasSearch = state.searchQuery.trim().length > 0;

  // Auto-expand ancestor paths of search matches so matches are always immediately visible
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

    // Roots in this island: lineage persons with no non-conflict parent inside the same island
    const roots = members.filter(m => {
      if (m.is_spouse_node && m.partner_of && memberSet.has(m.partner_of)) return false;
      const inIslandPars = (nonConflictParentsByChild[m.id] || []).filter(par => memberSet.has(par));
      return inIslandPars.length === 0;
    });
    roots.sort((a, b) => {
      if (a.id === "reinhard_springorum_1593") return -1;
      if (b.id === "reinhard_springorum_1593") return 1;
      if (a.gen_row !== b.gen_row) return a.gen_row - b.gen_row;
      return comparePersonsChrono(a, b);
    });

    const card = document.createElement("section");
    card.className = "list-island";
    card.id = `list-island-${isl.id}`;

    const head = document.createElement("div");
    head.className = "list-island-head";
    head.style.background = isl.bg;
    head.style.borderLeft = `5px solid ${isl.accent}`;
    head.innerHTML = `
      <span style="font-size:13px;font-weight:800;color:${isl.accent};">${isIslandCollapsed ? "▸" : "▾"}</span>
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

      // Direct children inside this island (chronologically sorted)
      const kids = (childrenByParent[pid] || []).filter(cid => memberSet.has(cid) && !renderedInIsland.has(cid));
      const hasKids = kids.length > 0;
      const isCol = hasKids && state.listCollapsed.has(pid) && !forceOpen.has(pid);

      // Spouses of this person
      const spouseIds = (spousesByPrimary[pid] || []).filter(sid => memberSet.has(sid));
      const spouseMatch = hasSearch && spouseIds.some(sid => state.matchedPersonIds.has(sid));
      const selfMatch = hasSearch && (state.matchedPersonIds.has(pid) || spouseMatch);

      // Determine evidence status badges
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
      nameEl.innerHTML = (pid === "reinhard_springorum_1593" ? `<span class="tree-anchor-star">★ </span>` : "") + escapeHtml(p.display_name);
      row.appendChild(nameEl);

      const datesEl = document.createElement("span");
      datesEl.className = "tree-dates";
      datesEl.textContent = p.date_summary;
      row.appendChild(datesEl);

      const genEl = document.createElement("span");
      genEl.className = "tree-gen";
      genEl.textContent = p.gen_label;
      row.appendChild(genEl);

      if (hasKids) {
        const kidsBtn = document.createElement("button");
        kidsBtn.className = "tree-kids-pill";
        kidsBtn.title = isCol ? "Klik om kinderen uit te klappen" : "Klik om kinderen in te klappen";
        kidsBtn.textContent = `${isCol ? "▸" : "▾"} ${kids.length} ${kids.length === 1 ? "kind" : "kinderen"}`;
        kidsBtn.addEventListener("click", ev => {
          ev.stopPropagation();
          if (state.listCollapsed.has(pid)) state.listCollapsed.delete(pid);
          else state.listCollapsed.add(pid);
          renderListView();
        });
        row.appendChild(kidsBtn);
      }

      // Inline spouse chips
      spouseIds.forEach(sid => {
        const sp = DATA.persons[sid];
        if (!sp) return;
        const chip = document.createElement("button");
        chip.className = "tree-spouse-chip";
        chip.title = `Bekijk partner ${sp.display_name} in zijpaneel`;
        chip.textContent = `∞ ${sp.display_name}`;
        chip.addEventListener("click", ev => {
          ev.stopPropagation();
          selectPerson(sid, false);
        });
        row.appendChild(chip);
      });

      // Right side: colored evidence badges + Focus jump button
      const badgeWrap = document.createElement("span");
      badgeWrap.className = "tree-badges";
      const vitMeta = STATUS_META[p.vital_evidence_status] || STATUS_META.secondary_only;
      badgeWrap.innerHTML = `<span class="badge badge-${escapeHtml(p.vital_evidence_status)}">${escapeHtml(vitMeta.short)}</span>` +
        (p.has_conflict ? `<span class="badge badge-conflict">conflict</span>` : "");

      const focBtn = document.createElement("button");
      focBtn.className = "tree-focus-btn";
      focBtn.title = "Open in Focus-weergave (2 gen. omhoog/omlaag)";
      focBtn.textContent = "🎯 Focus";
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

    // Any remaining unrendered non-spouse nodes (e.g. cycles/disconnected)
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

function escapeHtml(s) {
  return String(s ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function statusBadge(status) {
  const m = STATUS_META[status] || { label: status || "onbekend" };
  return `<span class="badge badge-${escapeHtml(status)}">${escapeHtml(m.label)}</span>`;
}

function renderSourceList(sourceRefs) {
  if (!sourceRefs || !sourceRefs.length) {
    return `<div style="font-size:12px;color:#94a3b8;font-style:italic;">Geen bronverwijzingen opgegeven.</div>`;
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
        ${ref.location ? `<div class="source-loc">Verwijzing: ${escapeHtml(ref.location)}</div>` : ""}
        ${src.local_path ? `<div class="source-path">Bestand: ${escapeHtml(src.local_path)}</div>` : ""}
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
          return `<div><strong>${escapeHtml(ev.source_id)}</strong>${ev.location ? ` — ${escapeHtml(ev.location)}` : ""}${src.local_path ? `<br><span style="font-family:var(--font-mono);font-size:9.5px;color:#64748b;">${escapeHtml(src.local_path)}</span>` : ""}</div>`;
        }).join("")}
      </div>
    </div>
  `).join("");

  return `
    <div class="claim-card ${escapeHtml(cl.status)}">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
        <span style="font-family:var(--font-mono);font-size:11px;font-weight:700;">${escapeHtml(cl.id)}</span>
        <div style="display:flex;gap:6px;align-items:center;">
          ${bItem ? `<span class="badge" style="background:#e2e8f0;color:#334155;">${escapeHtml(bItem.id)} (${escapeHtml(bItem.priority)})</span>` : ""}
          ${statusBadge(cl.status)}
        </div>
      </div>
      <div class="claim-statement">${escapeHtml(cl.statement)}</div>
      ${positionsHtml ? `<div class="positions-grid">${positionsHtml}</div>` : ""}
      ${cl.resolution_criteria ? `<div class="resolution-box"><strong>Oplossingscriterium:</strong> ${escapeHtml(cl.resolution_criteria)}</div>` : ""}
    </div>
  `;
}

function selectPerson(pid, skipRender = false) {
  state.selectedType = "person";
  state.selectedId = pid;
  if (!skipRender) renderActiveView();

  const p = DATA.persons[pid];
  if (!p) return;

  document.getElementById("sidebar-title").textContent = p.full_name || p.display_name;
  document.getElementById("sidebar-subtitle").textContent = `${p.id} · ${p.branch}`;

  // 1. Vital events 2x2 grid (strictly separated)
  const vitalDefs = [
    ["birth", "Geboorte (birth)"],
    ["baptism", "Doop (baptism)"],
    ["death", "Overlijden (death)"],
    ["burial", "Begrafenis (burial)"],
  ];
  const vitalsHtml = vitalDefs.map(([key, label]) => {
    const eid = (p.vital_events || {})[key];
    const ev = eid ? DATA.events[eid] : null;
    if (!ev) {
      return `
        <div class="vital-card">
          <div class="vital-label"><span>${label}</span></div>
          <div class="vital-empty">Niet vastgesteld / onbekend</div>
        </div>
      `;
    }
    const d = ev.date || {};
    const dateStr = d.value
      ? (d.precision === "between" && d.date_end ? `${d.value}–${d.date_end}` : `${({circa:"ca. ",before:"vóór ",after:"na "}[d.precision]||"")}${d.value}`)
      : "onbekend";
    const srcShort = (ev.sources || []).map(s => `${s.source_id}${s.location ? ` (${s.location})` : ""}`).join("; ");
    return `
      <div class="vital-card known">
        <div class="vital-label">
          <span>${label}</span>
          ${statusBadge(ev.status)}
        </div>
        <div class="vital-date">${escapeHtml(dateStr)}</div>
        ${ev.place ? `<div class="vital-place">${escapeHtml(ev.place)}</div>` : ""}
        ${d.raw_text ? `<div class="vital-raw">“${escapeHtml(d.raw_text)}”</div>` : ""}
        ${srcShort ? `<div style="margin-top:4px;font-size:10px;font-family:var(--font-mono);color:#475569;">${escapeHtml(srcShort)}</div>` : ""}
      </div>
    `;
  }).join("");

  // 2. Generation box
  let genHtml = "";
  if (p.generation !== null && p.generation !== undefined) {
    genHtml = `
      <div class="gen-box ${p.generation === 0 ? "anchor" : ""}">
        <strong>Vaste generatie: ${p.generation}</strong>
        ${p.generation === 0
          ? " — <strong>Referentie-anker</strong> van het hele Springorum-project."
          : " (gedocumenteerde ouderlijn t.o.v. Reinhard Springorum = 0)."}
      </div>
    `;
  } else if (p.estimated_generation) {
    const eg = p.estimated_generation;
    genHtml = `
      <div class="gen-box">
        <strong>Geschatte generatie: ${eg.value} (± ${eg.margin})</strong> t.o.v.
        <span style="font-family:var(--font-mono);">${escapeHtml(eg.reference)}</span> (0)
        <div style="margin-top:4px;color:#475569;"><strong>Motivering:</strong> ${escapeHtml(eg.basis)}</div>
      </div>
    `;
  }

  // 3. Relations (parents, children, spouses)
  const parentsHtml = (p.parents || []).map(par => {
    const parObj = DATA.persons[par.person_id];
    const lbl = parObj ? parObj.display_name : par.person_id;
    return `
      <div style="margin-bottom:5px;display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
        <span style="font-size:11.5px;color:#64748b;min-width:52px;">${par.role === "father" ? "Vader" : "Moeder"}:</span>
        <button class="person-link" data-jump="${escapeHtml(par.person_id)}">${escapeHtml(lbl)}</button>
        ${statusBadge(par.status)}
      </div>
    `;
  }).join("");

  const childrenEdges = DATA.edges
    .filter(e => e.edge_type === "parent_child" && e.source === pid)
    .sort((a, b) => comparePersonsChrono(DATA.persons[a.target], DATA.persons[b.target]));
  const childrenHtml = childrenEdges.map(e => {
    const ch = DATA.persons[e.target];
    return `
      <div style="margin-bottom:5px;display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
        <span style="font-size:11.5px;color:#64748b;min-width:52px;">Kind:</span>
        <button class="person-link" data-jump="${escapeHtml(e.target)}">${escapeHtml(ch ? ch.display_name : e.target)}</button>
        ${ch && ch.date_summary ? `<span style="font-size:11px;color:#64748b;">(${escapeHtml(ch.date_summary)})</span>` : ""}
        ${statusBadge(e.status)}
      </div>
    `;
  }).join("");

  const spousesHtml = (p.spouses || []).map(sp => `
    <div style="margin-bottom:5px;display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
      <span style="font-size:11.5px;color:#64748b;min-width:52px;">Partner:</span>
      ${sp.person_id
        ? `<button class="person-link" data-jump="${escapeHtml(sp.person_id)}">${escapeHtml(sp.name || sp.person_id)}</button>`
        : `<span style="font-size:12.5px;font-weight:600;">${escapeHtml(sp.name)}</span>`}
      ${statusBadge(sp.status)}
    </div>
  `).join("");

  // 4. Other events
  const otherEventsHtml = (p.other_event_ids || []).map(eid => {
    const ev = DATA.events[eid];
    if (!ev) return "";
    const d = ev.date || {};
    const dStr = d.value ? (d.precision === "between" && d.date_end ? `${d.value}–${d.date_end}` : d.value) : "?";
    return `
      <div class="source-item">
        <div class="source-head">
          <span style="font-weight:700;font-size:12px;">${escapeHtml(dStr)} · ${escapeHtml(ev.event_type)}</span>
          ${statusBadge(ev.status)}
        </div>
        ${ev.place ? `<div class="vital-place">${escapeHtml(ev.place)}</div>` : ""}
        ${ev.notes ? `<div style="margin-top:4px;font-size:11.5px;color:#475569;">${escapeHtml(ev.notes)}</div>` : ""}
      </div>
    `;
  }).join("");

  // 5. Claims
  const claimsHtml = (p.claim_ids || []).map(renderClaimCard).join("");

  // 6. Variants
  const variants = (p.names && p.names.variants) || [];

  const body = document.getElementById("sidebar-body");
  body.innerHTML = `
    <div class="section" style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-bottom:14px;">
      <button class="btn" id="sidebar-set-focus" style="border-color:#93c5fd;background:#eff6ff;color:#1d4ed8;font-weight:600;">🎯 Open in Focus-weergave</button>
      <button class="btn" id="sidebar-show-canvas" style="font-weight:500;">🗺️ Toon op volledige kaart</button>
      ${p.living ? `<span class="badge" style="background:#fef3c7;color:#92400e;">🔒 Levend (privé)</span>` : ""}
    </div>

    ${variants.length ? `<div class="section"><div class="section-title">Naamvarianten</div><div style="font-size:12.5px;color:#334155;">${variants.map(escapeHtml).join(" · ")}</div></div>` : ""}

    <div class="section">
      <div class="section-title">Generatie t.o.v. Reinhard (0)</div>
      ${genHtml}
    </div>

    <div class="section">
      <div class="section-title">Levensgebeurtenissen (strikt gescheiden)</div>
      <div class="vitals-grid">${vitalsHtml}</div>
    </div>

    ${(parentsHtml || spousesHtml || childrenHtml) ? `
      <div class="section">
        <div class="section-title">Familierelaties</div>
        ${parentsHtml}${spousesHtml}${childrenHtml}
      </div>
    ` : ""}

    ${claimsHtml ? `
      <div class="section">
        <div class="section-title">Gekoppelde claims &amp; conflicten (${p.claim_ids.length})</div>
        ${claimsHtml}
      </div>
    ` : ""}

    ${otherEventsHtml ? `
      <div class="section">
        <div class="section-title">Overige gebeurtenissen &amp; vermeldingen</div>
        ${otherEventsHtml}
      </div>
    ` : ""}

    ${p.notes ? `
      <div class="section">
        <div class="section-title">Notities</div>
        <div class="notes-box">${escapeHtml(p.notes)}</div>
      </div>
    ` : ""}

    <div class="section">
      <div class="section-title">Bronverwijzingen (${(p.sources || []).length})</div>
      ${renderSourceList(p.sources)}
    </div>
  `;

  const focusBtn = document.getElementById("sidebar-set-focus");
  if (focusBtn) {
    focusBtn.addEventListener("click", () => {
      setFocusPerson(pid, true);
      selectPerson(pid, true);
    });
  }
  const canvasBtn = document.getElementById("sidebar-show-canvas");
  if (canvasBtn) {
    canvasBtn.addEventListener("click", () => {
      setViewMode("canvas", true);
      focusPerson(pid);
    });
  }

  body.querySelectorAll("[data-jump]").forEach(btn => {
    btn.addEventListener("click", () => focusPerson(btn.getAttribute("data-jump")));
  });

  document.getElementById("sidebar").classList.add("open");
}

function selectEdge(edgeId) {
  state.selectedType = "edge";
  state.selectedId = edgeId;
  renderGraph();

  const e = DATA.edges.find(x => x.id === edgeId);
  if (!e) return;

  const p1 = DATA.persons[e.source];
  const p2 = DATA.persons[e.target];

  // Check if this parent_child edge also has a paired co-parent (shared couple child)
  const coParentEdges = e.edge_type === "parent_child"
    ? DATA.edges.filter(x => x.edge_type === "parent_child" && x.target === e.target && x.source !== e.source && spouseEdgeByPair[`${e.source}__${x.source}`])
    : [];
  const coParent = coParentEdges.length ? DATA.persons[coParentEdges[0].source] : null;

  const typeLabel = e.edge_type === "spouse"
    ? "Huwelijk / Partnerrelatie (∞)"
    : e.edge_type === "parent_child"
      ? (coParent ? "Ouderpaar → Kind" : (e.role === "father" ? "Vader → Kind" : e.role === "mother" ? "Moeder → Kind" : "Ouder → Kind"))
      : "Identiteits- / bronconflict";

  document.getElementById("sidebar-title").textContent = typeLabel;
  document.getElementById("sidebar-subtitle").textContent = coParent
    ? `${e.source} ∞ ${coParent.id} → ${e.target}`
    : `${e.source} ${e.edge_type === "spouse" ? "∞" : "↔"} ${e.target}`;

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
    <div class="section">
      <div class="section-title">Status van deze verbinding</div>
      <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
        ${statusBadge(e.status)}
        ${e.edge_type === "spouse" ? `<span class="badge" style="background:#f3e8ff;color:#6b21a8;">∞ Huwelijk / Partner</span>` : ""}
        ${e.cross_island ? `<span class="badge" style="background:#f1f5f9;color:#334155;">Verbinding tussen eilanden</span>` : ""}
      </div>
    </div>

    <div class="section">
      <div class="section-title">Verbonden personen</div>
      <div>
        <button class="person-link" data-jump="${escapeHtml(e.source)}">${escapeHtml(p1 ? p1.display_name : e.source)}</button>
        ${coParent ? `<span style="color:#7c3aed;font-weight:700;margin:0 4px;">∞</span><button class="person-link" data-jump="${escapeHtml(coParent.id)}">${escapeHtml(coParent.display_name)}</button>` : ""}
        <span style="color:#64748b;margin:0 4px;">${e.edge_type === "parent_child" ? "→" : e.edge_type === "spouse" ? "∞" : "↔"}</span>
        <button class="person-link" data-jump="${escapeHtml(e.target)}">${escapeHtml(p2 ? p2.display_name : e.target)}</button>
      </div>
    </div>

    ${e.claim_id ? `
      <div class="section">
        <div class="section-title">Gekoppelde claim &amp; concurrerende posities</div>
        ${renderClaimCard(e.claim_id)}
      </div>
    ` : ""}

    <div class="section">
      <div class="section-title">Bronverwijzingen bij deze relatie</div>
      ${renderSourceList(mergedEdgeSources)}
    </div>
  `;

  const focusBtn = document.getElementById("sidebar-set-focus");
  if (focusBtn) {
    focusBtn.addEventListener("click", () => {
      setFocusPerson(pid, true);
      selectPerson(pid, true);
    });
  }
  const canvasBtn = document.getElementById("sidebar-show-canvas");
  if (canvasBtn) {
    canvasBtn.addEventListener("click", () => {
      setViewMode("canvas", true);
      focusPerson(pid);
    });
  }

  body.querySelectorAll("[data-jump]").forEach(btn => {
    btn.addEventListener("click", () => focusPerson(btn.getAttribute("data-jump")));
  });

  document.getElementById("sidebar").classList.add("open");
}

function closeSidebar() {
  document.getElementById("sidebar").classList.remove("open");
  state.selectedType = null;
  state.selectedId = null;
  renderGraph();
}

// Pan & Zoom interactions
function initPanZoom() {
  const container = document.getElementById("canvas-container");
  let dragging = false;
  let dragged = false;
  let startX = 0, startY = 0;
  let origX = 0, origY = 0;

  container.addEventListener("mousedown", ev => {
    if (ev.button !== 0) return;
    if (ev.target.closest(".focus-bar")) return;
    dragging = true;
    dragged = false;
    startX = ev.clientX;
    startY = ev.clientY;
    origX = state.transform.x;
    origY = state.transform.y;
    container.classList.add("dragging");
  });

  window.addEventListener("mousemove", ev => {
    if (!dragging) return;
    const dx = ev.clientX - startX;
    const dy = ev.clientY - startY;
    if (Math.abs(dx) > 4 || Math.abs(dy) > 4) dragged = true;
    state.transform.x = origX + dx;
    state.transform.y = origY + dy;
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

  container.addEventListener("click", ev => {
    if (dragged) { dragged = false; return; }
    if (ev.target.closest(".focus-bar")) return;
    closeSidebar();
  });

  // Touch pan support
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

// Search interactions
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
      renderGraph();
      return;
    }

    const matches = Object.values(DATA.persons).filter(p => p.search_text.includes(q));
    matches.forEach(m => state.matchedPersonIds.add(m.id));
    renderGraph();

    if (!matches.length) {
      resultsEl.innerHTML = `<div class="search-item"><span class="search-item-meta">Geen resultaten voor “${escapeHtml(input.value)}”</span></div>`;
    } else {
      resultsEl.innerHTML = matches.map(m => `
        <div class="search-item" data-pid="${escapeHtml(m.id)}">
          <div>
            <div class="search-item-name">${escapeHtml(m.display_name)}</div>
            <div class="search-item-meta">${escapeHtml(m.date_summary)} · ${escapeHtml(m.gen_label)}</div>
          </div>
          ${m.has_conflict ? `<span class="badge badge-conflict">Conflict</span>` : ""}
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

function initControls() {
  document.getElementById("sidebar-close").addEventListener("click", closeSidebar);

  // Mode tab switches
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

  document.getElementById("btn-fit").addEventListener("click", () => fitToView(1.05, 0.18));
  document.getElementById("btn-zoom-in").addEventListener("click", () => {
    state.transform.k = Math.min(2.4, state.transform.k * 1.2);
    applyTransform();
  });
  document.getElementById("btn-zoom-out").addEventListener("click", () => {
    state.transform.k = Math.max(0.18, state.transform.k * 0.82);
    applyTransform();
  });
  document.getElementById("btn-expand-all").addEventListener("click", () => {
    if (state.viewMode === "list") {
      state.listCollapsed.clear();
      state.listCollapsedIslands.clear();
      renderListView();
    } else {
      state.collapsed.clear();
      renderCanvasView();
    }
  });
  document.getElementById("btn-collapse-all").addEventListener("click", () => {
    if (state.viewMode === "list") {
      Object.keys(DATA.persons).forEach(pid => {
        if ((childrenByParent[pid] || []).length > 0 && (nonConflictParentsByChild[pid] || []).length > 0) {
          state.listCollapsed.add(pid);
        }
      });
      renderListView();
    } else {
      // Collapse sub-branches from gen >= 4 on Canvas for crisp overview
      state.collapsed.clear();
      Object.values(DATA.persons).forEach(p => {
        if (!p.is_spouse_node && (childrenByParent[p.id] || []).length > 0 && (nonConflictParentsByChild[p.id] || []).length === 0) {
          state.collapsed.add(p.id);
        }
      });
      renderCanvasView();
    }
  });
}

function init() {
  const nPersons = Object.keys(DATA.persons).length;
  const nSources = Object.keys(DATA.sources).length;
  const nConflicts = Object.values(DATA.claims).filter(c => c.status === "conflict").length;
  const privTag = DATA.privacy_mode === "private_local"
    ? " · 🔒 Privé-build (incl. levende personen)"
    : (DATA.privacy_mode === "public_anonymized" ? " · Privé geanonimiseerd" : "");
  document.getElementById("meta-summary").textContent =
    `${nPersons} personen · ${DATA.islands.length} eilanden · ${nSources} bronnen · ${nConflicts} open conflicten · gegenereerd ${DATA.generated_at}${privTag}`;

  renderLegend();
  renderIslandNav();
  initDefaultCanvasCollapse();
  state.canvasInitialized = true;
  initPanZoom();
  initSearch();
  initControls();
  setViewMode("focus", false);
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
