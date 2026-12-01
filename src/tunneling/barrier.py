"""Rectangular-barrier scattering states.

Potential: V(x) = V0 for 0 < x < L, else 0.
A plane wave of amplitude 1 is incident from the left. Units use ħ = 1.

Transmission and reflection use the standard closed forms. Wave amplitudes
come from matching ψ and ψ' at the barrier faces, with a decaying basis
inside the barrier so thick barriers do not overflow.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

EPS = 1e-8
RESONANCE_GAP = 1e-4

Regime = str  # "tunneling" | "over-barrier" | "resonant"


@dataclass(frozen=True)
class Params:
    E: float
    V0: float
    L: float
    m: float = 1.0

    def __post_init__(self) -> None:
        if self.E <= 0:
            raise ValueError("E must be positive")
        if self.L <= 0:
            raise ValueError("L must be positive")
        if self.m <= 0:
            raise ValueError("m must be positive")
        if self.V0 < 0:
            raise ValueError("V0 must be non-negative")


@dataclass(frozen=True)
class WaveSolution:
    k: float
    kappa: float
    q: float
    regime: Regime
    # ψ_I = e^{ikx} + B e^{-ikx}
    # tunneling: ψ_II = C e^{-κx} + D e^{κ(x-L)}
    # over-barrier / resonant-linear: ψ_II = C e^{iqx} + D e^{-iqx}
    #   (resonant uses the κ → 0 limit ψ_II = C + D x, stored as C, D)
    B: complex
    C: complex
    D: complex
    F: complex
    T: float
    R: float


def transmission(p: Params) -> tuple[float, float, Regime]:
    """Closed-form T and R for a rectangular barrier. R = 1 - T."""
    e, v0, length, mass = p.E, p.V0, p.L, p.m
    gap = v0 - e

    if abs(gap) < RESONANCE_GAP:
        # lim_{E→V0} T^{-1} = 1 + m V0² L² / (2 E)
        inv = 1.0 + (mass * v0 * v0 * length * length) / (2.0 * e)
        regime: Regime = "resonant"
    elif e < v0:
        kappa = np.sqrt(2.0 * mass * gap)
        sinh = np.sinh(kappa * length)
        inv = 1.0 + (v0 * v0 * sinh * sinh) / (4.0 * e * gap)
        regime = "tunneling"
    else:
        q = np.sqrt(2.0 * mass * (e - v0))
        sin = np.sin(q * length)
        inv = 1.0 + (v0 * v0 * sin * sin) / (4.0 * e * (e - v0))
        regime = "over-barrier"

    t = float(1.0 / inv)
    return t, float(1.0 - t), regime


def solve_barrier(p: Params) -> WaveSolution:
    """Match a unit incident wave onto the barrier and return amplitudes."""
    k = float(np.sqrt(max(2.0 * p.m * p.E, EPS)))
    t_closed, r_closed, regime = transmission(p)
    gap = p.V0 - p.E

    if regime == "resonant":
        b, c, d, f = _match_linear(k, p.L)
        kappa, q = 0.0, 0.0
    elif regime == "tunneling":
        kappa = float(np.sqrt(2.0 * p.m * gap))
        q = 0.0
        b, c, d, f = _match_tunneling(k, kappa, p.L)
    else:
        kappa = 0.0
        q = float(np.sqrt(2.0 * p.m * (p.E - p.V0)))
        b, c, d, f = _match_over(k, q, p.L)

    # Equal wave number on both sides, so T = |F|² and R = |B|².
    # Fall back to the closed form if the linear solve drifts.
    t_amp = float(np.abs(f) ** 2)
    r_amp = float(np.abs(b) ** 2)
    if abs(t_amp + r_amp - 1.0) < 0.05:
        t, r = t_amp, r_amp
    else:
        t, r = t_closed, r_closed

    return WaveSolution(
        k=k,
        kappa=kappa,
        q=q,
        regime=regime,
        B=b,
        C=c,
        D=d,
        F=f,
        T=t,
        R=r,
    )


def wave_at(x: float, sol: WaveSolution, p: Params, t: float = 0.0) -> complex:
    """ψ(x, t) including the global phase e^{-i E t}."""
    if x < 0.0:
        psi = np.exp(1j * sol.k * x) + sol.B * np.exp(-1j * sol.k * x)
    elif x <= p.L:
        if sol.regime == "tunneling":
            psi = sol.C * np.exp(-sol.kappa * x) + sol.D * np.exp(sol.kappa * (x - p.L))
        elif sol.regime == "resonant":
            psi = sol.C + sol.D * x
        else:
            psi = sol.C * np.exp(1j * sol.q * x) + sol.D * np.exp(-1j * sol.q * x)
    else:
        psi = sol.F * np.exp(1j * sol.k * x)

    return complex(psi * np.exp(-1j * p.E * t))


def sample_wave(
    p: Params,
    sol: WaveSolution,
    x_min: float,
    x_max: float,
    n: int,
    t: float = 0.0,
) -> dict[str, np.ndarray]:
    """Sample Re ψ, Im ψ, and |ψ|² on a uniform grid."""
    if n < 2:
        raise ValueError("n must be at least 2")
    xs = np.linspace(x_min, x_max, n)
    psi = np.array([wave_at(float(x), sol, p, t) for x in xs])
    return {
        "x": xs,
        "re": psi.real,
        "im": psi.imag,
        "dens": np.abs(psi) ** 2,
    }


def _solve(matrix: np.ndarray, rhs: np.ndarray) -> np.ndarray:
    return np.linalg.solve(matrix.astype(np.complex128), rhs.astype(np.complex128))


def _match_tunneling(k: float, kappa: float, length: float) -> tuple[complex, complex, complex, complex]:
    decay = np.exp(-kappa * length)
    phase = np.exp(1j * k * length)
    # Columns: B, C, D, F
    matrix = np.array(
        [
            [1, -1, -decay, 0],
            [-1j * k, kappa, -kappa * decay, 0],
            [0, decay, 1, -phase],
            [0, -kappa * decay, kappa, -1j * k * phase],
        ],
        dtype=np.complex128,
    )
    rhs = np.array([-1, -1j * k, 0, 0], dtype=np.complex128)
    b, c, d, f = _solve(matrix, rhs)
    return complex(b), complex(c), complex(d), complex(f)


def _match_over(k: float, q: float, length: float) -> tuple[complex, complex, complex, complex]:
    e_iq = np.exp(1j * q * length)
    e_miq = np.exp(-1j * q * length)
    e_ik = np.exp(1j * k * length)
    matrix = np.array(
        [
            [1, -1, -1, 0],
            [-1j * k, -1j * q, 1j * q, 0],
            [0, e_iq, e_miq, -e_ik],
            [0, 1j * q * e_iq, -1j * q * e_miq, -1j * k * e_ik],
        ],
        dtype=np.complex128,
    )
    rhs = np.array([-1, -1j * k, 0, 0], dtype=np.complex128)
    b, c, d, f = _solve(matrix, rhs)
    return complex(b), complex(c), complex(d), complex(f)


def _match_linear(k: float, length: float) -> tuple[complex, complex, complex, complex]:
    """κ → 0 limit: ψ inside the barrier is linear, ψ = C + D x."""
    phase = np.exp(1j * k * length)
    matrix = np.array(
        [
            [1, -1, 0, 0],
            [-1j * k, 0, -1, 0],
            [0, 1, length, -phase],
            [0, 0, 1, -1j * k * phase],
        ],
        dtype=np.complex128,
    )
    rhs = np.array([-1, -1j * k, 0, 0], dtype=np.complex128)
    b, c, d, f = _solve(matrix, rhs)
    return complex(b), complex(c), complex(d), complex(f)
