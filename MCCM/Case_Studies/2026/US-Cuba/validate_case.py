#!/usr/bin/env python3
"""Validate the additive MCCM v3.0 U.S.–Cuba case package (stdlib only).

This validates structure and evidence-link integrity. It does NOT calculate
or imply empirically calibrated MCCM scores.
"""
from __future__ import annotations
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPECTED_CODES = {
    "ASSI","MSDI","SEG","PWPI","CEI","MDF","MRV","WIC","DPCP","ISAI","ACI",
    "NEC","TDI","EMAI","LC","NSI","EET","SCI","DFI","HTI","RCI","RFI","RPI",
    "REI","WJC","LUB","SRS","DRI","ACF","NPR","MLI","IDI","ESNDI","SRBT","ESNRI"
}

def load(name):
    with (HERE / name).open("r", encoding="utf-8") as f:
        return json.load(f)

def validate():
    config = load("case_config.json")
    evidence = load("evidence_ledger.json")
    events = load("event_ledger.json")
    relations = load("nbns_relations.json")
    state = load("system_state.json")

    errors, warnings = [], []
    source_ids = {x["source_id"] for x in evidence["sources"]}
    event_ids = {x["event_id"] for x in events["events"]}

    if config["framework"]["schema_version"] != "3.0.0":
        errors.append("Unexpected schema version.")
    if config["framework"]["frozen_core_version"] != "2.3.4":
        errors.append("Frozen core version must remain 2.3.4.")
    if len(source_ids) != len(evidence["sources"]):
        errors.append("Duplicate source_id.")
    if len(event_ids) != len(events["events"]):
        errors.append("Duplicate event_id.")

    for event in events["events"]:
        for sid in event.get("source_ids", []):
            if sid not in source_ids:
                errors.append(f"{event['event_id']}: missing source {sid}")
        if event.get("time_resolved") is False and event.get("analytical_day") is not None:
            errors.append(f"{event['event_id']}: unresolved event time must not have analytical_day.")
        if event.get("event_time_precision") in {"DATE_ONLY", "OBSERVATION_PERIOD"} and event.get("analytical_day") is not None:
            errors.append(f"{event['event_id']}: date-only/period record cannot be assigned a daily window without resolution.")

    for rel in relations["relations"]:
        for sid in rel.get("evidence_ids", []):
            if sid not in source_ids:
                errors.append(f"{rel['relation_id']}: missing source {sid}")
        if rel.get("confidence") is not None:
            warnings.append(f"{rel['relation_id']}: confidence populated; confirm human review record.")

    with (HERE / "mechanism_status.csv").open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    codes = [r["code"] for r in rows]
    if set(codes) != EXPECTED_CODES or len(codes) != 35:
        errors.append(f"Mechanism registry must contain exactly the frozen 35 codes; found {len(codes)}.")
    for r in rows:
        if r["numeric_value"].strip():
            errors.append(f"{r['code']}: initial baseline must leave numeric_value empty pending formal scoring.")
        if r["coding_state"] == "DERIVED_ONLY" and r["code"] != "ESNRI":
            warnings.append(f"{r['code']}: unexpected DERIVED_ONLY state; check codebook.")

    vector_codes = {x["component"] for x in state["vector"]}
    if vector_codes != {"Pi","CTL","FNC","REC","SFC","OPT","GS"}:
        errors.append("System-state vector must contain exactly Pi, CTL, FNC, REC, SFC, OPT and GS.")
    if state.get("scalar_composite") is not None:
        errors.append("This initial case package must not emit a scalar composite.")
    if any(x.get("numeric_value") is not None for x in state["vector"]):
        errors.append("Initial qualitative baseline must not invent numeric state values.")

    result = {
        "case_id": config["case_id"],
        "schema_version": config["framework"]["schema_version"],
        "sources": len(source_ids),
        "events": len(event_ids),
        "relations": len(relations["relations"]),
        "mechanisms": len(rows),
        "state_vector_components": len(state["vector"]),
        "errors": errors,
        "warnings": warnings,
        "status": "PASS_STRUCTURAL_VALIDATION" if not errors else "FAIL"
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if not errors else 1

if __name__ == "__main__":
    raise SystemExit(validate())
