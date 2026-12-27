#!/usr/bin/env python3
"""Recompute MCCM-35 MCEA and realm means using case-estimate CSV."""
from __future__ import annotations
import csv, json
from pathlib import Path
HERE=Path(__file__).resolve().parent
INVERT={"LC","NSI","EET","SCI","WJC","DRI","MLI"}
REALMS={
 "I Situation & Perception":["ASSI","MSDI","SEG"],
 "II Escalation Dynamics":["PWPI","CEI","MDF","MRV","WIC"],
 "III Transmission":["DPCP","ISAI","ACI"],
 "IV Capability & Mobilization":["NEC","TDI","EMAI"],
 "V Structural Resilience":["LC","NSI","EET","SCI"],
 "VI Threshold & Control":["DFI","HTI"],
 "VII Rule & Institutional Order":["RCI","RFI","RPI","REI"],
 "VIII Normative, Uncertainty & Risk":["WJC","LUB","SRS","DRI"],
 "IX Narrative Warfare":["ACF","NPR","MLI","IDI"],
 "X External Strategic Node Dependency":["ESNDI","SRBT","ESNRI"]}
def main():
 rows=list(csv.DictReader((HERE/"mechanism_status.csv").open(encoding="utf-8-sig",newline="")))
 values={r["code"]:float(r["raw_best_estimate"]) for r in rows}
 lows={r["code"]:float(r["lower_bound"]) for r in rows}
 highs={r["code"]:float(r["upper_bound"]) for r in rows}
 conf={r["code"]:float(r["confidence"]) for r in rows}
 if len(rows)!=35 or len(values)!=35: raise SystemExit("MCCM-35 registry incomplete/duplicated")
 esnri=values["ESNDI"]*values["SRBT"]
 if abs(values["ESNRI"]-esnri)>1e-4: raise SystemExit("ESNRI formula mismatch")
 risk={c:(1-values[c] if c in INVERT else values[c]) for c in values}
 lo={c:(1-highs[c] if c in INVERT else lows[c]) for c in values}
 hi={c:(1-lows[c] if c in INVERT else highs[c]) for c in values}
 result={"MCEA":round(sum(risk.values())/35,4),"lower":round(sum(lo.values())/35,4),
 "upper":round(sum(hi.values())/35,4),"mean_coder_confidence":round(sum(conf.values())/35,2),
 "mechanisms":35,"inversion_set":sorted(INVERT),"ESNRI_recomputed":round(esnri,4),
 "realm_risk_means":{k:round(sum(risk[c] for c in cs)/len(cs),3) for k,cs in REALMS.items()},
 "interpretation":"Best-estimate sensitivity-bounded composite; not a probability or statistical confidence interval."}
 print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
