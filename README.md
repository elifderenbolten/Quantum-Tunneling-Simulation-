# Quantum Tunneling Simulation

Teaching demo of quantum tunneling through a finite square barrier, for a 2nd-year physics course.

The **math lives in Python**. Visualization can sit on top of this package later (plots, or a browser view that consumes sampled ψ). Units use ħ = 1. The barrier is

\[
V(x) = V_0 \quad (0 < x < L), \qquad V(x) = 0 \text{ otherwise.}
\]

A unit wave comes in from the left. `solve_barrier` returns the reflected and transmitted amplitudes, the regime (`tunneling`, `over-barrier`, or `resonant` when \(E \approx V_0\)), and \(T\), \(R\).

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Use

```python
from tunneling import Params, sample_wave, solve_barrier

params = Params(E=1.0, V0=5.0, L=1.2, m=1.0)
sol = solve_barrier(params)
print(sol.regime, sol.T, sol.R)

grid = sample_wave(params, sol, x_min=-6, x_max=8, n=400)
# grid["x"], grid["re"], grid["im"], grid["dens"]
```

## Who owns what

Elif does the maths. Tarun does the visualization.

| Owner | Track | Code |
| --- | --- | --- |
| Elif | Scattering math and checks | `src/tunneling/`, `tests/` |
| Tarun | Plots or a browser view | anything that draws `sample_wave` |

Tarun should call `solve_barrier` and `sample_wave`. The matching stays in this package.
