#!/usr/bin/env python3
"""Structural, evidence-link and arithmetic validator for U.S.–Cuba MCCM case."""
from __future__ import annotations
import csv,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
def load(n): return json.loads((HERE/n).read_text(encoding="utf-8"))
def main():
 cfg=load("case_config.json"); ev=load("evidence_ledger.json")
 event=load("event_ledger.json")["events"]; rels=load("nbns_relations.json")["relations"]
 state=load("system_state.json"); src={s["source_id"] for s in ev["sources"]}
 rows=list(csv.DictReader((HERE/"mechanism_status.csv").open(encoding="utf-8-sig",newline="")))
 errors=[]
 if cfg["framework"]["schema_version"]!="3.0.0" or cfg["framework"]["frozen_core_version"]!="2.3.4": errors.append("Framework version mismatch")
 if len(rows)!=35 or len({r["code"] for r in rows})!=35: errors.append("MCCM-35 must contain exactly 35 unique codes")
 for r in rows:
  try:
   x,lo,hi,cf=map(float,[r["raw_best_estimate"],r["lower_bound"],r["upper_bound"],r["confidence"]])
   if not 0<=lo<=x<=hi<=1 or not 0<=cf<=1: errors.append("Invalid numerical range/confidence: "+r["code"])
  except Exception: errors.append("Missing numeric score: "+r.get("code","?"))
  for sid in r["evidence_ids"].split(";"):
   if sid not in src: errors.append(f"{r['code']} missing source {sid}")
 for e in event:
  for sid in e.get("source_ids",[]):
   if sid not in src: errors.append(f"{e['event_id']} missing source {sid}")
  if e.get("time_resolved") is False and e.get("analytical_day") is not None: errors.append(f"{e['event_id']} unresolved time assigned daily bin")
 for rel in rels:
  for sid in rel.get("evidence_ids",[]):
   if sid not in src: errors.append(f"{rel['relation_id']} missing source {sid}")
 by={r["code"]:float(r["raw_best_estimate"]) for r in rows}
 if abs(by["ESNRI"]-by["ESNDI"]*by["SRBT"])>1e-4: errors.append("ESNRI must equal ESNDI × SRBT")
 if state["mcea"]["count_scored"]!=35 or state["mcea"]["missing_numeric_scores"]!=0: errors.append("MCEA completeness mismatch")
 if state["scalar_composite"] is not None: errors.append("Do not emit universal scalar composite")
 result={"sources":len(src),"events":len(event),"relations":len(rels),"mechanisms":len(rows),"errors":errors,"status":"PASS" if not errors else "FAIL"}
 print(json.dumps(result,ensure_ascii=False,indent=2))
 return 1 if errors else 0
if __name__=="__main__": raise SystemExit(main())
