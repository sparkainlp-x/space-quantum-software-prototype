# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)

# Preregistration v0.3.0 — scaling / phase / routing / dose / failure

Classical toy only; no quantum, satellite, or spaceflight claim.
Frozen before scored seeds. Pilot seeds 910000+/920000+ disclosed, unscored.
Scored: primary 7100000+, robustness 7200000+, 96 seeds/arm/split, paired.
Metric: final cryst = mean(|x-1| < 0.20); event >= 0.55 sustained 2 steps.

Arms: n = 12/24/48/96/192 at fixed carrier fraction f=0.17; fixed k=4
carriers at n=48/96; dose f = 0.08/0.12/0.17/0.25/0.33/0.50;
phase sigma x delay grid sigma in {0.03,0.30,0.60}, delay in {0,8,12};
routing neighbour/global at delay 0/8; failure mesh k=6/12 contiguous,
star hub k=1, scattered k=4 fail_step 0/10/29; line/ring/isolated controls.

Claims (bars frozen):
- S1 scale plateau: |cryst(n96) - cryst(n24)| <= 0.08
- S2 bigger is better: cryst(n192) > cryst(n24) + 0.05
- S3 fixed-carrier dilution: cryst(k4, n96) < cryst(n24) - 0.20
- S4 dose threshold: event(f=0.25) >= 0.90
- S5 dose monotonic: cryst(f=0.33) >= cryst(f=0.25) - 0.02
- S6 phase superadditive: combined sigma0.30+delay8 drop exceeds sum of
  single drops by > 0.02
- S7 phase monotone: cryst(sigma0.60, delay12) < cryst(sigma0.30, delay8)
  < cryst(sigma0.03, delay0), each step >= 0.03
- S8 routing under delay: neighbour(delay8) > global(delay8) + 0.03
- S9 routing gap shrinks: [neighbour-global] at delay8 < gap at delay0
- S10 failure resilience: mesh(k6) > star(hub fail) + 0.15
- S11 graceful degradation: mesh(k12) > isolated + 0.10
- S12 early failure worse: fail_step0 < fail_step29 - 0.05 (scattered k4)
- S13 topology beyond degree: line > ring + 0.02 (both degree ~2)
- S14 controls: observer diff == 0.0, CHSH |S| in [1.90, 2.05],
  E(pi/4) in [-0.55, -0.45], f=0 cryst < 0.05

FAILs stay FAIL forever; corrected laws get fresh seeds in v0.4.0.
