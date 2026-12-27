# MCCM v3.0 Case Package — United States–Cuba

**Case ID:** `MCCM-2026-US-CUBA-01`  
**Cutoff:** 2026-12-26  
**Status:** `IN PROGRESS / PARTIAL QUALITATIVE BASELINE`  
**Framework:** MCCM schema 3.0.0 + frozen MCCM-35 core 2.3.4 + NBNS 2.1

## Purpose

This is an additive, case-specific MCCM v3.0 implementation for the U.S.–Cuba pre-kinetic coercive crisis. It does not modify the MCCM white paper, the frozen 35-mechanism codebook, or any historical U.S.–Israel–Iran series.

The unit of analysis is an actor–node–function–direction–domain–time relation, linked to canonical events and state observations.

## Package files

- `case_config.json`: scope, version, time and coding rules.
- `evidence_ledger.json`: source register, publication dates, evidence tiers and claim status.
- `event_ledger.json`: canonical events/state observations with event-time provenance.
- `nbns_relations.json`: function-specific external-node and bilateral relations.
- `mechanism_status.csv`: all frozen 35 mechanisms and initial coding readiness. Numeric values are intentionally blank.
- `system_state.json`: qualitative seven-component state vector; no invented 0–1 values or scalar composite.
- `validate_case.py`: structural and evidence-link validator (Python standard library only).

## Initial assessment discipline

The current baseline records high provisional systemic pressure, elevated signaling without a verified hard-threshold breach, reported functional impairment, and incomplete evidence for reconstitution, strategic free capacity and optionality.

The vessel sighting on 2026-12-24 is recorded as a verified sighting with **unknown purpose**. Public remarks about talks are not treated as proof of an agreement or a decision to use force. China and Russia public statements are coded as diplomatic signals, not as mutual-defense commitments.

A date-only event is not assigned to an MCCM analytical day unless its event time can be resolved against the [12:00 ET, next-day 12:00 ET) window. Missing values are not zero.

## Run validation

From this directory:

```bash
python validate_case.py
```

A passing result validates schema and reference integrity only. It does not validate causal attribution, indicator calibration, inter-coder reliability, prediction or the substantive assessment.

## Next data requirements

1. Disaggregated Cuban energy imports by supplier, volume, product and month.
2. Electricity generation, outages, fuel inventories, water and hospital service continuity.
3. U.S. sanctions designations, implementation and third-country compliance by date.
4. Verified U.S./Cuban force-posture time series and official mission descriptions.
5. Representative public-opinion and narrative corpus with stable sampling.
6. U.S. and Cuban actor-specific capacity, reserves, commitments and regeneration data.
7. Detailed, corroborated record of bilateral negotiation positions and implementation.

## Provenance and limitations

Source claims remain attributed. U.S. executive-order allegations are recorded as official U.S. justifications, not independently verified findings. The Cuban GDP figure is an official forecast as reported by AFP, not a finalized national-accounts result. The package is a preliminary open-source baseline and must not be described as a complete audited dataset or a calibrated forecasting model.
