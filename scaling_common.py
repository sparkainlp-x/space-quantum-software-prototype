# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Scaling / phase / routing / dose / failure arms for v0.3.0 and v0.4.0."""
import json

import numpy as np

from space_quantum import simulate, chsh_classical

ARMS = {
    "n12": dict(n=12), "n24": dict(), "n48": dict(n=48),
    "n96": dict(n=96), "n192": dict(n=192),
    "k4_n48": dict(n=48, f=4 / 48), "k4_n96": dict(n=96, f=4 / 96),
    "f0": dict(f=0), "f08": dict(f=0.08), "f12": dict(f=0.12),
    "f25": dict(f=0.25), "f33": dict(f=0.33), "f50": dict(f=0.50),
    "sig30": dict(sigma=0.30), "delay8": dict(delay=8),
    "sig30_delay8": dict(sigma=0.30, delay=8),
    "sig60_delay12": dict(sigma=0.60, delay=12),
    "global0": dict(routing="global"),
    "global8": dict(routing="global", delay=8),
    "mesh_k6": dict(failed=tuple(range(6)), fail_step=5),
    "mesh_k12": dict(failed=tuple(range(12)), fail_step=5),
    "star_k1": dict(topology="star", failed=(0,), fail_step=5),
    "isolated": dict(topology="isolated"),
    "fail_early": dict(failed=(0, 6, 12, 18), fail_step=0),
    "fail_mid": dict(failed=(0, 6, 12, 18), fail_step=10),
    "fail_late": dict(failed=(0, 6, 12, 18), fail_step=29),
    "line": dict(topology="line"), "ring": dict(topology="ring"),
}


def run_split(base, nseeds=96):
    out = {}
    for name, kw in ARMS.items():
        rs = [simulate(seed=base + i, **kw) for i in range(nseeds)]
        out[name] = {
            "cryst": float(np.mean([r["cryst"] for r in rs])),
            "event": float(np.mean([r["event"] for r in rs])),
            "order": float(np.mean([r["order"] for r in rs])),
            "carriers": int(rs[0]["carriers"]),
        }
    a, b = simulate(seed=base), simulate(seed=base, observer=True)
    out["_observer_diff"] = float(np.max(np.abs(a["x"] - b["x"])))
    out["_chsh"] = chsh_classical(base)
    return out


def _c(s, name):
    return s[name]["cryst"]


def claims_v030(s):
    base = _c(s, "n24")
    drop_sig = base - _c(s, "sig30")
    drop_dly = base - _c(s, "delay8")
    drop_both = base - _c(s, "sig30_delay8")
    return {
        "S1": abs(_c(s, "n96") - base) <= 0.08,
        "S2": _c(s, "n192") > base + 0.05,
        "S3": _c(s, "k4_n96") < base - 0.20,
        "S4": s["f25"]["event"] >= 0.90,
        "S5": _c(s, "f33") >= _c(s, "f25") - 0.02,
        "S6": drop_both > drop_sig + drop_dly + 0.02,
        "S7": (_c(s, "sig30_delay8") < base - 0.03
               and _c(s, "sig60_delay12") < _c(s, "sig30_delay8") - 0.03),
        "S8": _c(s, "delay8") > _c(s, "global8") + 0.03,
        "S9": (_c(s, "delay8") - _c(s, "global8")) < (base - _c(s, "global0")),
        "S10": _c(s, "mesh_k6") > _c(s, "star_k1") + 0.15,
        "S11": _c(s, "mesh_k12") > _c(s, "isolated") + 0.10,
        "S12": _c(s, "fail_early") < _c(s, "fail_late") - 0.05,
        "S13": _c(s, "line") > _c(s, "ring") + 0.02,
        "S14": (s["_observer_diff"] == 0.0
                and 1.90 <= abs(s["_chsh"]["S"]) <= 2.05
                and -0.55 <= s["_chsh"]["E_pi_4"] <= -0.45
                and _c(s, "f0") < 0.05),
    }


def claims_v040(s):
    """Corrected laws; only FAILed v0.3.0 bars are replaced, rest repeated."""
    c = claims_v030(s)
    base = _c(s, "n24")
    drop_sig = base - _c(s, "sig30")
    drop_dly = base - _c(s, "delay8")
    drop_both = base - _c(s, "sig30_delay8")
    # Scale is a plateau, not bigger-is-better.
    c["S2"] = abs(_c(s, "n192") - base) <= 0.10
    # Dose has a layout dip: f=0.33 does not beat the f=0.25 threshold jump.
    c["S5"] = _c(s, "f33") <= _c(s, "f25") + 0.02 and _c(s, "f50") >= 0.90
    # Radiation x delay is subadditive (shared erosion, saturating).
    c["S6"] = drop_both < drop_sig + drop_dly - 0.02
    # Early scattered link removal helps in this toy (failed nodes keep
    # pins/carriers; only links are cut) -- failure timing is nonmonotone.
    c["S12"] = _c(s, "fail_early") > _c(s, "fail_late") + 0.05
    return c


def main(version, bases, claim_fn):
    splits = {}
    for label, base in bases.items():
        s = run_split(base)
        cl = claim_fn(s)
        splits[label] = {"arms": s, "claims": cl,
                         "passed": int(sum(cl.values())), "total": len(cl)}
        print(label, splits[label]["passed"], "/", len(cl),
              {k: round(v["cryst"], 3) for k, v in s.items()
               if not k.startswith("_")})
        print(" FAILs:", [k for k, v in cl.items() if not v],
              "observer", s["_observer_diff"], "CHSH", s["_chsh"])
    with open(f"results_v{version}.json", "w") as fh:
        json.dump(splits, fh, indent=2, sort_keys=True)
    lines = [f"# Results v{version} — classical toy, no quantum claim", ""]
    for label, sp in splits.items():
        lines.append(f"## {label}: {sp['passed']}/{sp['total']}")
        for name, v in sp["arms"].items():
            if name.startswith("_"):
                lines.append(f"- {name}: {v}")
            else:
                lines.append(
                    f"- {name}: cryst {v['cryst']:.3f} event {v['event']:.3f} "
                    f"order {v['order']:.3f} carriers {v['carriers']}")
        lines.append(f"- FAILs kept: {[k for k, v in sp['claims'].items() if not v]}")
        lines.append("")
    with open(f"results_v{version}.md", "w") as fh:
        fh.write("\n".join(lines))
