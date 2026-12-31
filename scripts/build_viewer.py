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
        "subtitle": "Geen bewezen directe ouderlijn naar Reinhard (0)",
        "accent": "#6366f1",
        "bg": "#eef2ff",
        "border": "#c7d2fe",
        "order": 1,
    },
    "dortmund_kirchende": {
        "id": "dortmund_kirchende",
        "title": "Dortmund & Kirchende",
        "subtitle": "Ankerlijn vanaf Reinhard Springorum (generatie 0)",
        "accent": "#0f766e",
        "bg": "#f0fdfa",
        "border": "#99f6e4",
        "order": 2,
    },
    "henrichenburg_nl": {
        "id": "henrichenburg_nl",
        "title": "Herbern, Henrichenburg & Amsterdam",
        "subtitle": "Koppeling met Kirchende onbewezen (conflict RB-002)",
        "accent": "#b45309",
        "bg": "#fffbeb",
        "border": "#fde68a",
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


def build_payload(project_root: Path) -> dict[str, Any]:
    data_dir = project_root / "data"
    persons = load_yaml_dir(data_dir / "persons")
    events = load_yaml_dir(data_dir / "events")
    sources = load_yaml_dir(data_dir / "sources")
    claims = load_yaml_dir(data_dir / "claims")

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

        birth_sort_key = compute_birth_sort_key(pid, p, vital_resolved, other_events)

        enriched_persons[pid] = {
            "id": pid,
            "display_name": display_name,
            "full_name": full_name,
            "names": names,
            "sex": p.get("sex", "unknown"),
            "branch": branch,
            "island": island_id,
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
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
    padding: 10px 16px;
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    box-shadow: var(--shadow-sm);
    z-index: 30;
  }

  .brand {
    display: flex;
    flex-direction: column;
    margin-right: 6px;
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
    stroke-dasharray: 4 3;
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
    font-size: 12px;
    font-weight: 700;
    fill: #0f172a;
    text-anchor: middle;
    dominant-baseline: central;
    pointer-events: none;
  }
  .collapse-btn:hover .collapse-text { fill: #ffffff; }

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
    border: 1px dashed #d8b4fe;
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
    <div class="brand">
      <div class="brand-title">Springorum — Stamboomviewer</div>
      <div class="brand-sub" id="meta-summary">Laden…</div>
    </div>

    <div class="search-wrap">
      <input id="search-input" class="search-input" type="text" placeholder="Zoek op naam, variant of jaartal (bijv. 1625, Sibertus)…" autocomplete="off">
      <button id="search-clear" class="search-clear" title="Wis zoekopdracht">&times;</button>
      <div id="search-results" class="search-results"></div>
    </div>

    <div class="legend" id="legend-bar" title="Klik om relatietypes te filteren"></div>

    <div class="controls">
      <button class="btn" id="btn-expand-all" title="Alle takken uitklappen">Alles +</button>
      <button class="btn" id="btn-collapse-all" title="Subtakken inklappen">Alles −</button>
      <button class="btn btn-icon" id="btn-zoom-out" title="Uitzoomen">−</button>
      <button class="btn btn-icon" id="btn-zoom-in" title="Inzoomen">+</button>
      <button class="btn" id="btn-fit" title="Passend in venster">Passend</button>
    </div>
  </header>

  <main class="workspace">
    <div class="canvas-container" id="canvas-container">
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
      <div class="canvas-hint">Sleep om te pannen · Scroll om te zoomen · Klik op persoon of lijn voor bronnen &amp; conflicten</div>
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
  proven_primary: { label: "Primair bewezen", short: "proven_primary", color: "#15803d", dash: "" },
  secondary_only: { label: "Secundaire bron", short: "secondary_only", color: "#1d4ed8", dash: "" },
  hypothesis:     { label: "Hypothese",       short: "hypothesis",     color: "#d97706", dash: "3 5" },
  conflict:       { label: "Conflict",        short: "conflict",       color: "#dc2626", dash: "8 5" },
};

const SOURCE_TYPE_LABEL = {
  primary: "Primaire bron",
  secondary: "Secundaire literatuur",
  manuscript: "Manuscript",
  online_database: "Online / Website",
  dna: "DNA",
};

const state = {
  activeStatuses: new Set(["proven_primary", "secondary_only", "hypothesis", "conflict"]),
  collapsed: new Set(),
  selectedType: null, // "person" | "edge"
  selectedId: null,
  searchQuery: "",
  matchedPersonIds: new Set(),
  transform: { x: 40, y: 40, k: 0.9 },
  layout: null,
};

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
});

DATA.edges.forEach(e => {
  if (e.edge_type === "parent_child" && e.status !== "conflict") {
    if (!childrenByParent[e.source].includes(e.target)) childrenByParent[e.source].push(e.target);
    if (!nonConflictParentsByChild[e.target].includes(e.source)) nonConflictParentsByChild[e.target].push(e.source);
  } else if (e.edge_type === "spouse") {
    spouseEdgeByPair[`${e.source}__${e.target}`] = e;
    spouseEdgeByPair[`${e.target}__${e.source}`] = e;
    if (DATA.persons[e.target] && DATA.persons[e.target].is_spouse_node && DATA.persons[e.target].partner_of === e.source) {
      if (!spousesByPrimary[e.source].includes(e.target)) spousesByPrimary[e.source].push(e.target);
    }
  }
});

// Sort every parent's children chronologically (birth -> fallback baptism -> undated rightmost)
Object.keys(childrenByParent).forEach(pid => {
  childrenByParent[pid].sort((aId, bId) => comparePersonsChrono(DATA.persons[aId], DATA.persons[bId]));
});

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
const CARD_W = 244;
const CARD_H = 86;
const COL_GAP = 60;
const SPOUSE_GAP = 44;
const ROW_H = 160;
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

  return { hidden, nodePos, coupleMidpoints, islandBoxes, minRow, maxRow, totalW, totalH };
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
      renderGraph();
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

function applyTransform() {
  const vp = document.getElementById("viewport");
  const { x, y, k } = state.transform;
  vp.setAttribute("transform", `translate(${x}, ${y}) scale(${k})`);
}

function fitToView() {
  if (!state.layout) return;
  const container = document.getElementById("canvas-container");
  const cw = container.clientWidth;
  const ch = container.clientHeight;
  const { totalW, totalH } = state.layout;
  const pad = 28;
  const k = Math.min((cw - pad * 2) / totalW, (ch - pad * 2) / totalH, 1.05);
  const clampedK = Math.max(0.28, k);
  state.transform = {
    k: clampedK,
    x: (cw - totalW * clampedK) / 2,
    y: Math.max(16, (ch - totalH * clampedK) / 2),
  };
  applyTransform();
}

function focusPerson(pid) {
  // Expand any collapsed ancestors so pid becomes visible
  let expandedAny = false;
  const toVisit = [...(nonConflictParentsByChild[pid] || [])];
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
  if (expandedAny) renderGraph();

  const pos = state.layout && state.layout.nodePos[pid];
  if (pos) {
    const container = document.getElementById("canvas-container");
    const sidebarW = 440;
    const availW = Math.max(container.clientWidth - sidebarW, 300);
    const ch = container.clientHeight;
    const targetK = Math.max(state.transform.k, 0.92);
    state.transform = {
      k: targetK,
      x: availW / 2 - pos.cx * targetK,
      y: ch / 2 - pos.cy * targetK,
    };
    applyTransform();
  }
  selectPerson(pid);
}

function renderGraph() {
  const layout = computeLayout();
  state.layout = layout;
  const vp = document.getElementById("viewport");
  vp.innerHTML = "";

  const hasSearch = state.searchQuery.trim().length > 0;

  // 1. Horizontal generation axis guide lines
  const axisGroup = svgEl("g", { class: "layer-axis" });
  for (let r = layout.minRow; r <= layout.maxRow; r++) {
    const y = (r - layout.minRow) * ROW_H + 30 + ISLAND_PAD_TOP + CARD_H / 2;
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

  // 2. Disconnected Island cards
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

  // 3. Edges
  const edgeLayer = svgEl("g", { class: "layer-edges" });

  // Identify shared children of visible horizontal couples so their lines descend from the couple midpoint
  const coupleChildSkipEdges = new Set(); // secondary (spouse -> child) edge IDs merged into the couple line
  const coupleChildOrigin = {}; // primaryEdgeId -> { x, y, primaryId, spouseId, partnerEdge }
  const coupleHasVisibleChildren = new Set(); // "primaryId__spouseId"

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
        // Pick the lineage primary's edge to render from the couple midpoint, skip the married-in spouse's duplicate edge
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

    // Special horizontal double marriage line with ∞ badge
    if (e.edge_type === "spouse") {
      const leftToRight = p1.cx <= p2.cx;
      const x1 = leftToRight ? p1.x + CARD_W : p1.x;
      const x2 = leftToRight ? p2.x : p2.x + CARD_W;
      const y = (p1.cy + p2.cy) / 2;
      const mx = (x1 + x2) / 2;

      g.appendChild(svgEl("path", { class: "edge-hit", d: `M ${x1} ${y} L ${x2} ${y}` }));
      g.appendChild(svgEl("line", { class: "edge-marriage", x1, y1: y - 2.4, x2, y2: y - 2.4 }));
      g.appendChild(svgEl("line", { class: "edge-marriage", x1, y1: y + 2.4, x2, y2: y + 2.4 }));

      // Short vertical drop from ∞ when shared children descend from this couple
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
    const coupleOrig = coupleChildOrigin[e.id];

    if (coupleOrig && !e.cross_island) {
      // Shared child descending directly from beneath the couple's ∞ marriage line
      const x1 = coupleOrig.x;
      const y1 = coupleOrig.y + 13;
      const x2 = p2.cx;
      const y2 = p2.y;
      const dy = Math.max(32, Math.abs(y2 - y1) * 0.52);
      dPath = `M ${x1} ${y1} C ${x1} ${y1 + dy}, ${x2} ${y2 - dy}, ${x2} ${y2}`;
      midX = (x1 + x2) / 2;
      midY = (y1 + y2) / 2;
    } else if (e.edge_type === "parent_child" && !e.cross_island && Math.abs(p1.y - p2.y) >= 20) {
      // Smooth vertical cubic bezier from parent bottom to child top
      const x1 = p1.cx;
      const y1 = p1.y + CARD_H;
      const x2 = p2.cx;
      const y2 = p2.y;
      const dy = Math.max(36, Math.abs(y2 - y1) * 0.5);
      dPath = `M ${x1} ${y1} C ${x1} ${y1 + dy}, ${x2} ${y2 - dy}, ${x2} ${y2}`;
      midX = (x1 + x2) / 2;
      midY = (y1 + y2) / 2;
    } else if (e.edge_type === "parent_child" && !e.cross_island) {
      // Same-row parent->child (due to estimated_generation rounding): clean side-to-side arrow
      const leftToRight = p1.cx <= p2.cx;
      const x1 = leftToRight ? p1.x + CARD_W : p1.x;
      const y1 = p1.cy;
      const x2 = leftToRight ? p2.x : p2.x + CARD_W;
      const y2 = p2.cy;
      const bend = Math.max(24, Math.abs(x2 - x1) * 0.4);
      const cx1 = leftToRight ? x1 + bend : x1 - bend;
      const cx2 = leftToRight ? x2 - bend : x2 + bend;
      dPath = `M ${x1} ${y1} C ${cx1} ${y1}, ${cx2} ${y2}, ${x2} ${y2}`;
      midX = (x1 + x2) / 2;
      midY = y1 - 16;
    } else if (e.edge_type === "identity") {
      // Cross-island identity conflict arc: soar cleanly OVER intermediate sibling/spouse cards
      const x1 = p1.cx;
      const y1 = p1.y;
      const x2 = p2.cx;
      const y2 = p2.y;
      const archY = Math.min(y1, y2) - 56;
      dPath = `M ${x1} ${y1} C ${x1} ${archY}, ${x2} ${archY}, ${x2} ${y2}`;
      midX = (x1 + x2) / 2;
      midY = archY + 12;
    } else {
      // Other cross-island conflict arc (connect nearest left/right sides)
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
      g.appendChild(svgEl("rect", {
        class: "edge-badge-bg",
        x: midX - bw / 2,
        y: midY - 10,
        width: bw,
        height: 20,
      }));
      g.appendChild(svgEl("text", {
        class: "edge-badge-text",
        x: midX,
        y: midY,
      }, lbl));
    } else if (e.status === "hypothesis") {
      const lbl = "? Hypothese";
      const bw = 74;
      g.appendChild(svgEl("rect", {
        class: "edge-badge-hyp-bg",
        x: midX - bw / 2,
        y: midY - 9,
        width: bw,
        height: 18,
      }));
      g.appendChild(svgEl("text", {
        class: "edge-badge-hyp-text",
        x: midX,
        y: midY,
      }, lbl));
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
    const isSpouse = Boolean(p.is_spouse_node);
    const isSelected = state.selectedType === "person" && state.selectedId === pid;
    const isMatch = hasSearch && state.matchedPersonIds.has(pid);
    const isDimmed = hasSearch && !isMatch;
    const isUnlinked = !isSpouse && p.gen_is_estimated && (nonConflictParentsByChild[pid] || []).length === 0 && (childrenByParent[pid] || []).length === 0;

    const classes = ["node-group"];
    if (isAnchor) classes.push("anchor");
    if (isSpouse) classes.push("spouse-node");
    if (isSelected) classes.push("selected");
    if (isMatch) classes.push("match");
    if (isDimmed) classes.push("dimmed");
    if (isUnlinked) classes.push("unlinked");

    const g = svgEl("g", {
      class: classes.join(" "),
      transform: `translate(${pos.x}, ${pos.y})`,
    });

    g.appendChild(svgEl("rect", {
      class: "node-card",
      width: CARD_W,
      height: CARD_H,
    }));

    // Left accent bar: distinct thin lavender strip for married-in spouses vs. island accent for lineage members
    g.appendChild(svgEl("rect", {
      x: 0,
      y: 0,
      width: isSpouse ? 4 : 6,
      height: CARD_H,
      rx: 2,
      fill: isSpouse ? "#c084fc" : (islandAccentMap[p.island] || "#64748b"),
    }));

    // Name (1 or 2 clean lines so surname 'Springorum' is never cut off)
    const nameLines = wrapCardName(p.display_name, 27);
    if (nameLines.length === 1) {
      g.appendChild(svgEl("text", {
        class: "node-name",
        x: 15,
        y: 25,
      }, nameLines[0]));
      g.appendChild(svgEl("text", {
        class: "node-dates",
        x: 15,
        y: 47,
      }, truncate(p.date_summary, 33)));
      g.appendChild(svgEl("text", {
        class: "node-gen",
        x: 15,
        y: 69,
      }, p.gen_label));
    } else {
      g.appendChild(svgEl("text", {
        class: "node-name",
        x: 15,
        y: 21,
      }, nameLines[0]));
      const secondIsParen = nameLines[1].startsWith("(");
      g.appendChild(svgEl("text", {
        class: secondIsParen ? "node-name-sub" : "node-name",
        x: 15,
        y: 36,
      }, nameLines[1]));
      g.appendChild(svgEl("text", {
        class: "node-dates",
        x: 15,
        y: 55,
      }, truncate(p.date_summary, 33)));
      g.appendChild(svgEl("text", {
        class: "node-gen",
        x: 15,
        y: 73,
      }, p.gen_label));
    }

    // Distinct Partner / Echtgenote badge at bottom-right of spouse cards
    if (isSpouse) {
      const roleLbl = p.spouse_role_label || "Partner";
      const pw = roleLbl.length * 6.0 + 14;
      g.appendChild(svgEl("rect", {
        class: "spouse-pill-bg",
        x: CARD_W - pw - 8,
        y: CARD_H - 23,
        width: pw,
        height: 16,
      }));
      g.appendChild(svgEl("text", {
        class: "spouse-pill-text",
        x: CARD_W - pw / 2 - 8,
        y: CARD_H - 15,
      }, roleLbl));
    }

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

    // Collapse / expand toggle: only on lineage primary parents (not duplicated on married-in spouses)
    const directChildren = isSpouse ? [] : (childrenByParent[pid] || []);
    if (directChildren.length > 0) {
      const isCol = state.collapsed.has(pid);
      const hiddenDescCount = isCol ? [...getDescendants(pid)].filter(id => !(DATA.persons[id] && DATA.persons[id].is_spouse_node)).length : 0;

      // If this parent has a visible attached spouse right next to them, position collapse toggle under the ∞ midpoint
      const attachedSpouseId = (spousesByPrimary[pid] || []).find(spId => layout.coupleMidpoints[`${pid}__${spId}`]);
      const cMid = attachedSpouseId ? layout.coupleMidpoints[`${pid}__${attachedSpouseId}`] : null;
      const btnTx = cMid ? (cMid.x - pos.x) : (CARD_W / 2);
      const btnTy = cMid ? (CARD_H / 2 + 24) : CARD_H;

      const btnG = svgEl("g", {
        class: "collapse-btn",
        transform: `translate(${btnTx}, ${btnTy})`,
      });
      if (isCol) {
        btnG.appendChild(svgEl("rect", {
          class: "collapse-circle",
          x: -20,
          y: -10,
          width: 40,
          height: 20,
          rx: 10,
        }));
        btnG.appendChild(svgEl("text", {
          class: "collapse-text",
          x: 0,
          y: 0,
        }, `+${hiddenDescCount}`));
      } else {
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
      }
      btnG.addEventListener("click", ev => {
        ev.stopPropagation();
        if (state.collapsed.has(pid)) state.collapsed.delete(pid);
        else state.collapsed.add(pid);
        renderGraph();
      });
      g.appendChild(btnG);
    }

    g.addEventListener("click", ev => {
      ev.stopPropagation();
      selectPerson(pid);
    });
    nodeLayer.appendChild(g);
  }
  vp.appendChild(nodeLayer);

  applyTransform();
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

function selectPerson(pid) {
  state.selectedType = "person";
  state.selectedId = pid;
  renderGraph();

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
  let startX = 0, startY = 0;
  let origX = 0, origY = 0;

  container.addEventListener("mousedown", ev => {
    if (ev.button !== 0) return;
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
    const newK = Math.min(2.4, Math.max(0.25, state.transform.k * factor));
    const ratio = newK / state.transform.k;
    state.transform.x = mx - (mx - state.transform.x) * ratio;
    state.transform.y = my - (my - state.transform.y) * ratio;
    state.transform.k = newK;
    applyTransform();
  }, { passive: false });

  container.addEventListener("click", () => closeSidebar());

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
  document.getElementById("btn-fit").addEventListener("click", fitToView);
  document.getElementById("btn-zoom-in").addEventListener("click", () => {
    state.transform.k = Math.min(2.4, state.transform.k * 1.2);
    applyTransform();
  });
  document.getElementById("btn-zoom-out").addEventListener("click", () => {
    state.transform.k = Math.max(0.25, state.transform.k * 0.82);
    applyTransform();
  });
  document.getElementById("btn-expand-all").addEventListener("click", () => {
    state.collapsed.clear();
    renderGraph();
  });
  document.getElementById("btn-collapse-all").addEventListener("click", () => {
    // Collapse root parents of each island (nodes with children and no non-conflict parents)
    Object.keys(DATA.persons).forEach(pid => {
      if ((childrenByParent[pid] || []).length > 0 && (nonConflictParentsByChild[pid] || []).length === 0) {
        state.collapsed.add(pid);
      }
    });
    renderGraph();
  });
}

function init() {
  const nPersons = Object.keys(DATA.persons).length;
  const nSources = Object.keys(DATA.sources).length;
  const nConflicts = Object.values(DATA.claims).filter(c => c.status === "conflict").length;
  document.getElementById("meta-summary").textContent =
    `${nPersons} personen · ${DATA.islands.length} eilanden · ${nSources} bronnen · ${nConflicts} open conflicten · gegenereerd ${DATA.generated_at}`;

  renderLegend();
  renderGraph();
  fitToView();
  initPanZoom();
  initSearch();
  initControls();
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
    args = parser.parse_args()

    project_root = Path(args.root).resolve()
    out_path = project_root / args.output

    payload = build_payload(project_root)
    if not payload["persons"]:
        sys.exit(f"FOUT: Geen personen gevonden onder {project_root / 'data' / 'persons'}")

    # Escape </script> safely inside inline JSON
    json_str = json.dumps(payload, ensure_ascii=False, indent=None).replace("</", "<\\/")
    html = HTML_TEMPLATE.replace("__DATA_JSON__", json_str)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")

    print("=== STAMBOOMVIEWER GEGENEREERD ===")
    print(f"Uitvoer:    {out_path}")
    print(f"Grootte:    {out_path.stat().st_size / 1024:.1f} KB")
    print(
        f"Inhoud:     {len(payload['persons'])} personen, {len(payload['edges'])} verbindingen, "
        f"{len(payload['islands'])} eilanden, {len(payload['sources'])} bronnen, {len(payload['claims'])} claims"
    )


if __name__ == "__main__":
    main()
