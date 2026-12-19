# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)

# Preregistration v0.1.0 — space quantum software prototype (classical toy)

Frozen before scored seeds. Pilot seeds 900000-900047 disclosed, used only to
choose a discriminating parameter regime. Scored: primary 6100000+, robustness
6200000+, 96 runs/arm/split, paired seeds across arms.
Model: 24 satellites, 30 steps, mission pattern +1, cryst = mean(|x-h|<0.20),
event = cryst>=0.55 sustained 2 steps. Classical toy only; no quantum claim.

Claims (must hold in BOTH splits):
- Q1 mesh cryst > isolated + 0.15
- Q2 mesh cryst > ring + 0.05
- Q3 scattered carriers > clustered + 0.15
- Q4 junction carriers > scattered + 0.05
- Q5 f=0: cryst < 0.05 and event rate < 0.10
- Q6 knowing=False drops cryst >= 0.10 vs mesh
- Q7 radiation sigma=0.30 drops cryst >= 0.10 vs mesh
- Q8 delay=8 drops cryst >= 0.08 vs mesh
- Q9 neighbour routing > global routing + 0.08
- Q10 neighbour routing > random routing + 0.03
- Q11 pair-latent (entanglement metaphor) gains cryst >= +0.05 vs mesh
- Q12 proxy: order > 0.90 and cryst < 0.05 (ordered-wrong trap)
- Q13 mesh hub-failure cryst > star hub-failure + 0.15
- Q14 observer diff exactly 0.0; CHSH |S| in [1.90, 2.05], E(pi/4) in [-0.55,-0.45]
