# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)

# Preregistration v0.4.0 — corrected scaling laws

Classical toy only; no quantum, satellite, or spaceflight claim.
Frozen before scored seeds. Scored: primary 7300000+, robustness 7400000+,
96 seeds/arm/split, paired. Same arms/metric as v0.3.0.
v0.3.0 FAILs stay FAIL forever (S5, S6, S12 both splits; S2 robustness).

Corrected claims (all other v0.3.0 bars repeated unchanged):
- S2' scale plateau: |cryst(n192) - cryst(n24)| <= 0.10
  (bigger is not reliably better at fixed carrier fraction)
- S5' dose layout dip: cryst(f=0.33) <= cryst(f=0.25) + 0.02 and
  cryst(f=0.50) >= 0.90 (threshold jump at f=0.25, dip, recovery)
- S6' phase subadditive: combined sigma0.30+delay8 drop is at least 0.02
  LESS than the sum of single drops (shared, saturating erosion)
- S12' early link removal helps: fail_step0 > fail_step29 + 0.05
  (scattered k4; failed nodes keep pins/carriers, only links are cut --
  a modelling disclosure, not a claim that real failures help)
