import numpy as np
from . import parameters as params 

class SplitStepSolver:
    """2D TDSE solver using Split-Step Fourier"""

    def __init__(
        self, 
        psi: np.ndarray, 
        V: np.ndarray, 
        dx: float= params.dx, 
        dy: float=params.dy, 
        dt: float=params.dt,
    )-> None:
        self.psi= psi0.astype(np.complex128, copy=True)
        self.V= V.astype(float, copy=True)
        self.dx= dx
        self.dy= dy
        self.dt= dt

        nx,ny= psi0.shape

        #Building the 2D momentum space grid:
        kx= 2.0* np.pi * np.fft.fftfreq(nx, d=dx)
        ky= 2.0* np.pi * np.fft.fftfreq(ny, d=dy)
        KX,KY = np.meshgrid (kx, ky, indexing="ij")
        K2= KX**2 + KY**2

        #Time evolution Operators:
        self.U_V_half = np.exp(-0.5j *self.V * self.dt)
        self.U_K = np.exp(-0.5j*K2* self.dt)

    def step(self, n_steps: int =1 ) -> np.ndarray:
        """Advancing the wavefunction by n_steps time steps"""
        for _ in range(n_steps):
            self.psi *= self.U_V_half 
            psi_k = np.fft.fft2(self.psi)
            psi_k *= self.U_K
            self.psi = np.fft.ifft2(psi_k)
            self.psi *= self.U_V_half
        return self.psi 

    def probability_density(self) -> np.ndarray:
        """Returns |psi(x,y|^2 which is the probability density"""
        return np.abs(self.psi)**2

    def total_probability (self)-> float:
        """Checks normalization which we expect it to be ~1.0. """
        return float(np.sum(self.probability_density())*self.dx * self.dy )

