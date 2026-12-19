# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)

# Preregistration v0.2.0 — corrected laws (classical toy)

Frozen before scored seeds 6300000+ / 6400000+, 96 runs/arm/split.
Same 14 claims as v0.1.0 except two corrected laws; v0.1 FAILs stay FAIL forever:
- Q4 corrected: junction placement is equivalent to scattered,
  |junction - mesh| <= 0.05 (placement spread matters, exact junction does not).
- Q11 corrected: pair-latent correlation without gain,
  |pair - mesh| <= 0.03 (shared latent correlates noise, adds no crystallisation).
