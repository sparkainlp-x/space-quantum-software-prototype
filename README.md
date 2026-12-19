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

## Scaling / phase / routing / dose / failure (v0.3.0-v0.4.0)

- v0.3.0: **11/14 + 10/14**, FAILs kept forever: dose not monotone
  (f=0.33 cryst 0.951 < f=0.25 cryst 1.000); radiation x delay not
  superadditive; early scattered failure not worse than late
  (0.752/0.738 vs 0.418/0.450); bigger-is-better failed robustness
  (n192-n24 = +0.046 < 0.05 bar).
- v0.4.0 corrected: **14/14 + 14/14**, reproduction byte-identical.
  Scale plateau at fixed carrier fraction: n24 0.530/0.532, n96
  0.516/0.503, n192 0.557/0.555; fixed k=4 carriers dilutes away
  (n96 cryst 0.050/0.048). Dose threshold jump at f=0.25 (cryst 1.000,
  event 1.000), layout dip at f=0.33 (0.944), recovery f=0.50 (1.000).
  Phase erosion subadditive: sigma0.30+delay8 cryst 0.217/0.233, drop
  less than sum of single drops; sigma0.60+delay12 falls to 0.138/0.147.
  Neighbour routing still beats global under delay8 (0.348/0.375 vs
  0.253/0.297), gap shrinks vs delay0. Mesh degrades gracefully
  (k6 0.416/0.410, k12 0.331/0.316) while star hub failure collapses to
  0.167. Line beats ring (0.444/0.442 vs 0.388/0.395) at similar degree.
  Early scattered link removal helps in this toy (0.766/0.764 vs late
  0.457/0.458) -- disclosure: failed nodes keep pins/carriers, only
  links are cut; not a claim that real failures help.

Law (toy): carrier fraction, not satellite count, sets the ceiling;
dose crosses a threshold, then layout matters; radiation and delay
share one saturating erosion; mesh survives, hubs do not.

## Run
```
python run_v010.py
python run_v020.py
python run_v030.py
python run_v040.py
python -m pytest test_space_quantum.py -q   # 12/12
python notebook.py
```

AGPL-3.0-only. Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP).
From Fredericton, disability-led. Measured. Not claimed.
