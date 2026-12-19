# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Classical toy prototype for space quantum software concepts.

Satellite network, paired-latent ("entanglement metaphor") links, routing,
radiation noise, propagation delay, ground-station carriers, observer control.
This is NOT quantum mechanics, NOT a quantum computer, NOT satellite hardware,
and makes no claim about real entanglement, spaceflight, or communications.
All "quantum" words are software-metaphor labels for classical correlations.
"""
import numpy as np

N = 24
T = 30
EVENT_THETA = 0.55


def target_pattern(n=N):
    """Four alternating sectors around the ring."""
    idx = np.arange(n)
    return np.where((idx // (n // 4)) % 2 == 0, 1.0, -1.0)


def adjacency(topology="mesh", n=N, failed=()):
    A = np.zeros((n, n))
    if topology == "isolated":
        pass
    elif topology == "ring":
        for i in range(n):
            A[i, (i - 1) % n] = A[i, (i + 1) % n] = 1
    elif topology == "mesh":
        for i in range(n):
            for d in (1, 3):
                A[i, (i - d) % n] = A[i, (i + d) % n] = 1
    elif topology == "star":
        A[0, 1:] = A[1:, 0] = 1
    elif topology == "line":
        for i in range(n - 1):
            A[i, i + 1] = A[i + 1, i] = 1
    else:
        raise ValueError(topology)
    for f in failed:
        A[f, :] = 0
        A[:, f] = 0
    return A


def carrier_mask(layout="scattered", f=0.17, n=N, rng=None):
    k = int(round(f * n))
    mask = np.zeros(n, dtype=bool)
    if k == 0:
        return mask
    if layout == "scattered":  # evenly spaced ground-station carriers
        idx = (2 + np.arange(k) * n // k) % n
    elif layout == "clustered":
        idx = np.arange(k)
    elif layout == "junction":  # sector-boundary junctions
        bounds = [0, n // 4, n // 2, 3 * n // 4]
        idx = np.array([bounds[i % 4] + (i // 4) for i in range(k)]) % n
    elif layout == "random":
        idx = rng.choice(n, size=k, replace=False)
    else:
        raise ValueError(layout)
    mask[np.unique(idx)] = True
    return mask


def simulate(seed=0, topology="mesh", routing="neighbour", delay=0,
             sigma=0.03, f=0.17, layout="scattered", knowing=True,
             pair_latent=0.0, observer=False, proxy=False, failed=(),
             fail_step=None, beta=1.4, k_pin=3.0, G=0.5, c_res=0.05,
             inertia=0.5, self_gain=1.0, n=N, steps=T):
    """One classical run. Observer is read-only: toggling it changes nothing."""
    rng = np.random.default_rng(seed)
    h = np.ones(n)  # mission pattern
    h_pin = -np.ones(n) if proxy else h  # proxy pins ordered-wrong pattern
    carriers = carrier_mask(layout, f, n, rng)
    x = rng.normal(0, 0.3, n)
    x_prev = x.copy()
    hist = [x.copy()]
    cryst_hist = []
    A = adjacency(topology, n)
    A_fail = adjacency(topology, n, failed=failed)
    for t in range(steps):
        A_t = A_fail if (fail_step is not None and t >= fail_step) else A
        deg = A_t.sum(axis=1)
        x_delayed = hist[max(0, len(hist) - 1 - delay)]
        if routing == "neighbour":
            routed = np.where(deg > 0, (A_t @ x_delayed) / np.maximum(deg, 1), 0.0)
        elif routing == "global":
            routed = np.full(n, x_delayed.mean())
        elif routing == "random":
            perm = rng.permutation(n)
            routed = np.where(deg > 0, (A_t @ x_delayed[perm]) / np.maximum(deg, 1), 0.0)
        else:
            raise ValueError(routing)
        # Non-oracle broadcast: carriers emit only their own current state.
        bcast = float(x[carriers].mean()) if (knowing and carriers.any()) else 0.0
        # Radiation noise; paired satellites share a latent component.
        eta_ind = rng.normal(0, 1, n)
        if pair_latent > 0:
            half = n // 2
            shared = rng.normal(0, 1, half)
            eta_pair = np.concatenate([shared, shared])
            eta = sigma * (np.sqrt(1 - pair_latent) * eta_ind
                           + np.sqrt(pair_latent) * eta_pair)
        else:
            eta = sigma * eta_ind
        # Broadcast carries sign information only through carrier states:
        # a uniform field scaled by carrier fraction (non-oracle).
        field = (self_gain * x + beta * routed
                 + k_pin * carriers * h_pin
                 + (G * carriers.mean() * bcast if knowing else 0.0)
                 - 4 * c_res * h)
        x_new = np.tanh(field + inertia * (x - x_prev)) + eta
        x_prev, x = x, x_new
        hist.append(x.copy())
        cryst_hist.append(float(np.mean(np.abs(x - h) < 0.20)))
    cryst = cryst_hist[-1]
    event = 0
    latency = None
    for t in range(len(cryst_hist) - 1):
        if cryst_hist[t] >= EVENT_THETA and cryst_hist[t + 1] >= EVENT_THETA:
            event = 1
            latency = t + 1
            break
    order = float(np.abs(x.mean()))
    return {"cryst": cryst, "event": event, "latency": latency,
            "order": order, "x": x, "carriers": int(carriers.sum())}


def chsh_classical(seed=0, m=8000):
    """Shared-latent classical pair model. Saturates |S|<=2, never violates."""
    rng = np.random.default_rng(seed)
    lam = rng.uniform(0, 2 * np.pi, m)
    def outcome(angle, sign=1):
        return sign * np.sign(np.cos(angle - lam) + 1e-12)
    a, a2 = 0.0, np.pi / 2
    b, b2 = np.pi / 4, 3 * np.pi / 4
    E = lambda x, y: float(np.mean(outcome(x) * outcome(y, -1)))
    S = E(a, b) - E(a, b2) + E(a2, b) + E(a2, b2)
    return {"S": S, "E_pi_4": E(a, b), "m": m}
