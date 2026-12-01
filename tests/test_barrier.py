import numpy as np

from tunneling import Params, sample_wave, solve_barrier, transmission, wave_at


def test_thick_barrier_reflects():
    params = Params(E=1.0, V0=8.0, L=4.0, m=1.0)
    sol = solve_barrier(params)
    assert sol.regime == "tunneling"
    assert sol.T < 0.05
    assert abs(sol.R - 1.0) < 0.05
    assert abs(sol.R + sol.T - 1.0) < 0.02


def test_thinner_barrier_transmits_more():
    thick = solve_barrier(Params(E=4.0, V0=5.0, L=3.0))
    thin = solve_barrier(Params(E=4.0, V0=5.0, L=0.5))
    assert thin.T > thick.T
    assert abs(thin.R + thin.T - 1.0) < 0.02


def test_over_barrier_unitarity():
    sol = solve_barrier(Params(E=8.0, V0=3.0, L=2.0))
    assert sol.regime == "over-barrier"
    assert sol.T > 0.5
    assert abs(sol.R + sol.T - 1.0) < 0.02


def test_closed_form_matches_amplitudes():
    for params in (
        Params(E=1.0, V0=8.0, L=1.5),
        Params(E=4.0, V0=5.0, L=0.8),
        Params(E=6.0, V0=2.0, L=1.2),
        Params(E=3.0, V0=3.0, L=1.0),
    ):
        t_closed, r_closed, regime = transmission(params)
        sol = solve_barrier(params)
        assert sol.regime == regime
        assert abs(sol.T - t_closed) < 1e-6
        assert abs(sol.R - r_closed) < 1e-6


def test_wave_is_continuous_at_the_faces():
    params = Params(E=2.0, V0=5.0, L=1.4, m=1.0)
    sol = solve_barrier(params)
    for face in (0.0, params.L):
        left = wave_at(face - 1e-6, sol, params)
        right = wave_at(face + 1e-6, sol, params)
        assert abs(left - right) < 1e-4


def test_sample_density_is_finite():
    params = Params(E=1.5, V0=4.0, L=1.0)
    sol = solve_barrier(params)
    grid = sample_wave(params, sol, -4.0, 6.0, 80)
    assert grid["x"].shape == (80,)
    assert np.all(np.isfinite(grid["dens"]))
    assert np.max(grid["dens"]) > 0.0
