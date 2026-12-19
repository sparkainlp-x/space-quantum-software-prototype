# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# %% [markdown]
# # Space Quantum Software Prototype — classical toy only
# Satellite network + paired-latent metaphor + routing + radiation + delay +
# ground carriers. No quantum mechanics, hardware, or spaceflight claim.
# %%
import numpy as np
from space_quantum import simulate, chsh_classical

for name, kw in [("mesh", {}), ("isolated", dict(topology="isolated")),
                 ("clustered", dict(layout="clustered")),
                 ("radiation", dict(sigma=0.30)), ("delay8", dict(delay=8)),
                 ("proxy", dict(proxy=True))]:
    rs = [simulate(seed=7000000 + i, **kw) for i in range(48)]
    print(name, "cryst", round(float(np.mean([r["cryst"] for r in rs])), 3),
          "event", round(float(np.mean([r["event"] for r in rs])), 3))
print("CHSH classical:", chsh_classical(7000000))
print("Observer diff:", float(np.max(np.abs(
    simulate(seed=1)["x"] - simulate(seed=1, observer=True)["x"]))))
