import math
import time
from collections import deque


def get_next_states(state, cap_a, cap_b):
    a, b = state
    transitions = []

    if a < cap_a:
        transitions.append(((cap_a, b), f"Fill Jug A ({cap_a}L)"))
    if b < cap_b:
        transitions.append(((a, cap_b), f"Fill Jug B ({cap_b}L)"))
    if a > 0:
        transitions.append(((0, b), "Empty Jug A"))
    if b > 0:
        transitions.append(((a, 0), "Empty Jug B"))
    if a > 0 and b < cap_b:
        amt = min(a, cap_b - b)
        transitions.append(((a - amt, b + amt), f"Pour {amt}L: Jug A → Jug B"))
    if b > 0 and a < cap_a:
        amt = min(b, cap_a - a)
        transitions.append(((a + amt, b - amt), f"Pour {amt}L: Jug B → Jug A"))

    return transitions


def solve(cap_a, cap_b, target, algorithm="BFS"):
    start_time = time.perf_counter()
    start = (0, 0)
    frontier = (
        deque([(start, [(start, "Initial state")])])
        if algorithm == "BFS"
        else [(start, [(start, "Initial state")])]
    )
    visited = {start}
    nodes_expanded = 0

    while frontier:
        current_state, path = (
            frontier.popleft() if algorithm == "BFS" else frontier.pop()
        )
        nodes_expanded += 1
        a, b = current_state

        if a == target or b == target:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            return {
                "path": path,
                "nodes_expanded": nodes_expanded,
                "states_visited": len(visited),
                "time_ms": round(elapsed_ms, 3),
            }

        neighbors = get_next_states(current_state, cap_a, cap_b)
        if algorithm == "DFS":
            neighbors = reversed(neighbors)

        for next_state, action in neighbors:
            if next_state not in visited:
                visited.add(next_state)
                frontier.append((next_state, path + [(next_state, action)]))

    return None


def prompt_int(label, min_val=1, max_val=50):
    while True:
        raw = input(f"{label} ({min_val}-{max_val}): ").strip()
        if raw.isdigit():
            val = int(raw)
            if min_val <= val <= max_val:
                return val
        print(f"Please enter a whole number between {min_val} and {max_val}.")


if __name__ == "__main__":
    jug_a_cap = prompt_int("Enter Jug A capacity (L)")
    jug_b_cap = prompt_int("Enter Jug B capacity (L)")
    goal = prompt_int(
        "Enter target quantity (L)",
        min_val=0,
        max_val=max(jug_a_cap, jug_b_cap),
    )
    algo = (
        input("Choose algorithm (BFS / DFS / BOTH) [default BOTH]: ")
        .strip()
        .upper()
        or "BOTH"
    )

    is_solvable = (goal == 0) or (goal % math.gcd(jug_a_cap, jug_b_cap) == 0)
    if not is_solvable:
        print(
            f"\nNo solution possible: {goal}L is not divisible by "
            f"gcd({jug_a_cap}, {jug_b_cap}) = {math.gcd(jug_a_cap, jug_b_cap)}."
        )
    else:
        if algo in ("BFS", "BOTH"):
            bfs_res = solve(jug_a_cap, jug_b_cap, goal, algorithm="BFS")
            print("\n=== BFS (Shortest Path) ===")
            print(
                f"Steps: {len(bfs_res['path']) - 1} | "
                f"Expanded: {bfs_res['nodes_expanded']} | "
                f"Time: {bfs_res['time_ms']} ms"
            )
            for idx, ((a, b), action) in enumerate(bfs_res["path"]):
                print(f"Step {idx}: {action:<28} -> State: ({a}, {b})")

        if algo in ("DFS", "BOTH"):
            dfs_res = solve(jug_a_cap, jug_b_cap, goal, algorithm="DFS")
            print("\n=== DFS ===")
            print(
                f"Steps: {len(dfs_res['path']) - 1} | "
                f"Expanded: {dfs_res['nodes_expanded']} | "
                f"Time: {dfs_res['time_ms']} ms"
            )
            for idx, ((a, b), action) in enumerate(dfs_res["path"]):
                print(f"Step {idx}: {action:<28} -> State: ({a}, {b})")