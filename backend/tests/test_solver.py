#1. Import all the libraries to test the backend 

import numpy as np 
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from src import parameters as params
from src.wavefunctions import gaussian_wavepacket_2D
from src.potentials import free_particle, vertical_barrier, double_slit
from src.solver import SplitStepSolver

#2. Initialize state and potential 
psi0= gaussian_wavepacket_2D()
V= vertical_barrier() #### Swap to vertical_barrier() or double_slit() once verified

solver = SplitStepSolver(psi0, V)

#3. Set up the plot
fig, ax = plt. subplots(figsize=(6,5))
prob= solver.probability_density()
img= ax.imshow(
    prob.T,
    extent=[params.X_MIN, params.X_MAX, params.Y_MIN, params.Y_MAX],
    origin="lower", 
    cmap="magma",
    vmin=0,
    vmax=np.max(prob)* 0.8,
)
ax.set_xlabel("x")
ax.set_ylabel("y")
title = ax.set_title(f"t = 0.00 | Total Prob = {solver.total_probability():.4f}")

############## Overlay barrier for the non-zero case ####################

if np.max(V)> 0:
    ax.contour (params.X, params.Y, V, levels=[np.max(V)*0.5], colors="cyan", alpha=0.6)


#Setup animation loop 
steps_per_frame= 5
x_barrier=0.0
right_mask= params.X > x_barrier 
def update(frame):
    solver.step(steps_per_frame)
    prob_density = solver.probability_density()
    img.set_data(solver.probability_density().T)
    t = (frame+1)* steps_per_frame * params.dt 
    total_prob = solver.total_probability()
    T= np.sum(prob_density[right_mask])*params.dx * params.dy
    R= 1.0-T
    print(f"t = {t:.2f} | Total = {total_prob:.4f} | T = {T:.4f} | R = {R:.4f}")
    title = ax.set_title(f"t = {t:.2f} | Total Prob = {solver.total_probability():.4f}")
    return[img, title]


anim = FuncAnimation(fig, update, frames=150, interval=30, blit=False)
plt.tight_layout()
plt.show()

