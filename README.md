# Space Quantum Software Prototype

Classical toy simulation only. No quantum mechanics, quantum computer,
satellite hardware, entanglement, or spaceflight claim. "Quantum" and
"entanglement" are software-metaphor labels for classical correlations.

Satellite network (24 nodes) + ground-station carriers + paired-latent links
+ routing + radiation noise + propagation delay + observer control.
Carriers emit only their own state (non-oracle broadcast).

## Measured (frozen preregistration, fresh seeds, 96/arm/split)

- v0.1.0: **12/14 + 12/14**, FAILs kept forever: junction carriers do NOT
  beat scattered (0.512/0.513 vs mesh 0.551/0.538); pair-latent gives no
  crystallisation gain (0.552/0.541 vs 0.551/0.538).
- v0.2.0 corrected: **14/14 + 14/14**, reproduction byte-identical.
  Mesh 0.491/0.504 > ring 0.351/0.373 > isolated 0.167; scattered >>
  clustered 0.196/0.207; knowing-off 0.304; radiation sigma=0.30 drops to
  0.330/0.333; delay=8 drops to 0.334/0.328; neighbour routing beats global
  and random; mesh survives hub failure 0.487/0.494 vs star 0.167;
  f=0 cryst 0.0; proxy ordered-wrong order>0.9, cryst 0.0;
  observer diff exactly 0.0; CHSH |S|=2.000 classical bound saturated,
  never violated, E(pi/4) approx -0.50 triangular.

Law (toy): connecting satellites and spreading ground carriers crystallises
the mission pattern; radiation and delay erode it; a hub helps until it
fails; paired-latent correlation adds no gain. Watching changes nothing.

## Run
```
python run_v010.py
python run_v020.py
python -m pytest test_space_quantum.py -q   # 8/8
python notebook.py
```

AGPL-3.0-only. Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP).
From Fredericton, disability-led. Measured. Not claimed.
