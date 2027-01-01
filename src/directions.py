import numpy as np

from .sensitivities import compute_partial_derivatives


def directional_derivative(s1, s2, direction, w1=100, w2=80, k=50):
  """
  Rate of change of V at (s1, s2) along a chosen direction.

  The direction is first scaled to a unit vector u. Then
  D_u V = (dV/dS1)*u1 + (dV/dS2)*u2, which is the gradient dotted
  with u. The result is the slope of V along that unit step.

  Args:
      s1: Price of asset 1.
      s2: Price of asset 2.
      direction: Pair (d1, d2). Need not already have length 1.
      w1: Shares held in asset 1. Default 100.
      w2: Shares held in asset 2. Default 80.
      k: Amplitude of the interaction term. Default 50.

  Returns:
      Directional derivative, in portfolio-value units per unit price step.

  Raises:
      ValueError: If direction has length 0.
  """
  d1, d2 = direction
  magnitude = np.sqrt(d1**2 + d2**2)
  if magnitude == 0:
    raise ValueError("direction must be a non-zero vector")

  # Divide by the length so the rate is per unit of price, not per raw step.
  u1 = d1 / magnitude
  u2 = d2 / magnitude
  dV_dS1, dV_dS2 = compute_partial_derivatives(s1, s2, w1, w2, k)
  return dV_dS1 * u1 + dV_dS2 * u2


def analyze_directions(s1, s2, w1=100, w2=80, k=50):
  """
  Directional derivatives in five standard directions at (s1, s2).

  The five directions are East (1, 0), North (0, 1), Northeast (1, 1),
  Northwest (-1, 1), and the gradient itself. The gradient direction
  gives the largest rate, equal to the length of the gradient.

  Args:
      s1: Price of asset 1.
      s2: Price of asset 2.
      w1: Shares held in asset 1. Default 100.
      w2: Shares held in asset 2. Default 80.
      k: Amplitude of the interaction term. Default 50.

  Returns:
      List of five dicts, each with keys 'name', 'direction', and 'D_u_V'.
  """
  dV_dS1, dV_dS2 = compute_partial_derivatives(s1, s2, w1, w2, k)
  directions = [
      ("East (S1 up only)", (1, 0)),
      ("North (S2 up only)", (0, 1)),
      ("Northeast (both up)", (1, 1)),
      ("Northwest (S1 down, S2 up)", (-1, 1)),
      ("Gradient direction", (dV_dS1, dV_dS2)),
  ]

  results = []
  for name, direction in directions:
    results.append({
        "name": name,
        "direction": direction,
        "D_u_V": directional_derivative(s1, s2, direction, w1, w2, k),
    })
  return results
