import numpy as np
from . import parameters as params 

def probability_density(psi:np.ndarray) -> np.ndarray:
    """This is the application of Born Ruke: |psi(x, y)|^2"""
    return np.abs(psi)**2

def total_probability(
        psi: np.ndarray, 
        dx: float= params.dx,
        dy: float= params.dy,
) -> float:
    """This is to check the normalization where the integral of |psi|^2 dxdy ≈ 1.0"""
    return float(np.sum(probability_density(psi))*dx*dy)

def transmission_deflection(
        psi: np.ndarray,
        X:np.ndarray = params.X,
        x_split: float=0.0,
        dx:float=params.dx,
        dy:float=params.dy,
)-> tuple[float, float]:
    """
    Computing both the transmitted and reflected probability fractions
    relatove to x_split which is typically the barrier center
    """
    prob= probability_density(psi)
    cell_area = dx*dy

    transmitted=float(np.sum(prob[X>x_split]) * cell_area)
    reflected = float(np.sum(prob[X<x_split]) * cell_area)
    return transmitted, reflected

def expectation_position(
    psi: np.ndarray,
    X: np.ndarray = params.X,
    Y: np.ndarray = params.Y,
    dx: float = params.dx,
    dy: float = params.dy,
) -> tuple[float, float]:
    """Expectation values (<x>, <y>)."""
    prob = probability_density(psi)
    cell_area = dx * dy

    exp_x = float(np.sum(X * prob) * cell_area)
    exp_y = float(np.sum(Y * prob) * cell_area)
    return exp_x, exp_y


def expectation_energy(
    psi: np.ndarray,
    V: np.ndarray,
    dx: float = params.dx,
    dy: float = params.dy,
) -> tuple[float, float, float]:
    """
    Compute (<T>, <V>, <E>) where <E> = <T> + <V>.
    Evaluated using FFT for kinetic energy <T> = <k^2 / 2> in momentum space.
    """
    cell_area = dx * dy
    prob = probability_density(psi)

    # Potential energy in position space
    exp_V = float(np.sum(V * prob) * cell_area)

    # Kinetic energy in momentum space (with Parseval normalization)
    nx, ny = psi.shape
    kx = 2.0 * np.pi * np.fft.fftfreq(nx, d=dx)
    ky = 2.0 * np.pi * np.fft.fftfreq(ny, d=dy)
    KX, KY = np.meshgrid(kx, ky, indexing="ij")  # switch to "xy" if parameters.py uses "xy"
    K2 = KX**2 + KY**2

    psi_k = np.fft.fft2(psi)
    # Discrete Parseval factor: (dx * dy) / (nx * ny)
    exp_T = float(np.sum(0.5 * K2 * np.abs(psi_k) ** 2) * cell_area / (nx * ny))

    return exp_T, exp_V, exp_T + exp_V
