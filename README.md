# Quantum-Tunneling-Simulation-
# Quantum Tunneling Simulation

A collaborative simulation exploring the 1D quantum tunneling effect by numerically solving the Time-Dependent Schrödinger Equation (TDSE).

## Team & Architecture
* **Backend (Physics & Solver):** `src/` and `tests/` — Python numerical engine computing wave packet evolution, probability densities, and transmission/reflection coefficients.
* **Frontend (Visualization & UI):** `frontend/` *(to be added by Tarun)* — consumes the backend simulation outputs for interactive visualization.

## Project Structure

```text
Quantum-Tunneling-Simulation-/
├── README.md
├── requirements.txt
├── .gitignore
├── src/                    # Backend physics & numerical solver
│   ├── __init__.py
│   ├── parameters.py       # Physical constants (natural units ħ = m = 1) and grid setup
│   ├── potentials.py       # Barrier definitions (free particle, square, double, Gaussian)
│   ├── wavefunctions.py    # Initial normalized Gaussian wave packet generation
│   ├── solver.py           # Numerical TDSE time-evolution engine
│   └── observables.py      # Normalization checks, T/R coefficients, expectation values
├── tests/                  # Backend unit tests
│   └── test_solver.py      # Probability conservation and barrier physics validation
└── frontend/               # Visualization & UI (Tarun)

