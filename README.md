# Water Jug Problem — AI Search Visualizer

Solves the Water Jug Problem for two jugs of capacities cap_a and cap_b using BFS and DFS state-space search, with a CLI and a Streamlit UI.

State and Rules
* State: (a, b), where a is water in Jug A and b is water in Jug B
* Start state: (0, 0)
* Goal state: a == target or b == target
* Actions: Fill Jug A, Fill Jug B, Empty Jug A, Empty Jug B, Pour Jug A to Jug B, Pour Jug B to Jug A
* Solvable check: target == 0 or target % gcd(cap_a, cap_b) == 0

Project Files
* water_jug.py: Core BFS/DFS search logic, solvability check, metrics, and CLI
* app.py: Interactive Streamlit app with step playback, jug visuals, and metrics
* requirements.txt: Lists streamlit

How to Run locally
* Install dependency: pip install -r requirements.txt
* Run CLI: python water_jug.py
* Run Streamlit app: streamlit run app.py

BFS vs DFS
* BFS uses a FIFO queue (deque) and gives the shortest step count
* DFS uses a LIFO stack (list) and explores deep branches first, not always in the fewest steps

Live App: https://water-pouring-puzzle.streamlit.app/
