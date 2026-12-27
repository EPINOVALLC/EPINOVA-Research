# U.S.–Cuba MCCM Best-Estimate Scoring Method

**Case:** MCCM-2026-US-CUBA-01 | **Cutoff:** 2026-12-26  
**Schema:** MCCM v3.0.0 | **Frozen core:** v2.3.4 | **NBNS:** v2.1  
**Status:** Best-estimate baseline v1; external validation pending.

## 1. Scoring principle

MCCM v2.3.4 specifies normalized scores on 0.00–1.00 and requires a bounded event/state observation, evidence, coder rationale, and confidence. The codebook does not prescribe a universal numerical threshold table for every mechanism. This case therefore uses an explicitly versioned calibration. A numeric estimate is supplied whenever evidence or a defensible proxy supports one. A score of zero is used only for a defined mechanism that is not observed in the bounded case window; absence of a complete dataset is not automatically scored zero.

## 2. Case-specific anchors

For adverse/pressure mechanisms: 0.00 = no activation observed; 0.01–0.20 = low; 0.21–0.40 = limited; 0.41–0.60 = material/moderate; 0.61–0.80 = high; 0.81–1.00 = acute/system-wide.

For capacity/stability mechanisms, raw direction remains exactly as defined by the frozen codebook. Higher LC, NSI, EET, SCI, WJC, DRI and MLI means greater capacity/stability/coherence/restraint/legitimacy. They are inverted only when producing the historical risk-oriented MCEA composite.

These anchors are a case-specific expert-coding scale, not universal physical units or empirically calibrated thresholds.

## 3. MCEA calculation

Frozen inversion set: `{LC, NSI, EET, SCI, WJC, DRI, MLI}`.

Risk-oriented value `r_i = 1 - x_i` for the inversion set and `r_i = x_i` otherwise. ESNRI is derived, never guessed: `ESNRI = ESNDI × SRBT` for the same matched node/function/window. It is included as the 35th entry, consistent with the EPINOVA MCCM-35 equal-weight MCEA implementation.

`MCEA = mean(r_1 ... r_35)`

**Best estimate: 0.5615.**  
**Plausible sensitivity range: 0.4657–0.6577.**

The range is calculated by propagating the coded low/high bounds through the same transforms and equal-weight mean. It is not a statistical confidence interval and not the probability of war, invasion, regime collapse or military action.

## 4. Estimate vs confidence

- `raw_best_estimate`: central estimate of the mechanism state.
- `lower_bound` / `upper_bound`: plausible coding bounds based on evidence limits and alternative interpretations.
- `confidence`: coder confidence in the estimate, not event probability.
- `risk_oriented_value`: exact MCEA input after applying the frozen inversion rule.
- `estimate_class`: observed zero, best estimate, proxy estimate, low-confidence proxy, or derived.

Do not multiply scores by confidence or silently shrink estimates toward zero. Preserve low-confidence numeric values with explicit notes.

## 5. Unit of analysis

Primary unit: U.S.-directed coercive conflict system affecting the Cuban state/economic system, 2026-01-03 through 2026-12-26.
- NEC/TDI: U.S. usable coercive capability and deployment posture relevant to Cuba.
- EMAI/LC/NSI/EET: Cuban adaptation and affected economic/service network.
- SFC/OPT: actor-specific; United States and Cuba are never averaged together.
- ESNDI/SRBT/ESNRI: Cuba's external energy-supplier relation, anchored on Venezuela–Cuba crude and cross-checked against Mexico/Russia substitution.

## 6. Quantitative evidence anchors

- SIELAC 2026 country profile: 2025 total energy supply 8.05 Mtoe; domestic production 3.40 Mtoe; imports 4.66 Mtoe. Import dependence is derived as 4.66/8.05 = 57.89%.
- S&P Global CAS: 2025 crude imports 13.7m barrels; supplier shares Venezuela 61%, Mexico 25%, Russia 10%, Algeria 4%. CAS reported no crude cargoes Jan-Feb 2026; March cargoes from Venezuela and Russia show partial reconstitution.
- PEMEX SEC Form 6-K: Jan-Sep 2026 exports to Cuba were 0.9 thousand bpd petroleum products; no crude volume was reported in the Cuban subsidiary disclosure. This is PEMEX-specific, not total Cuban imports.
- CEEC Jan-Jun 2026: one-third of electricity demand met; average affected-circuit outages 22 hours/day; June average deficit 1,203 MW; about 50% sustained loss of available generation capacity.
- Tourism: ONEI figures reported Jan-Nov international visitors 537,828 vs 1,629,719 in 2025 (-67%).
- Sherritt Q3 2026 report: Cuban mining/processing ceased at end-Q2 due to fuel and input shortages; no finished nickel/cobalt output in Q3.
- UN coordinator transcript: humanitarian response reached 1.7m against 2m target; roughly 60% funding; WFP supports nearly 1m people regularly. Transcript is automatic and not an official UN record.
- U.S. posture: Reuters verified one ship sighting; SOUTHCOM describes exercises; Pentagon says routine readiness. Guantanamo's ~6,000 includes personnel, dependents and contractors. No public strike decision or validated troop surge count.

## 7. Anti-overclaim

1. MCEA is not a probability.
2. No kinetic events means MSDI, MDF and WIC are zero in this bounded U.S.–Cuba dyad/window; it does not mean there is no coercive crisis.
3. A ship sighting is not proof of imminent attack; do not inflate WIC/MDF.
4. Oil did not remain continuously and totally cut off: March cargo exceptions are documented.
5. The -12% GDP figure is the Cuban economy minister's forecast, not finalized national accounts; structural and policy causes are mixed.
6. State observations use actual measurement/coverage period; date-only events remain unresolved for daily coding.
7. Do not combine incompatible public-health estimates into a single audited national ratio.
