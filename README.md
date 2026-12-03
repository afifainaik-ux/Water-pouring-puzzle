# Water Jug Problem — AI State Space Search Visualizer

A Python implementation of the classic **Water Jug Problem** modeling two containers with fixed capacities `(cap_a, cap_b)` and solving for a target water quantity using **Breadth-First Search (BFS)** and **Depth-First Search (DFS)**, paired with an interactive **Streamlit** visualizer.

## Problem & State Representation
- **State:** `(a, b)` where `a` is water in Jug A (`0 <= a <= cap_a`) and `b` is water in Jug B (`0 <= b <= cap_b`).
- **Initial State:** `(0, 0)`
- **Goal Condition:** `a == target` or `b == target`
- **Valid Actions:** Fill Jug A, Fill Jug B, Empty Jug A, Empty Jug B, Pour Jug A -> Jug B, Pour Jug B -> Jug A.
- **Solvability Check:** A target `T` (with `0 <= T <= max(cap_a, cap_b)`) is reachable iff `T == 0` or `T % gcd(cap_a, cap_b) == 0`.

## Project Structure
- `water_jug.py` — Core state-space transition logic, BFS/DFS solvers, solvability check, metrics (`steps`, `nodes_expanded`, `time_ms`), and interactive CLI.
- `app.py` — Streamlit web app with capacity/target controls, algorithm selector, step-by-step playback slider, animated jug levels, transition log, and BFS vs. DFS metrics.
- `requirements.txt` — Python dependencies.

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt