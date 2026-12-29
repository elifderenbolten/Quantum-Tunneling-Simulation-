from networkx import sigma
import numpy as np
from . import parameters as params

def gaussian_wavepacket_2D(
        X:np.ndarray = params.X,
        Y:np.ndarray = params.Y,
        x0: float = params.X0,
        y0: float = params.Y0,
        sigma_x: float = params.SIGMA_X,
        sigma_y: float = params.SIGMA_Y,
        kx0: float = params.KX0,
        ky0: float = params.KY0,
) -> np.ndarray:
        """
        Returns a 2D Gaussian wavepacket defined on the meshgrid (X,Y) with the following parameters:
        - x0, y0: center of the wavepacket
        - sigma_x, sigma_y: standard deviations in x and y directions
         - kx0, ky0: wavevector components in x and y directions
        """

        norm = 1.0 / np.sqrt(2.0 * np.pi * sigma_x * sigma_y)
        envelope= np.exp( -((X-x0)**2 / (4*(sigma_x)**2)) -((Y-y0)**2 / (4*(sigma_y)**2)))
        plane_wave= np.exp (1j * (kx0*X + ky0*Y) )

# Here, we set the general 2D Gaussian wave packet:
        psi= norm * envelope * plane_wave

#Renormalise numerically so total probability on the discrete grid == 1.0:
        dx= X[1,0] - X[0,0]
        dy= Y[0,1] - Y[0,0]
        total_prob= np.sum(np.abs(psi)**2)*dx*dy

        return psi / np.sqrt (total_prob)


