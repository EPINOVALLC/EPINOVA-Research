# MCCM v3.0 Case Package — United States–Cuba

**Case ID:** `MCCM-2026-US-CUBA-01` | **Cutoff:** 2026-12-26  
**Status:** BEST_ESTIMATE_BASELINE_V1 / PARTIAL VALIDATION  
**Framework:** MCCM schema 3.0.0 + frozen MCCM-35 core 2.3.4 + NBNS 2.1

## Quantitative baseline

- All **35/35 mechanisms** now have numeric best estimates, plausible low/high bounds, confidence, unit scope, evidence IDs and rationale.
- **MCEA = 0.5615**, plausible sensitivity range **0.4657–0.6577**.
- System-state vector: **Π 0.562 | CTL 0.56 | FNC 0.26 | REC 0.43 | GS 0.49**.
- SFC and OPT are actor-specific: U.S. and Cuba values are kept separate.
- The MCEA value is a risk-oriented composite, **not** a probability of war or an estimate that an attack will occur.

## Key observed benchmarks

2025 energy import dependence is derived as 4.66/8.05 = **57.89%**. S&P Global CAS reports 13.7m barrels crude imports in 2025, with Venezuela 61%, Mexico 25%, Russia 10%, Algeria 4%. The 2026 record shows severe interruption but also Russian and Venezuelan cargoes in March; Pemex's SEC filing shows 0.9 thousand bpd products and no crude volume in its Jan-Sep 2026 Cuba disclosure.

CEEC reports only one-third of electricity demand met in H1 2026, 22-hour average daily outages for affected circuits and June average deficit of 1,203 MW. ONEI international visitor data indicate a 67% Jan-Nov year-over-year drop. Sherritt reported mining/processing stopped at end-Q2 and no Q3 finished nickel/cobalt production.

## Files

- `case_config.json`: case/version and scoring configuration.
- `evidence_ledger.json`: 26 sources and provenance.
- `benchmark_observations.json`: numerical benchmarks and derived ratios.
- `event_ledger.json`: 20 canonical events and state observations.
- `nbns_relations.json`: six external/bilateral relations with estimates.
- `mechanism_status.csv`: all 35 mechanism estimates and MCEA values.
- `actor_capacity.json`: actor-specific NEC, SFC and OPT estimates.
- `system_state.json`: MCEA and seven-dimensional outputs.
- `scoring_method.md`: case-specific anchor scale, formula, bounds and limits.
- `score_case.py`: reproducible calculation.
- `validate_case.py`: structural and evidence-link validation.

## Run

```bash
python score_case.py
python validate_case.py
```

Passing validation checks structure and arithmetic only, not external validity, causal attribution, inter-coder reliability, or predictive accuracy.
