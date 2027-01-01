from .curvature import compute_hessian
from .sensitivities import compute_partial_derivatives
from .surface import portfolio_value


def first_order_approximation(s1, s2, s1_star=100, s2_star=100, w1=100, w2=80, k=50):
  """
  First-order Taylor estimate of V at (s1, s2).

  V ≈ V* + (dV/dS1)* (S1 - S1*) + (dV/dS2)* (S2 - S2*)

  The value and the gradient are evaluated only at the expansion
  point (s1_star, s2_star). This is the tangent-plane approximation:
  it keeps the local slope and ignores curvature.

  Args:
      s1: Price of asset 1 at the point to approximate.
      s2: Price of asset 2 at the point to approximate.
      s1_star: Expansion price of asset 1. Default 100.
      s2_star: Expansion price of asset 2. Default 100.
      w1: Shares held in asset 1. Default 100.
      w2: Shares held in asset 2. Default 80.
      k: Amplitude of the interaction term. Default 50.

  Returns:
      Approximate portfolio value at (s1, s2).
  """
  V_star = portfolio_value(s1_star, s2_star, w1, w2, k)
  dV_dS1, dV_dS2 = compute_partial_derivatives(s1_star, s2_star, w1, w2, k)

  # Price moves measured from the expansion point.
  delta_s1 = s1 - s1_star
  delta_s2 = s2 - s2_star
  return V_star + dV_dS1 * delta_s1 + dV_dS2 * delta_s2


def second_order_approximation(s1, s2, s1_star=100, s2_star=100, w1=100, w2=80, k=50):
  """
  Second-order Taylor estimate of V at (s1, s2).

  Adds the quadratic Hessian term to the first-order approximation:

      (1/2) * [h11*(dS1)^2 + 2*h12*dS1*dS2 + h22*(dS2)^2]

  The Hessian is evaluated at the expansion point. This correction
  accounts for the local bend of the surface.

  Args:
      s1: Price of asset 1 at the point to approximate.
      s2: Price of asset 2 at the point to approximate.
      s1_star: Expansion price of asset 1. Default 100.
      s2_star: Expansion price of asset 2. Default 100.
      w1: Shares held in asset 1. Default 100.
      w2: Shares held in asset 2. Default 80.
      k: Amplitude of the interaction term. Default 50.

  Returns:
      Approximate portfolio value at (s1, s2).
  """
  H = compute_hessian(s1_star, s2_star, k)
  h11, h12, h22 = H[0, 0], H[0, 1], H[1, 1]
  delta_s1 = s1 - s1_star
  delta_s2 = s2 - s2_star

  # The mixed term appears twice in the quadratic form, so it carries a 2.
  quadratic_term = 0.5 * (
      h11 * delta_s1**2
      + 2 * h12 * delta_s1 * delta_s2
      + h22 * delta_s2**2
  )
  return first_order_approximation(s1, s2, s1_star, s2_star, w1, w2, k) + quadratic_term
