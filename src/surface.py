import numpy as np


def portfolio_value(s1, s2, w1=100, w2=80, k=50):
  """
  Portfolio value at prices (s1, s2).

  V(S1, S2) = w1*S1 + w2*S2 + k*sin(S1/20)*cos(S2/20)

  The first two terms are the share holdings. The last term is the
  nonlinear interaction phi. s1 and s2 may be scalars or NumPy arrays
  of the same shape.

  Args:
      s1: Price of asset 1.
      s2: Price of asset 2.
      w1: Shares held in asset 1. Default 100.
      w2: Shares held in asset 2. Default 80.
      k: Amplitude of the interaction term. Default 50.

  Returns:
      Portfolio value, scalar or array matching s1 and s2.
  """
  # Share holdings give a plane. phi is the ripple added on top of it.
  linear_part = w1 * s1 + w2 * s2
  phi = k * np.sin(s1 / 20) * np.cos(s2 / 20)
  return linear_part + phi


def create_evaluation_grid(s1_center, s2_center, range_size=40, num_points=50, w1=100, w2=80, k=50):
  """
  Build a square price grid and evaluate the portfolio on it.

  The grid runs from center - range_size to center + range_size on
  each axis, with num_points samples per axis.

  Args:
      s1_center: Center price of asset 1.
      s2_center: Center price of asset 2.
      range_size: Distance from the center to each edge. Default 40.
      num_points: Number of samples along each axis. Default 50.
      w1: Shares held in asset 1. Default 100.
      w2: Shares held in asset 2. Default 80.
      k: Amplitude of the interaction term. Default 50.

  Returns:
      (S1_grid, S2_grid, V_grid): three 2D arrays of shape
      (num_points, num_points). V_grid[i, j] is the portfolio value
      at (S1_grid[i, j], S2_grid[i, j]).
  """
  s1_values = np.linspace(s1_center - range_size, s1_center + range_size, num_points)
  s2_values = np.linspace(s2_center - range_size, s2_center + range_size, num_points)

  # meshgrid pairs every S1 sample with every S2 sample.
  S1_grid, S2_grid = np.meshgrid(s1_values, s2_values)
  V_grid = portfolio_value(S1_grid, S2_grid, w1, w2, k)
  return S1_grid, S2_grid, V_grid
