import math
import streamlit as st
from water_jug import solve  # Imports directly from water_jug.py

st.set_page_config(page_title="Water Jug AI Search Visualizer", layout="wide")


def render_jug_html(label, current, capacity, target):
    fill_pct = (current / capacity * 100) if capacity > 0 else 0
    is_goal = current == target
    border_color = "#2ecc71" if is_goal else "#246A6D"
    water_color = "#2ecc71" if is_goal else "#3498db"

    return f"""
    <div style="text-align:center; font-family:sans-serif;">
        <div style="font-weight:600; margin-bottom:8px; font-size:16px;">{label}</div>
        <div style="
            width: 110px;
            height: 200px;
            border: 4px solid {border_color};
            border-top: none;
            border-radius: 0 0 14px 14px;
            margin: 0 auto;
            position: relative;
            background: rgba(255,255,255,0.04);
            overflow: hidden;
        ">
            <div style="
                position: absolute;
                bottom: 0;
                width: 100%;
                height: {fill_pct}%;
                background: {water_color};
                transition: height 0.35s ease;
            "></div>
            <div style="
                position: relative;
                z-index: 2;
                line-height: 200px;
                font-weight: bold;
                font-size: 18px;
                text-shadow: 0 1px 3px rgba(0,0,0,0.6);
            ">{current}L / {capacity}L</div>
        </div>
        <div style="margin-top:6px; font-size:13px; color:{'#2ecc71' if is_goal else '#888'};">
            {'Target Reached!' if is_goal else f'Remaining: {capacity - current}L'}
        </div>
    </div>
    """


st.sidebar.header("Configuration")
cap_a = st.sidebar.number_input("Jug A Capacity (L)", min_value=1, max_value=20, value=4)
cap_b = st.sidebar.number_input("Jug B Capacity (L)", min_value=1, max_value=20, value=3)
target = st.sidebar.number_input("Target Quantity (L)", min_value=1, max_value=20, value=2)
algo = st.sidebar.radio("Search Algorithm", ["BFS", "DFS"])

st.title("Water Jug Problem — State Space Search Visualizer")

is_solvable = (target <= max(cap_a, cap_b)) and (target % math.gcd(cap_a, cap_b) == 0)

if not is_solvable:
    st.error(
        f"No solution exists: Target ({target}L) must be ≤ max capacity ({max(cap_a, cap_b)}L) "
        f"and divisible by gcd({cap_a}, {cap_b}) = {math.gcd(cap_a, cap_b)}."
    )
    st.stop()

bfs_res = solve(cap_a, cap_b, target, "BFS")
dfs_res = solve(cap_a, cap_b, target, "DFS")
active_res = bfs_res if algo == "BFS" else dfs_res
path = active_res["path"]

st.subheader("Algorithm Benchmark (BFS vs. DFS)")
col_m1, col_m2, col_m3, col_m4 = st.columns(4)
col_m1.metric("BFS Steps (Optimal)", len(bfs_res["path"]) - 1)
col_m2.metric("DFS Steps", len(dfs_res["path"]) - 1)
col_m3.metric(f"{algo} States Expanded", active_res["nodes_expanded"])
col_m4.metric(f"{algo} Time", f"{active_res['time_ms']} ms")

st.divider()

st.subheader(f"Step-by-Step State Transition ({algo})")
step = st.slider("Select Step", min_value=0, max_value=len(path) - 1, value=0)

(cur_a, cur_b), action_desc = path[step]
st.info(f"**Step {step} of {len(path) - 1}:** {action_desc}  →  State `({cur_a}, {cur_b})`")

jug_col1, jug_col2, trace_col = st.columns([1, 1, 1.5])

with jug_col1:
    st.markdown(render_jug_html("Jug A", cur_a, cap_a, target), unsafe_allow_html=True)

with jug_col2:
    st.markdown(render_jug_html("Jug B", cur_b, cap_b, target), unsafe_allow_html=True)

with trace_col:
    st.markdown("**Transition Log**")
    for idx, ((sa, sb), act) in enumerate(path):
        prefix = "👉 " if idx == step else "   "
        st.text(f"{prefix}Step {idx}: ({sa}, {sb}) — {act}")