# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from space_quantum import simulate, chsh_classical

ARMS = {
    "isolated": dict(topology="isolated"), "ring": dict(topology="ring"),
    "mesh": dict(), "star": dict(topology="star"),
    "clustered": dict(layout="clustered"), "junction": dict(layout="junction"),
    "f0": dict(f=0), "knowing_off": dict(knowing=False),
    "rad_high": dict(sigma=0.30), "rad_mid": dict(sigma=0.12),
    "delay3": dict(delay=3), "delay8": dict(delay=8),
    "global": dict(routing="global"), "random": dict(routing="random"),
    "pair": dict(pair_latent=0.8), "proxy": dict(proxy=True),
    "mesh_fail": dict(failed=(0,), fail_step=5),
    "star_fail": dict(topology="star", failed=(0,), fail_step=5),
}


def run_split(base, n=96):
    out = {}
    for name, kw in ARMS.items():
        rs = [simulate(seed=base + i, **kw) for i in range(n)]
        out[name] = {
            "cryst": float(np.mean([r["cryst"] for r in rs])),
            "event": float(np.mean([r["event"] for r in rs])),
            "order": float(np.mean([r["order"] for r in rs])),
        }
    a = simulate(seed=base)
    b = simulate(seed=base, observer=True)
    out["_observer_diff"] = float(np.max(np.abs(a["x"] - b["x"])))
    out["_chsh"] = chsh_classical(base)
    return out


def claims_v010(s):
    m = s["mesh"]["cryst"]
    return {
        "Q1": m > s["isolated"]["cryst"] + 0.15,
        "Q2": m > s["ring"]["cryst"] + 0.05,
        "Q3": m > s["clustered"]["cryst"] + 0.15,
        "Q4": s["junction"]["cryst"] > m + 0.05,
        "Q5": s["f0"]["cryst"] < 0.05 and s["f0"]["event"] < 0.10,
        "Q6": m - s["knowing_off"]["cryst"] >= 0.10,
        "Q7": m - s["rad_high"]["cryst"] >= 0.10,
        "Q8": m - s["delay8"]["cryst"] >= 0.08,
        "Q9": m > s["global"]["cryst"] + 0.08,
        "Q10": m > s["random"]["cryst"] + 0.03,
        "Q11": s["pair"]["cryst"] - m >= 0.05,
        "Q12": s["proxy"]["order"] > 0.90 and s["proxy"]["cryst"] < 0.05,
        "Q13": s["mesh_fail"]["cryst"] > s["star_fail"]["cryst"] + 0.15,
        "Q14": s["_observer_diff"] == 0.0 and 1.90 <= abs(s["_chsh"]["S"]) <= 2.05
               and -0.55 <= s["_chsh"]["E_pi_4"] <= -0.45,
    }


def claims_v020(s):
    """Corrected laws: junction ~ scattered; pair latent = correlation, no gain."""
    c = claims_v010(s)
    c["Q4"] = abs(s["junction"]["cryst"] - s["mesh"]["cryst"]) <= 0.05
    c["Q11"] = abs(s["pair"]["cryst"] - s["mesh"]["cryst"]) <= 0.03
    return c


def main(version, bases, claim_fn):
    splits = {}
    for label, base in bases.items():
        s = run_split(base)
        cl = claim_fn(s)
        splits[label] = {"arms": s, "claims": cl,
                         "passed": int(sum(cl.values())), "total": len(cl)}
        print(label, splits[label]["passed"], "/", len(cl),
              {k: round(v["cryst"], 3) for k, v in s.items() if not k.startswith("_")})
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
                lines.append(f"- {name}: cryst {v['cryst']:.3f} event {v['event']:.3f} order {v['order']:.3f}")
        lines.append(f"- FAILs kept: {[k for k, v in sp['claims'].items() if not v]}")
        lines.append("")
    with open(f"results_v{version}.md", "w") as fh:
        fh.write("\n".join(lines))
