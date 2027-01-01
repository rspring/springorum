#!/usr/bin/env python3
"""
Validatiescript voor het datagedreven genealogische YAML-model van Project Springorum.

Controleert:
1. Structuur & schema:
   - Geldige statuswaarden: proven_primary | secondary_only | unverified | hypothesis | conflict
   - Strikte scheiding van birth, baptism, death, burial in vital_events <-> events/*.yaml
   - Verplichte estimated_generation (± marge t.o.v. Reinhard = 0) voor losse naamdragers
     zonder bewezen ouderlijn naar het referentie-anker
   - Optionele estimated_birth als werkhypothese, met integer-jaren en
     earliest <= midpoint <= latest; nooit als echt birth/baptism-event
2. Ontbrekende bronverwijzingen & integriteit:
   - Bestaan van elke source_id, person_id, event_id en claim_id
   - Bestaan van lokale bronbestanden (local_path, transcript_paths) op schijf
   - proven_primary MOET minstens één bron met source_type == primary bevatten
   - secondary_only MOET minstens één onafhankelijke, niet-legacy bron bevatten
   - legacy_import (waaronder GEDCOM) is alleen een herkomsthint en telt niet als bewijs
   - Waarschuwing bij ontbrekende bronverwijzingen
3. Chronologische fouten:
   - baptism vóór birth, burial vóór death, death/burial vóór birth/baptism
   - Onrealistische levensduur (> 110 jaar) of grote doop-/begraafintervallen
   - Ouder geboren/gedoopt na kind, onrealistische ouderleeftijd (< 14 of > 80/52 jr),
     ouder overleden vóór geboorte kind (> 1 jr voor vader, > 0 d voor moeder)
   - estimated_generation van een kind moet gelijk zijn aan oudergeneratie + 1
   - active_period (first_mention > last_mention) en gebeurtenissen vóór geboorte
   - Cykeldetectie in de ouder-kindgraaf
4. Status-conflicten & consistentie:
   - Expliciete rapportage van openstaande status: conflict (claims, relaties, gebeurtenissen)
   - Fout bij meerdere proven_primary vaders of moeders voor dezelfde persoon
   - Fout bij status-tegenstrijdigheid tussen relatie en gekoppelde claim_id
   - Fout wanneer een conflict-claim minder dan 2 posities bevat
   - Cross-check van backlog_ref tegen research/research_backlog.yaml (indien aanwezig)

Gebruik:
  python3 scripts/validate_tree.py
  python3 scripts/validate_tree.py --strict
  python3 scripts/validate_tree.py --fail-on-conflicts
  python3 scripts/validate_tree.py --json
"""

from __future__ import annotations

import argparse
import calendar
import datetime
import json
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any

import yaml

VALID_STATUSES = {"proven_primary", "secondary_only", "unverified", "hypothesis", "conflict"}
VALID_EVIDENCE_STATUSES = {"primair", "secundair", "berekend", "hypothese", "conflict", "ontkracht"}
VALID_SOURCE_TYPES = {"primary", "secondary", "manuscript", "online_database", "dna", "legacy_import"}
VALID_VITAL_KEYS = ("birth", "baptism", "death", "burial")
VALID_EVENT_TYPES = {
    "birth", "baptism", "death", "burial", "marriage",
    "residence", "office", "property", "will", "migration", "mention", "other",
}
VALID_CLAIM_TYPES = {
    "parent_child", "sibling", "spouse", "identity", "name", "date", "vital_event", "branch_link",
}
VALID_PRECISIONS = {"exact", "month", "year", "circa", "before", "after", "between", "unknown"}
ANCHOR_PERSON_ID = "reinhard_springorum_1593"


@dataclass
class Finding:
    severity: str   # ERROR | WARNING | CONFLICT
    category: str   # schema | source | chronology | status_conflict
    entity: str
    message: str


def parse_date_bounds(date_str: str | None) -> tuple[datetime.date, datetime.date] | None:
    """Parse ISO YYYY, YYYY-MM, or YYYY-MM-DD into (earliest_date, latest_date)."""
    if not date_str:
        return None
    s = str(date_str).strip()
    m = re.fullmatch(r"(\d{4})(?:-(\d{2})(?:-(\d{2}))?)?", s)
    if not m:
        return None
    year = int(m.group(1))
    month = int(m.group(2)) if m.group(2) else None
    day = int(m.group(3)) if m.group(3) else None
    try:
        if month is None:
            return (datetime.date(year, 1, 1), datetime.date(year, 12, 31))
        last_day = calendar.monthrange(year, month)[1]
        if day is None:
            return (datetime.date(year, month, 1), datetime.date(year, month, last_day))
        d = datetime.date(year, month, day)
        return (d, d)
    except ValueError:
        return None


def parse_event_date(event: dict[str, Any]) -> tuple[datetime.date, datetime.date] | None:
    d = event.get("date")
    if not isinstance(d, dict):
        return None
    val = d.get("value")
    if not val:
        return None
    b1 = parse_date_bounds(val)
    if b1 is None:
        return None
    prec = d.get("precision", "exact")
    if prec == "between" and d.get("date_end"):
        b2 = parse_date_bounds(d.get("date_end"))
        if b2:
            return (b1[0], b2[1])
    return b1


def load_collection(directory: Path, findings: list[Finding], label: str) -> dict[str, dict[str, Any]]:
    records: dict[str, dict[str, Any]] = {}
    if not directory.is_dir():
        findings.append(Finding("ERROR", "schema", label, f"Verplichte map ontbreekt: {directory}"))
        return records
    for path in sorted(directory.glob("*.yaml")):
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as exc:
            findings.append(Finding("ERROR", "schema", path.name, f"Ongeldige YAML: {exc}"))
            continue
        if not isinstance(data, dict):
            findings.append(Finding("ERROR", "schema", path.name, "YAML-bestand moet een object (mapping) bevatten."))
            continue
        rec_id = data.get("id")
        if not rec_id or not isinstance(rec_id, str):
            findings.append(Finding("ERROR", "schema", path.name, "Verplicht veld 'id' ontbreekt."))
            continue
        if rec_id != path.stem:
            findings.append(Finding("ERROR", "schema", rec_id, f"ID '{rec_id}' komt niet overeen met bestandsnaam '{path.name}'."))
        if rec_id in records:
            findings.append(Finding("ERROR", "schema", rec_id, f"Dubbele ID '{rec_id}' in {label}."))
            continue
        data["_file"] = str(path)
        records[rec_id] = data
    return records


def validate_sources(
    sources: dict[str, dict[str, Any]],
    project_root: Path,
    findings: list[Finding],
) -> None:
    for sid, src in sources.items():
        if not src.get("title"):
            findings.append(Finding("ERROR", "schema", f"source:{sid}", "Verplicht veld 'title' ontbreekt."))
        stype = src.get("source_type")
        if stype not in VALID_SOURCE_TYPES:
            findings.append(
                Finding("ERROR", "schema", f"source:{sid}", f"Ongeldige source_type '{stype}' (toegestaan: {sorted(VALID_SOURCE_TYPES)}).")
            )
        local_path = src.get("local_path")
        if local_path:
            full = project_root / local_path
            if not full.exists():
                findings.append(
                    Finding("ERROR", "source", f"source:{sid}", f"Lokaal bronbestand niet gevonden: {local_path}")
                )
        for tp in src.get("transcript_paths") or []:
            if not (project_root / tp).exists():
                findings.append(
                    Finding("WARNING", "source", f"source:{sid}", f"Transcriptbestand niet gevonden: {tp}")
                )


def check_source_refs(
    entity_label: str,
    status: str | None,
    source_refs: list[dict[str, Any]] | None,
    sources: dict[str, dict[str, Any]],
    findings: list[Finding],
    require_any: bool = True,
) -> None:
    refs = source_refs or []
    if require_any and not refs:
        sev = "ERROR" if status in ("proven_primary", "secondary_only") else "WARNING"
        findings.append(Finding(sev, "source", entity_label, "Geen bronverwijzing ('sources') opgegeven."))
        return

    has_primary = False
    has_independent = False
    for ref in refs:
        if not isinstance(ref, dict) or not ref.get("source_id"):
            findings.append(Finding("ERROR", "source", entity_label, "Bronverwijzing mist verplicht veld 'source_id'."))
            continue
        sid = ref["source_id"]
        if sid not in sources:
            findings.append(Finding("ERROR", "source", entity_label, f"Onbekende bronverwijzing: source_id='{sid}'."))
            continue
        source_type = sources[sid].get("source_type")
        if source_type == "primary":
            has_primary = True
        if source_type in VALID_SOURCE_TYPES and source_type != "legacy_import":
            has_independent = True

    if status == "proven_primary" and not has_primary:
        findings.append(
            Finding(
                "ERROR",
                "source",
                entity_label,
                "Status 'proven_primary' vereist minstens één bron met source_type='primary'.",
            )
        )

    if status == "secondary_only" and not has_independent:
        findings.append(
            Finding(
                "ERROR",
                "source",
                entity_label,
                "Status 'secondary_only' vereist minstens één onafhankelijke bron die niet "
                "source_type='legacy_import' heeft; GEDCOM/legacy-import is alleen een zoekhint.",
            )
        )

    if status == "unverified" and has_independent:
        findings.append(
            Finding(
                "ERROR",
                "source",
                entity_label,
                "Status 'unverified' heeft een onafhankelijke bron; verifieer de onderbouwing "
                "en verhoog de status naar 'secondary_only' of 'proven_primary'.",
            )
        )


def validate_evidence_status(record: dict[str, Any], entity: str, findings: list[Finding]) -> None:
    """Valideer optionele evidence_status-velden uitsluitend met waarschuwingen."""
    if not isinstance(record, dict) or "evidence_status" not in record:
        return

    status = record.get("evidence_status")
    if status not in VALID_EVIDENCE_STATUSES:
        findings.append(
            Finding("WARNING", "schema", entity, f"Ongeldige evidence_status '{status}' (toegestaan: {sorted(VALID_EVIDENCE_STATUSES)}).")
        )
        return

    if status in ("primair", "secundair"):
        source_ids = [record.get("source_id")]
        refs = record.get("sources") or []
        if isinstance(refs, dict):
            refs = [refs]
        if isinstance(refs, list):
            source_ids.extend(ref.get("source_id") if isinstance(ref, dict) else None for ref in refs)
        if not any(isinstance(source_id, str) and source_id.strip() for source_id in source_ids):
            findings.append(
                Finding("WARNING", "schema", entity, f"evidence_status '{status}' vereist een niet-lege source_id.")
            )

    elif status == "berekend":
        rule = record.get("derivation_rule")
        if not isinstance(rule, str) or not rule.strip():
            findings.append(
                Finding("WARNING", "schema", entity, "evidence_status 'berekend' vereist een niet-lege derivation_rule.")
            )

        bound_fields = ("display", "min_year", "max_year")
        if any(field in record for field in bound_fields):
            missing = [field for field in bound_fields if field not in record or record[field] is None]
            if missing:
                findings.append(
                    Finding("WARNING", "schema", entity, f"Onvolledig schattingsdrietal; ontbrekend: {', '.join(missing)}.")
                )
            else:
                display = record["display"]
                min_year = record["min_year"]
                max_year = record["max_year"]
                if not isinstance(display, str) or not display.strip() or type(min_year) is not int or type(max_year) is not int:
                    findings.append(
                        Finding("WARNING", "schema", entity, "Schatting vereist een niet-lege display en integer min_year/max_year.")
                    )
                elif min_year > max_year:
                    findings.append(
                        Finding("WARNING", "schema", entity, f"Ongeldig schattingsbereik: min_year={min_year} > max_year={max_year}.")
                    )

    elif status in ("hypothese", "conflict"):
        notes = record.get("notes")
        if not isinstance(notes, str) or not notes.strip():
            findings.append(
                Finding("WARNING", "schema", entity, f"evidence_status '{status}' vereist niet-lege notes.")
            )


def validate_events(
    events: dict[str, dict[str, Any]],
    persons: dict[str, dict[str, Any]],
    sources: dict[str, dict[str, Any]],
    findings: list[Finding],
) -> None:
    for eid, ev in events.items():
        etype = ev.get("event_type")
        if etype not in VALID_EVENT_TYPES:
            findings.append(Finding("ERROR", "schema", f"event:{eid}", f"Ongeldig event_type '{etype}'."))
        status = ev.get("status")
        if status not in VALID_STATUSES:
            findings.append(Finding("ERROR", "schema", f"event:{eid}", f"Ongeldige status '{status}'."))
        elif status == "conflict":
            findings.append(Finding("CONFLICT", "status_conflict", f"event:{eid}", f"Gebeurtenis staat op status 'conflict': {ev.get('notes', '')}"))

        pids = ev.get("person_ids") or []
        if not pids:
            findings.append(Finding("WARNING", "schema", f"event:{eid}", "Gebeurtenis heeft geen gekoppelde person_ids."))
        for pid in pids:
            if pid not in persons:
                findings.append(Finding("ERROR", "schema", f"event:{eid}", f"Verwijst naar onbekende persoon '{pid}'."))

        d = ev.get("date")
        if not isinstance(d, dict):
            findings.append(Finding("ERROR", "schema", f"event:{eid}", "Verplicht blok 'date' ontbreekt."))
        else:
            prec = d.get("precision")
            if prec not in VALID_PRECISIONS:
                findings.append(Finding("ERROR", "schema", f"event:{eid}", f"Ongeldige datumprecisie '{prec}'."))
            val = d.get("value")
            if val is not None and parse_date_bounds(val) is None:
                findings.append(Finding("ERROR", "chronology", f"event:{eid}", f"Ongeldig ISO-datumformaat: '{val}'."))
            if prec == "between":
                dend = d.get("date_end")
                b1 = parse_date_bounds(val)
                b2 = parse_date_bounds(dend)
                if not b1 or not b2:
                    findings.append(Finding("ERROR", "chronology", f"event:{eid}", "Precision 'between' vereist geldige 'value' én 'date_end'."))
                elif b1[0] > b2[1]:
                    findings.append(Finding("ERROR", "chronology", f"event:{eid}", f"Ongeldig datumbereik: {val} > {dend}."))

        check_source_refs(f"event:{eid}", status, ev.get("sources"), sources, findings)


def validate_claims(
    claims: dict[str, dict[str, Any]],
    persons: dict[str, dict[str, Any]],
    sources: dict[str, dict[str, Any]],
    backlog_ids: set[str],
    findings: list[Finding],
) -> None:
    for cid, cl in claims.items():
        ctype = cl.get("claim_type")
        if ctype not in VALID_CLAIM_TYPES:
            findings.append(Finding("ERROR", "schema", f"claim:{cid}", f"Ongeldig claim_type '{ctype}'."))
        status = cl.get("status")
        if status not in VALID_STATUSES:
            findings.append(Finding("ERROR", "schema", f"claim:{cid}", f"Ongeldige status '{status}'."))

        subj = cl.get("subject_id")
        if not subj or subj not in persons:
            findings.append(Finding("ERROR", "schema", f"claim:{cid}", f"Onbekende of ontbrekende subject_id '{subj}'."))
        rel = cl.get("related_id")
        if rel is not None and rel not in persons:
            findings.append(Finding("ERROR", "schema", f"claim:{cid}", f"Onbekende related_id '{rel}'."))

        bref = cl.get("backlog_ref")
        if bref and backlog_ids and bref not in backlog_ids:
            findings.append(Finding("WARNING", "schema", f"claim:{cid}", f"backlog_ref '{bref}' niet gevonden in research/research_backlog.yaml."))

        positions = cl.get("positions") or []
        all_ev: list[dict[str, Any]] = []
        for idx, pos in enumerate(positions):
            ev_list = pos.get("evidence") or []
            if not ev_list:
                findings.append(Finding("WARNING", "source", f"claim:{cid}", f"Positie #{idx + 1} ('{pos.get('label', '?')}') heeft geen evidence."))
            all_ev.extend(ev_list)

        if status == "conflict":
            if len(positions) < 2:
                findings.append(
                    Finding("ERROR", "status_conflict", f"claim:{cid}", "Een claim met status 'conflict' moet minstens 2 concurrerende 'positions' bevatten.")
                )
            findings.append(
                Finding("CONFLICT", "status_conflict", f"claim:{cid}", f"Open bronconflict ({bref or 'geen backlog_ref'}): {cl.get('statement', '')}")
            )

        check_source_refs(f"claim:{cid}", status, all_ev, sources, findings, require_any=True)


def compute_anchored_generations(persons: dict[str, dict[str, Any]]) -> dict[str, int]:
    """BFS vanuit ANCHOR_PERSON_ID (gen 0) over niet-conflicterende bewezen/secundaire ouder-kindrelaties."""
    children_map: dict[str, list[str]] = defaultdict(list)
    for pid, p in persons.items():
        for par in p.get("parents") or []:
            if par.get("status") in ("proven_primary", "secondary_only") and par.get("person_id") in persons:
                children_map[par["person_id"]].append(pid)

    anchored: dict[str, int] = {}
    if ANCHOR_PERSON_ID in persons:
        anchored[ANCHOR_PERSON_ID] = 0
        queue = [ANCHOR_PERSON_ID]
        while queue:
            cur = queue.pop(0)
            for child in children_map.get(cur, []):
                if child not in anchored:
                    anchored[child] = anchored[cur] + 1
                    queue.append(child)
    return anchored


def validate_parent_generation_consistency(
    persons: dict[str, dict[str, Any]],
    findings: list[Finding],
) -> None:
    """Waarschuw als een geschatte kindgeneratie niet oudergeneratie + 1 is."""
    for pid, person in persons.items():
        estimated = person.get("estimated_generation")
        if not isinstance(estimated, dict) or not isinstance(estimated.get("value"), int):
            continue
        child_generation = estimated["value"]

        for parent_ref in person.get("parents") or []:
            # Unverified legacy links are search hints, not generation evidence.
            if parent_ref.get("status") == "unverified":
                continue
            parent_id = parent_ref.get("person_id")
            if parent_id not in persons:
                continue
            parent = persons[parent_id]
            parent_generation = parent.get("generation")
            parent_field = "generation"
            if parent_generation is None:
                parent_estimated = parent.get("estimated_generation")
                if not isinstance(parent_estimated, dict):
                    continue
                parent_generation = parent_estimated.get("value")
                parent_field = "estimated_generation.value"
            if not isinstance(parent_generation, int):
                continue

            expected_generation = parent_generation + 1
            if child_generation == expected_generation:
                continue
            findings.append(
                Finding(
                    "WARNING",
                    "chronology",
                    f"person:{pid}",
                    f"Kind '{pid}' (estimated_generation.value={child_generation}) heeft ouder "
                    f"'{parent_id}' ({parent_field}={parent_generation}); verwacht "
                    f"{expected_generation} (= ouder + 1), relatie status='{parent_ref.get('status')}'.",
                )
            )


def detect_parent_cycles(persons: dict[str, dict[str, Any]], findings: list[Finding]) -> None:
    adj: dict[str, list[str]] = defaultdict(list)
    for pid, p in persons.items():
        for par in p.get("parents") or []:
            par_id = par.get("person_id")
            if par_id in persons and par.get("status") != "conflict":
                adj[pid].append(par_id)

    state: dict[str, int] = {}  # 0=unvisited, 1=visiting, 2=done

    def dfs(node: str, stack: list[str]) -> None:
        state[node] = 1
        for nxt in adj.get(node, []):
            if state.get(nxt, 0) == 1:
                cycle = " -> ".join(stack[stack.index(nxt):] + [nxt])
                findings.append(Finding("ERROR", "chronology", f"person:{node}", f"Cykel in ouder-kindrelaties gedetecteerd: {cycle}"))
            elif state.get(nxt, 0) == 0:
                dfs(nxt, stack + [nxt])
        state[node] = 2

    for pid in persons:
        if state.get(pid, 0) == 0:
            dfs(pid, [pid])


def validate_persons_and_chronology(
    persons: dict[str, dict[str, Any]],
    events: dict[str, dict[str, Any]],
    sources: dict[str, dict[str, Any]],
    claims: dict[str, dict[str, Any]],
    findings: list[Finding],
) -> None:
    anchored = compute_anchored_generations(persons)

    # Index events per person
    events_by_person: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for ev in events.values():
        for pid in ev.get("person_ids") or []:
            events_by_person[pid].append(ev)

    # Index claims by (subject, related) pair for status-conflict cross-check
    conflict_pairs: dict[frozenset[str], list[str]] = defaultdict(list)
    for cid, cl in claims.items():
        if cl.get("status") == "conflict" and cl.get("subject_id") and cl.get("related_id"):
            conflict_pairs[frozenset([cl["subject_id"], cl["related_id"]])].append(cid)

    # Extract key vital date bounds per person for parent-child chronology
    vital_bounds: dict[str, dict[str, tuple[datetime.date, datetime.date]]] = defaultdict(dict)

    for pid, p in persons.items():
        # Person-level sources are provenance hints. Evidence statuses and independence
        # requirements apply to the linked events and parent/spouse relationships below.
        check_source_refs(f"person:{pid}", None, p.get("sources"), sources, findings, require_any=True)

        # Vital events strict separation
        ve = p.get("vital_events")
        if not isinstance(ve, dict):
            findings.append(Finding("ERROR", "schema", f"person:{pid}", "Verplicht blok 'vital_events' ontbreekt."))
            ve = {}
        extra_keys = set(ve.keys()) - set(VALID_VITAL_KEYS)
        if extra_keys:
            findings.append(
                Finding("ERROR", "schema", f"person:{pid}", f"Ongeldige sleutels in vital_events: {sorted(extra_keys)} (enkel birth/baptism/death/burial toegestaan).")
            )
        for vkey in VALID_VITAL_KEYS:
            if vkey not in ve:
                findings.append(Finding("WARNING", "schema", f"person:{pid}", f"Sleutel '{vkey}' ontbreekt in vital_events (zet op null indien onbekend)."))
                continue
            eid = ve.get(vkey)
            if eid is None:
                continue
            if eid not in events:
                findings.append(Finding("ERROR", "schema", f"person:{pid}", f"vital_events.{vkey} verwijst naar onbekend event '{eid}'."))
                continue
            ev = events[eid]
            if ev.get("event_type") != vkey:
                findings.append(
                    Finding(
                        "ERROR",
                        "schema",
                        f"person:{pid}",
                        f"Strikte scheiding geschonden: vital_events.{vkey} verwijst naar event '{eid}' met event_type='{ev.get('event_type')}'.",
                    )
                )
            if pid not in (ev.get("person_ids") or []):
                findings.append(
                    Finding("ERROR", "schema", f"person:{pid}", f"vital_events.{vkey} ('{eid}') vermeldt '{pid}' niet in event.person_ids.")
                )
            b = parse_event_date(ev)
            if b:
                vital_bounds[pid][vkey] = b

        # Optional privacy flag: living (boolean); living: true cannot have death/burial
        living = p.get("living")
        if living is not None and not isinstance(living, bool):
            findings.append(
                Finding("ERROR", "schema", f"person:{pid}", "Veld 'living' moet een boolean zijn (true of false).")
            )
        if living is True:
            if isinstance(ve, dict) and (ve.get("death") or ve.get("burial")):
                findings.append(
                    Finding(
                        "ERROR",
                        "chronology",
                        f"person:{pid}",
                        "Persoon heeft 'living: true', maar vital_events.death of vital_events.burial is ingevuld.",
                    )
                )

        # Optional estimated birth: a work hypothesis, never a vital event.
        # Deliberately do not add this band to vital_bounds or chronology checks.
        if "estimated_birth" in p:
            estimated_birth = p.get("estimated_birth")
            if not isinstance(estimated_birth, dict):
                findings.append(
                    Finding("ERROR", "schema", f"person:{pid}", "Veld 'estimated_birth' moet een object zijn.")
                )
            else:
                year_values: dict[str, int] = {}
                for field in ("earliest", "latest", "midpoint"):
                    value = estimated_birth.get(field)
                    if type(value) is not int:
                        findings.append(
                            Finding(
                                "ERROR",
                                "schema",
                                f"person:{pid}",
                                f"estimated_birth.{field} moet een geheel jaartal (int) zijn.",
                            )
                        )
                    else:
                        year_values[field] = value
                if len(year_values) == 3:
                    earliest = year_values["earliest"]
                    latest = year_values["latest"]
                    midpoint = year_values["midpoint"]
                    if not earliest <= midpoint <= latest:
                        findings.append(
                            Finding(
                                "ERROR",
                                "chronology",
                                f"person:{pid}",
                                "estimated_birth moet voldoen aan earliest <= midpoint <= latest "
                                f"(nu {earliest} <= {midpoint} <= {latest}).",
                            )
                        )
                basis = estimated_birth.get("basis")
                if not isinstance(basis, str) or not basis.strip():
                    findings.append(
                        Finding(
                            "ERROR",
                            "schema",
                            f"person:{pid}",
                            "estimated_birth.basis moet een niet-lege toelichting zijn.",
                        )
                    )

        # Generation & estimated_generation checks
        gen = p.get("generation")
        est = p.get("estimated_generation")
        if pid == ANCHOR_PERSON_ID:
            if gen != 0:
                findings.append(Finding("ERROR", "schema", f"person:{pid}", "Referentie-anker Reinhard moet generation: 0 hebben."))
        elif pid in anchored:
            if gen is None:
                findings.append(
                    Finding("WARNING", "schema", f"person:{pid}", f"Persoon heeft een keten naar Reinhard (gen {anchored[pid]}), maar 'generation' is niet ingevuld.")
                )
            elif gen != anchored[pid]:
                findings.append(
                    Finding("ERROR", "chronology", f"person:{pid}", f"generation={gen} wijkt af van berekende generatie t.o.v. Reinhard ({anchored[pid]}).")
                )
        else:
            if gen is not None:
                findings.append(
                    Finding(
                        "ERROR",
                        "status_conflict",
                        f"person:{pid}",
                        f"Vaste generation={gen} zonder bewezen/secundaire ouderlijn naar {ANCHOR_PERSON_ID}; gebruik estimated_generation (± marge).",
                    )
                )
            if not isinstance(est, dict):
                findings.append(
                    Finding(
                        "ERROR",
                        "schema",
                        f"person:{pid}",
                        f"Losse naamdrager zonder bewezen lijn naar {ANCHOR_PERSON_ID} moet 'estimated_generation' (value, margin, reference, basis) hebben.",
                    )
                )
            else:
                if not isinstance(est.get("value"), int):
                    findings.append(Finding("ERROR", "schema", f"person:{pid}", "estimated_generation.value moet een geheel getal zijn."))
                if not isinstance(est.get("margin"), int) or est["margin"] < 0:
                    findings.append(Finding("ERROR", "schema", f"person:{pid}", "estimated_generation.margin moet een geheel getal >= 0 zijn."))
                if est.get("reference") != ANCHOR_PERSON_ID:
                    findings.append(
                        Finding("ERROR", "schema", f"person:{pid}", f"estimated_generation.reference moet '{ANCHOR_PERSON_ID}' zijn.")
                    )
                if not est.get("basis"):
                    findings.append(Finding("WARNING", "schema", f"person:{pid}", "estimated_generation.basis (onderbouwing) ontbreekt."))

        # Own chronology checks
        vb = vital_bounds[pid]
        if "birth" in vb and "baptism" in vb:
            if vb["baptism"][1] < vb["birth"][0]:
                findings.append(Finding("ERROR", "chronology", f"person:{pid}", f"Doop ({vb['baptism'][1]}) ligt vóór geboorte ({vb['birth'][0]})."))
            elif (vb["baptism"][0] - vb["birth"][1]).days > 365:
                findings.append(Finding("WARNING", "chronology", f"person:{pid}", "Doop ligt meer dan 1 jaar na geboorte (controleer op volwassendoop of datumfout)."))
        if "death" in vb and "burial" in vb:
            if vb["burial"][1] < vb["death"][0]:
                findings.append(Finding("ERROR", "chronology", f"person:{pid}", f"Begrafenis ({vb['burial'][1]}) ligt vóór overlijden ({vb['death'][0]})."))
            elif (vb["burial"][0] - vb["death"][1]).days > 30:
                findings.append(Finding("WARNING", "chronology", f"person:{pid}", "Begrafenis ligt meer dan 30 dagen na overlijden."))

        start_b = vb.get("birth") or vb.get("baptism")
        end_b = vb.get("death") or vb.get("burial")
        if start_b and end_b:
            if end_b[1] < start_b[0]:
                findings.append(Finding("ERROR", "chronology", f"person:{pid}", f"Overlijden/begrafenis ({end_b[1]}) ligt vóór geboorte/doop ({start_b[0]})."))
            elif (end_b[0] - start_b[1]).days / 365.25 > 110:
                findings.append(Finding("ERROR", "chronology", f"person:{pid}", "Onrealistische levensduur (> 110 jaar)."))

        ap = p.get("active_period") or {}
        fm = parse_date_bounds(ap.get("first_mention"))
        lm = parse_date_bounds(ap.get("last_mention"))
        if fm and lm and fm[0] > lm[1]:
            findings.append(Finding("ERROR", "chronology", f"person:{pid}", f"active_period ongeldig: first_mention ({ap['first_mention']}) > last_mention ({ap['last_mention']})."))

        # Check all linked events fall within plausible lifespan
        for ev in events_by_person.get(pid, []):
            eb = parse_event_date(ev)
            if not eb:
                continue
            if start_b and ev.get("event_type") not in ("birth", "baptism") and eb[1] < start_b[0]:
                findings.append(
                    Finding("ERROR", "chronology", f"person:{pid}", f"Event '{ev['id']}' ({eb[1]}) ligt vóór geboorte/doop ({start_b[0]}).")
                )
            if end_b and ev.get("event_type") not in ("death", "burial", "will", "property") and eb[0] > end_b[1]:
                findings.append(
                    Finding("WARNING", "chronology", f"person:{pid}", f"Event '{ev['id']}' ({eb[0]}) ligt na overlijden/begrafenis ({end_b[1]}).")
                )

        # Parent relationships validation + status conflict checks
        proven_fathers: list[str] = []
        proven_mothers: list[str] = []
        for par in p.get("parents") or []:
            par_id = par.get("person_id")
            role = par.get("role")
            status = par.get("status")
            cid = par.get("claim_id")

            if status not in VALID_STATUSES:
                findings.append(Finding("ERROR", "schema", f"person:{pid}", f"Ongeldige ouder-status '{status}' voor ouder '{par_id}'."))
            if role not in ("father", "mother"):
                findings.append(Finding("ERROR", "schema", f"person:{pid}", f"Ongeldige ouder-rol '{role}' (verwacht 'father' of 'mother')."))
            if par_id not in persons:
                findings.append(Finding("ERROR", "schema", f"person:{pid}", f"Verwijst naar onbekende ouder '{par_id}'."))

            check_source_refs(f"person:{pid}->parent:{par_id}", status, par.get("sources"), sources, findings)

            if status == "proven_primary":
                if role == "father":
                    proven_fathers.append(par_id)
                elif role == "mother":
                    proven_mothers.append(par_id)

            if cid:
                if cid not in claims:
                    findings.append(Finding("ERROR", "schema", f"person:{pid}", f"Ouderrelatie verwijst naar onbekende claim_id '{cid}'."))
                else:
                    cl_status = claims[cid].get("status")
                    if status == "proven_primary" and cl_status in ("conflict", "hypothesis"):
                        findings.append(
                            Finding(
                                "ERROR",
                                "status_conflict",
                                f"person:{pid}",
                                f"Ouderrelatie naar '{par_id}' staat op 'proven_primary', maar claim '{cid}' staat op '{cl_status}'.",
                            )
                        )
                    elif status != cl_status:
                        findings.append(
                            Finding(
                                "WARNING",
                                "status_conflict",
                                f"person:{pid}",
                                f"Statusverschil tussen ouderrelatie naar '{par_id}' ('{status}') en claim '{cid}' ('{cl_status}').",
                            )
                        )
            elif status == "conflict":
                findings.append(
                    Finding("ERROR", "status_conflict", f"person:{pid}", f"Ouderrelatie naar '{par_id}' met status 'conflict' moet een claim_id bevatten.")
                )

            # Check if pair has an open conflict claim while link claims proven_primary
            if par_id and status == "proven_primary":
                cids = conflict_pairs.get(frozenset([pid, par_id]), [])
                if cids:
                    findings.append(
                        Finding(
                            "ERROR",
                            "status_conflict",
                            f"person:{pid}",
                            f"Ouderrelatie naar '{par_id}' staat op 'proven_primary' ondanks open conflictclaim(s): {cids}.",
                        )
                    )

        if len(set(proven_fathers)) > 1:
            findings.append(Finding("ERROR", "status_conflict", f"person:{pid}", f"Meerdere proven_primary vaders gedetecteerd: {proven_fathers}."))
        if len(set(proven_mothers)) > 1:
            findings.append(Finding("ERROR", "status_conflict", f"person:{pid}", f"Meerdere proven_primary moeders gedetecteerd: {proven_mothers}."))

        # Spouses validation
        for sp in p.get("spouses") or []:
            sp_status = sp.get("status")
            sp_id = sp.get("person_id")
            cid = sp.get("claim_id")
            if sp_status not in VALID_STATUSES:
                findings.append(Finding("ERROR", "schema", f"person:{pid}", f"Ongeldige partner-status '{sp_status}'."))
            if sp_id is not None and sp_id not in persons:
                findings.append(Finding("ERROR", "schema", f"person:{pid}", f"Partner verwijst naar onbekende persoon '{sp_id}'."))
            if cid and cid not in claims:
                findings.append(Finding("ERROR", "schema", f"person:{pid}", f"Partnerrelatie verwijst naar onbekende claim_id '{cid}'."))
            if sp_status == "conflict" and not cid:
                findings.append(Finding("ERROR", "status_conflict", f"person:{pid}", "Partnerrelatie met status 'conflict' moet een claim_id bevatten."))
            check_source_refs(f"person:{pid}->spouse:{sp.get('name', sp_id)}", sp_status, sp.get("sources"), sources, findings)

    # Parent-child cross-person chronology
    for pid, p in persons.items():
        child_start = vital_bounds[pid].get("birth") or vital_bounds[pid].get("baptism")
        if not child_start:
            continue
        for par in p.get("parents") or []:
            par_id = par.get("person_id")
            if par_id not in persons or par.get("status") == "conflict":
                continue
            par_start = vital_bounds[par_id].get("birth") or vital_bounds[par_id].get("baptism")
            par_death = vital_bounds[par_id].get("death") or vital_bounds[par_id].get("burial")
            role = par.get("role")
            if par_start:
                if par_start[0] >= child_start[1]:
                    findings.append(
                        Finding("ERROR", "chronology", f"person:{pid}", f"Ouder '{par_id}' ({par_start[0]}) is geboren/gedoopt op of na kind '{pid}' ({child_start[1]}).")
                    )
                else:
                    min_age = (child_start[0] - par_start[1]).days / 365.25
                    max_age = (child_start[1] - par_start[0]).days / 365.25
                    if max_age < 14:
                        findings.append(
                            Finding("ERROR", "chronology", f"person:{pid}", f"Ouder '{par_id}' was jonger dan 14 jaar bij geboorte/doop van '{pid}'.")
                        )
                    max_limit = 52 if role == "mother" else 80
                    if min_age > max_limit:
                        findings.append(
                            Finding("WARNING", "chronology", f"person:{pid}", f"Ouder '{par_id}' ({role}) was ouder dan {max_limit} jaar bij geboorte/doop van '{pid}'.")
                        )
            if par_death:
                grace_days = 0 if role == "mother" else 300
                if (child_start[0] - par_death[1]).days > grace_days:
                    findings.append(
                        Finding("ERROR", "chronology", f"person:{pid}", f"Ouder '{par_id}' ({role}) overleed/werd begraven ({par_death[1]}) vóór geboorte/doop van '{pid}' ({child_start[0]}).")
                    )

    validate_parent_generation_consistency(persons, findings)
    detect_parent_cycles(persons, findings)


def run_validation(
    project_root: Path,
    data_dir: Path | None = None,
    include_private: bool = False,
) -> tuple[dict[str, int], list[Finding]]:
    ddir = data_dir or (project_root / "data")
    findings: list[Finding] = []

    sources = load_collection(ddir / "sources", findings, "sources")
    events = load_collection(ddir / "events", findings, "events")
    claims = load_collection(ddir / "claims", findings, "claims")
    persons = load_collection(ddir / "persons", findings, "persons")

    if include_private:
        priv_dir = ddir / "private"
        for sub, target in (
            ("sources", sources),
            ("events", events),
            ("claims", claims),
            ("persons", persons),
        ):
            sub_dir = priv_dir / sub
            if sub_dir.is_dir():
                extra = load_collection(sub_dir, findings, f"private/{sub}")
                for rec_id, rec in extra.items():
                    if rec_id in target:
                        findings.append(
                            Finding("ERROR", "schema", rec_id, f"Dubbele ID '{rec_id}' in data/{sub} en data/private/{sub}.")
                        )
                    else:
                        target[rec_id] = rec

    backlog_ids: set[str] = set()
    backlog_path = project_root / "research" / "research_backlog.yaml"
    if backlog_path.is_file():
        try:
            bdata = yaml.safe_load(backlog_path.read_text(encoding="utf-8")) or {}
            for item in bdata.get("items") or []:
                if isinstance(item, dict) and item.get("id"):
                    backlog_ids.add(item["id"])
        except Exception as exc:
            findings.append(Finding("ERROR", "schema", "research_backlog.yaml", f"Ongeldige YAML in backlog: {exc}"))

    for pid, person in persons.items():
        validate_evidence_status(person, f"person:{pid}", findings)
        for idx, parent in enumerate(person.get("parents") or []):
            parent_id = parent.get("person_id") if isinstance(parent, dict) else idx
            validate_evidence_status(parent, f"person:{pid}->parent:{parent_id}", findings)
        for idx, spouse in enumerate(person.get("spouses") or []):
            if isinstance(spouse, dict):
                spouse_id = spouse.get("person_id") or spouse.get("name") or idx
            else:
                spouse_id = idx
            validate_evidence_status(spouse, f"person:{pid}->spouse:{spouse_id}", findings)

    for eid, event in events.items():
        validate_evidence_status(event, f"event:{eid}", findings)
    for cid, claim in claims.items():
        validate_evidence_status(claim, f"claim:{cid}", findings)

    validate_sources(sources, project_root, findings)
    validate_events(events, persons, sources, findings)
    validate_claims(claims, persons, sources, backlog_ids, findings)
    validate_persons_and_chronology(persons, events, sources, claims, findings)

    counts = {
        "sources": len(sources),
        "events": len(events),
        "claims": len(claims),
        "persons": len(persons),
        "errors": sum(1 for f in findings if f.severity == "ERROR"),
        "warnings": sum(1 for f in findings if f.severity == "WARNING"),
        "conflicts": sum(1 for f in findings if f.severity == "CONFLICT"),
    }
    return counts, findings


def main() -> None:
    parser = argparse.ArgumentParser(description="Valideer het Springorum YAML-datamodel")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent), help="Projectroot (standaard: bovenliggende map van scripts/)")
    parser.add_argument("--data-dir", default=None, help="Optioneel afwijkend pad naar data/")
    parser.add_argument(
        "--include-private",
        action="store_true",
        help="Valideer ook optionele privé-YAML's in data/private/ (buiten Git) samen met data/",
    )
    parser.add_argument("--strict", action="store_true", help="Exitcode 1 bij waarschuwingen")
    parser.add_argument("--fail-on-conflicts", action="store_true", help="Exitcode 1 bij openstaande status='conflict' bevindingen")
    parser.add_argument("--json", action="store_true", help="Output als JSON")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    ddir = Path(args.data_dir).resolve() if args.data_dir else None
    counts, findings = run_validation(root, ddir, include_private=args.include_private)

    if args.json:
        print(json.dumps({"counts": counts, "findings": [asdict(f) for f in findings]}, indent=2, ensure_ascii=False))
    else:
        print("=== SPRINGORUM DATAVALIDATIE ===")
        print(f"Projectroot: {root}")
        print(
            f"Geladen:     {counts['persons']} personen, {counts['events']} gebeurtenissen, "
            f"{counts['sources']} bronnen, {counts['claims']} claims"
        )
        print(
            f"Resultaat:   {counts['errors']} fouten | {counts['warnings']} waarschuwingen | "
            f"{counts['conflicts']} open bronconflicten"
        )
        if findings:
            print()
            for sev in ("ERROR", "WARNING", "CONFLICT"):
                group = [f for f in findings if f.severity == sev]
                if not group:
                    continue
                print(f"--- {sev} ({len(group)}) ---")
                for f in group:
                    print(f"  [{f.category}] {f.entity}: {f.message}")

    if counts["errors"] > 0:
        sys.exit(1)
    if args.strict and counts["warnings"] > 0:
        sys.exit(1)
    if args.fail_on_conflicts and counts["conflicts"] > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
