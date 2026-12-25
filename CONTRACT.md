# Backend ↔ Frontend Data Contract

This document defines the exact JSON/dictionary format passed between the Python backend (`backend/`) and the frontend (`frontend/`).

## 1. Input Parameters (Frontend → Backend)
What the backend receives to run a simulation:

```json
{
  "barrier_type": "square",     // "square", "double", or "gaussian"
  "barrier_height": 10.0,       // V0 (natural units)
  "barrier_width": 1.0,         // a
  "energy": 8.0,                // Initial kinetic energy of the wave packet
  "packet_width": 1.5,          // sigma (spatial spread)
  "x0": -10.0,                  // Initial wave packet position
  "t_max": 10.0,                // Total simulation time
  "n_frames": 100               // Number of time steps to return for animation
}
{
  "x": [ -20.0, -19.9, ... ],          // 1D list of spatial positions (length N)
  "V": [ 0.0, 0.0, 10.0, ... ],        // 1D list of potential values V(x) (length N)
  "t": [ 0.0, 0.1, 0.2, ... ],         // 1D list of saved timestamps (length n_frames)
  "psi_sq_history": [                  // 2D list: shape (n_frames, N)
    [ 0.0, 0.01, ... ],                // |psi(x, t_0)|^2
    [ 0.0, 0.02, ... ]                 // |psi(x, t_1)|^2
  ],
  "T": 0.24,                           // Final transmission probability (0 to 1)
  "R": 0.76                            // Final reflection probability (0 to 1)
}

### 3. Save, commit, and push
1. Press **`Cmd + S`** to save `CONTRACT.md`.
2. Run:
   ```bash
   git add CONTRACT.md
   git commit -m "docs: add backend-frontend data contract"
   git push

