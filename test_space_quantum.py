# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from space_quantum import simulate, chsh_classical, adjacency, carrier_mask


def test_observer_exact_null():
    a, b = simulate(seed=7), simulate(seed=7, observer=True)
    assert np.max(np.abs(a["x"] - b["x"])) == 0.0


def test_no_carriers_no_crystal():
    rs = [simulate(seed=100 + i, f=0) for i in range(24)]
    assert np.mean([r["cryst"] for r in rs]) < 0.05


def test_mesh_beats_isolated_and_clustered():
    m = np.mean([simulate(seed=200 + i)["cryst"] for i in range(48)])
    iso = np.mean([simulate(seed=200 + i, topology="isolated")["cryst"] for i in range(48)])
    clu = np.mean([simulate(seed=200 + i, layout="clustered")["cryst"] for i in range(48)])
    assert m > iso + 0.15 and m > clu + 0.15


def test_proxy_ordered_wrong():
    rs = [simulate(seed=300 + i, proxy=True) for i in range(24)]
    assert np.mean([r["order"] for r in rs]) > 0.9
    assert np.mean([r["cryst"] for r in rs]) < 0.05


def test_radiation_and_delay_hurt():
    m = np.mean([simulate(seed=400 + i)["cryst"] for i in range(48)])
    rad = np.mean([simulate(seed=400 + i, sigma=0.30)["cryst"] for i in range(48)])
    dly = np.mean([simulate(seed=400 + i, delay=8)["cryst"] for i in range(48)])
    assert rad < m - 0.08 and dly < m - 0.05


def test_chsh_classical_bound():
    r = chsh_classical(42)
    assert 1.9 <= abs(r["S"]) <= 2.05 and -0.55 <= r["E_pi_4"] <= -0.45


def test_adjacency_degrees():
    assert adjacency("ring").sum(axis=1).min() == 2
    assert adjacency("mesh").sum(axis=1).min() == 4
    assert adjacency("isolated").sum() == 0


def test_carrier_layouts_dose_matched():
    for layout in ("scattered", "clustered", "junction"):
        assert carrier_mask(layout).sum() == 4


def _mean_cryst(base=500, nseeds=48, **kw):
    return float(np.mean([simulate(seed=base + i, **kw)["cryst"]
                          for i in range(nseeds)]))


def test_scale_plateau_and_dilution():
    # Fixed carrier fraction: n=96 stays near n=24; fixed k=4 dilutes away.
    assert abs(_mean_cryst(n=96) - _mean_cryst()) <= 0.10
    assert _mean_cryst(n=96, f=4 / 96) < _mean_cryst() - 0.20


def test_dose_threshold_jump():
    rs = [simulate(seed=600 + i, f=0.25) for i in range(48)]
    assert np.mean([r["event"] for r in rs]) >= 0.90
    assert _mean_cryst(base=600, f=0.08) < 0.25


def test_phase_subadditive():
    base = _mean_cryst(base=7300000, nseeds=96)
    drop = lambda **kw: base - _mean_cryst(base=7300000, nseeds=96, **kw)
    assert drop(sigma=0.30, delay=8) < drop(sigma=0.30) + drop(delay=8) - 0.02


def test_failure_resilience_and_timing():
    assert _mean_cryst(base=800, failed=tuple(range(6)), fail_step=5) > \
        _mean_cryst(base=800, topology="star", failed=(0,), fail_step=5) + 0.15
    # Disclosure: failed nodes keep pins/carriers, only links are cut.
    assert _mean_cryst(base=800, failed=(0, 6, 12, 18), fail_step=0) > \
        _mean_cryst(base=800, failed=(0, 6, 12, 18), fail_step=29) + 0.05
