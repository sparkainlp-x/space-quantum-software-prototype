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

# %% [markdown]
# ## Scaling / phase / dose / failure (v0.3.0 FAILs kept, v0.4.0 corrected)
# Fixed carrier fraction scales as a plateau; fixed carrier count dilutes;
# dose jumps at f=0.25; radiation x delay erosion is subadditive; mesh
# degrades gracefully while star collapses on hub failure.
# %%
for name, kw in [("n24", {}), ("n96", dict(n=96)), ("n192", dict(n=192)),
                 ("k4_n96", dict(n=96, f=4 / 96)), ("f25", dict(f=0.25)),
                 ("sig30_delay8", dict(sigma=0.30, delay=8)),
                 ("mesh_k12", dict(failed=tuple(range(12)), fail_step=5)),
                 ("star_hub_fail", dict(topology="star", failed=(0,),
                                        fail_step=5))]:
    rs = [simulate(seed=7100000 + i, **kw) for i in range(48)]
    print(name, "cryst", round(float(np.mean([r["cryst"] for r in rs])), 3),
          "event", round(float(np.mean([r["event"] for r in rs])), 3))
