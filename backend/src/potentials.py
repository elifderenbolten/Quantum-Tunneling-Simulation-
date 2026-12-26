import numpy as np
from . import parameters as params

#1 
def free_particle(
        X: np.ndarray = params.X, 
        Y: np.ndarray = params.Y, 
) -> np.ndarray:
    """ Zero potential everywhere: V(x, y)=0

    This can be used as a control test for the 2D Split-Step Fourier solver. 
    When we have no barrier, the wavep packet must drift at a constantgroup velocity, spread out smoothly and keep
    total probability at 1.0. This makes it easy to verify the solver before adding barriers to the slit 
    which is where we would come across the diffraction patterns.

    """
    return np.zeros_like(X, dtype=float)

#2 

def vertical_barrier(
        X: np.ndarray= params.X,
        Y: np.ndarray = params.Y,
        x_center: float =0.0,
        width: float= 1.0,
        height: float = 10.0, 
    
)-> np.ndarray:

    """ A 2d vertical wall along y for classic quantum tunnelling

    This defines where the barrier wall sits. From the way we set up the limits, we get
                       - 0.5 < x_centre < +0.5 
    meaning that the width of the distance between two walls is 1 unit 
    """
    V= np.zeros_like(X, dtype=float)          # Represents empty free space between the vertical limits 
    mask= np.abs(X-x_center) <= (width/2.0)   # Checkes if every single point on the grid has x-coordinates within half a barrier witdth of x_center 
    V[mask] = height                          # Sets V=height for every point where x-coordinate is half a width within x_center 
    return V 

#3

def double_slit(
        X: np.ndarray = params.X, 
        Y: np.ndarray = params.Y, 
        x_center: float = 0.0, 
        width: float= 1.0, 
        height: float= 10.0,
        slit_width: float = 2.0,
        slit_separation: float = 6.0, 
) -> np.ndarray:
   """ A vertical barrier with two horizontal gaps for double-slit interference """ 
   V = np.zeros_like(X, dtype=float)

   wall= np.abs(X-x_center) <= (width/2.0)
   slit_1= np.abs (Y- (slit_separation/ 2.0)) <= (slit_width/2.0)
   slit_2= np.abs (Y+ (slit_separation/ 2.0)) <= (slit_width/2.0)

   V[wall & ~ (slit_1 | slit_2)] = height

   return V 
    