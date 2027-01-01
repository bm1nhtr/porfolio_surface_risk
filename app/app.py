import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

# Streamlit starts in app/, so the project root must be on the import path.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
  sys.path.insert(0, str(ROOT))

from src.curvature import analyze_hessian, compute_hessian
from src.directions import analyze_directions, directional_derivative
from src.report import risk_report
from src.sensitivities import compute_partial_derivatives
from src.surface import create_evaluation_grid, portfolio_value


st.set_page_config(page_title="Portfolio Risk Surface", layout="wide")
st.title("Portfolio Risk Surface")
st.caption(
    "V(S1, S2) = w1*S1 + w2*S2 + k*sin(S1/20)*cos(S2/20). "
    "Change the prices in the sidebar. The tabs show the surface, "
    "the local slope, the curvature, and the Taylor estimate of a move."
)

with st.sidebar:
  st.header("Prices and holdings")
  s1_star = st.number_input("Start S1", value=100.0, step=1.0)
  s2_star = st.number_input("Start S2", value=100.0, step=1.0)
  s1_new = st.number_input("New S1", value=110.0, step=1.0)
  s2_new = st.number_input("New S2", value=95.0, step=1.0)
  w1 = st.number_input("Shares w1", value=100.0, step=1.0)
  w2 = st.number_input("Shares w2", value=80.0, step=1.0)
  k = st.number_input("Interaction k", value=50.0, step=1.0)
  range_size = st.slider("Grid range", min_value=10, max_value=80, value=40)

report = risk_report(s1_star, s2_star, s1_new, s2_new, w1, w2, k)
d1, d2 = compute_partial_derivatives(s1_star, s2_star, w1, w2, k)
H = compute_hessian(s1_star, s2_star, k)
eigenvalues, eigenvectors = analyze_hessian(H)

top_left, top_right = st.columns(2)
top_left.metric("V at start", f"{float(report['value']):.2f}")
top_right.metric("Steepest rate", f"{float(report['max_rate']):.2f}")
bottom_left, bottom_right = st.columns(2)
bottom_left.metric("dV/dS1", f"{float(d1):.2f}")
bottom_right.metric("dV/dS2", f"{float(d2):.2f}")

tab_surface, tab_local, tab_curve, tab_move = st.tabs(
    ["Surface", "Directions", "Curvature", "Move"]
)

with tab_surface:
  S1, S2, V = create_evaluation_grid(
      s1_star, s2_star, range_size=range_size, num_points=80, w1=w1, w2=w2, k=k
  )
  phi = V - (w1 * S1 + w2 * S2)

  left, right = st.columns(2)
  with left:
    fig, ax = plt.subplots(figsize=(6.2, 5.0))
    mesh = ax.pcolormesh(S1, S2, V, shading="auto", cmap="viridis")
    contours = ax.contour(S1, S2, V, levels=10, colors="white", linewidths=0.7)
    ax.clabel(contours, fmt="%.0f", fontsize=7)
    ax.scatter([s1_star], [s2_star], color="red", s=28, zorder=3, label="start")
    ax.scatter([s1_new], [s2_new], color="orange", s=28, zorder=3, label="new")
    ax.set_xlabel("S1")
    ax.set_ylabel("S2")
    ax.set_title("Portfolio value and contours")
    ax.legend(loc="upper left")
    fig.colorbar(mesh, ax=ax, label="V")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
  with right:
    fig, ax = plt.subplots(figsize=(6.2, 5.0))
    mesh = ax.pcolormesh(
        S1, S2, phi, shading="auto", cmap="RdBu", vmin=-abs(k), vmax=abs(k)
    )
    ax.scatter([s1_star], [s2_star], color="black", s=28, zorder=3)
    ax.set_xlabel("S1")
    ax.set_ylabel("S2")
    ax.set_title("What phi adds")
    fig.colorbar(mesh, ax=ax, label="phi")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

with tab_local:
  rows = analyze_directions(s1_star, s2_star, w1, w2, k)
  st.dataframe(
      [
          {
              "Direction": row["name"],
              "Vector": f"({float(row['direction'][0]):.2f}, {float(row['direction'][1]):.2f})",
              "D_u V": round(float(row["D_u_V"]), 2),
          }
          for row in rows
      ],
      width="stretch",
      hide_index=True,
  )

  angles = np.arange(0, 361)
  rates = [
      directional_derivative(
          s1_star,
          s2_star,
          (np.cos(np.radians(angle)), np.sin(np.radians(angle))),
          w1,
          w2,
          k,
      )
      for angle in angles
  ]
  steepest = float(np.degrees(np.arctan2(d2, d1)) % 360)

  fig, ax = plt.subplots(figsize=(10.5, 4.2))
  ax.plot(angles, rates, color="#2a78d6", linewidth=2)
  ax.axhline(0, color="#999999", linewidth=0.8)
  ax.axvline(steepest, color="#c0392b", linewidth=1.1)
  ax.set_xticks(range(0, 361, 45))
  ax.set_xticklabels(["E", "NE", "N", "NW", "W", "SW", "S", "SE", "E"])
  ax.set_xlabel("Direction of the move")
  ax.set_ylabel("Rate of change of V")
  ax.set_title("Directional derivative around the start point")
  ax.grid(True, color="#e5e5e5")
  fig.tight_layout()
  st.pyplot(fig)
  plt.close(fig)
  st.caption(
      f"The gradient points at {steepest:.1f} degrees. "
      "The peak of the curve is the steepest rate. "
      "Zeros are the contour directions."
  )

with tab_curve:
  c1, c2 = st.columns(2)
  with c1:
    st.subheader("Hessian")
    st.dataframe(H, width="stretch")
  with c2:
    st.subheader("Principal curvatures")
    st.write(f"lambda 1 = {float(eigenvalues[0]):.4f}")
    st.write(f"lambda 2 = {float(eigenvalues[1]):.4f}")
    st.write(
        f"direction 1 = ({float(eigenvectors[0, 0]):.3f}, {float(eigenvectors[1, 0]):.3f})"
    )
    st.write(
        f"direction 2 = ({float(eigenvectors[0, 1]):.3f}, {float(eigenvectors[1, 1]):.3f})"
    )

  S1, S2, V = create_evaluation_grid(
      s1_star, s2_star, range_size=range_size, num_points=80, w1=w1, w2=w2, k=k
  )
  fig, ax = plt.subplots(figsize=(6.4, 5.2))
  ax.contour(S1, S2, V, levels=10, colors="#9bb7d4")
  ax.scatter([s1_star], [s2_star], color="black", s=28, zorder=3)
  scale = range_size * 0.35
  for idx, color, label in [(0, "#c0392b", "lambda 1"), (1, "#1f7a4d", "lambda 2")]:
    vx, vy = float(eigenvectors[0, idx]), float(eigenvectors[1, idx])
    ax.annotate(
        "",
        xy=(s1_star + scale * vx, s2_star + scale * vy),
        xytext=(s1_star, s2_star),
        arrowprops=dict(arrowstyle="->", color=color, lw=2),
    )
    ax.text(s1_star + scale * vx, s2_star + scale * vy, label, color=color)
  ax.set_aspect("equal")
  ax.set_xlabel("S1")
  ax.set_ylabel("S2")
  ax.set_title("Eigenvector directions")
  fig.tight_layout()
  st.pyplot(fig)
  plt.close(fig)

with tab_move:
  st.write(
      f"Move from ({s1_star:.1f}, {s2_star:.1f}) to ({s1_new:.1f}, {s2_new:.1f})."
  )
  true_change = float(report["true_change"])
  linear_change = float(report["linear_change"])
  quadratic_change = float(report["quadratic_change"])
  st.dataframe(
      [
          {"Quantity": "True change", "Value": round(true_change, 2)},
          {"Quantity": "Linear change", "Value": round(linear_change, 2)},
          {"Quantity": "Quadratic change", "Value": round(quadratic_change, 2)},
          {"Quantity": "Linear error", "Value": round(true_change - linear_change, 2)},
          {"Quantity": "Quadratic error", "Value": round(true_change - quadratic_change, 2)},
      ],
      width="stretch",
      hide_index=True,
  )
  st.caption(
      "Linear change is the tangent-plane prediction. "
      "Quadratic change adds the Hessian correction. "
      "The smaller error is the better local estimate for this move."
  )
