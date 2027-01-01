from .curvature import analyze_hessian, compute_hessian
from .directions import directional_derivative
from .sensitivities import compute_partial_derivatives
from .surface import portfolio_value
from .taylor import first_order_approximation, second_order_approximation


def risk_report(s1_star, s2_star, s1_new, s2_new, w1=100, w2=80, k=50):
  """
  Local risk summary for a move from the start prices to the new prices.

  The gradient, steepest rate, and curvatures are measured at the
  starting point. The three changes compare the true revaluation with
  the first-order and second-order Taylor predictions.

  max_rate uses the gradient as the direction, because the gradient
  is the direction of fastest increase. The destination prices are
  not a direction.

  Args:
      s1_star: Starting price of asset 1.
      s2_star: Starting price of asset 2.
      s1_new: New price of asset 1.
      s2_new: New price of asset 2.
      w1: Shares held in asset 1. Default 100.
      w2: Shares held in asset 2. Default 80.
      k: Amplitude of the interaction term. Default 50.

  Returns:
      dict with:
          value: V at the starting prices.
          gradient: (dV/dS1, dV/dS2) at the starting prices.
          max_rate: directional derivative along the gradient.
          curvatures: Hessian eigenvalues, largest magnitude first.
          true_change: V(new) - V(start).
          linear_change: change predicted by the first-order approximation.
          quadratic_change: change predicted by the second-order approximation.
  """
  value = portfolio_value(s1_star, s2_star, w1, w2, k)
  gradient = compute_partial_derivatives(s1_star, s2_star, w1, w2, k)
  max_rate = directional_derivative(s1_star, s2_star, gradient, w1, w2, k)

  H = compute_hessian(s1_star, s2_star, k)
  curvatures = analyze_hessian(H)[0]

  new_value = portfolio_value(s1_new, s2_new, w1, w2, k)
  first_value = first_order_approximation(s1_new, s2_new, s1_star, s2_star, w1, w2, k)
  second_value = second_order_approximation(s1_new, s2_new, s1_star, s2_star, w1, w2, k)

  return {
      "value": value,
      "gradient": gradient,
      "max_rate": max_rate,
      "curvatures": curvatures,
      "true_change": new_value - value,
      "linear_change": first_value - value,
      "quadratic_change": second_value - value,
  }
