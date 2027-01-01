import numpy as np


def compute_partial_derivatives(s1, s2, w1=100, w2=80, k=50):
  """
  First partial derivatives of V at prices (s1, s2).

  dV/dS1 = w1 + (k/20) * cos(s1/20) * cos(s2/20)
  dV/dS2 = w2 - (k/20) * sin(s1/20) * sin(s2/20)

  Each partial is the slope of V when that price moves and the other
  price stays fixed. The share terms contribute the constant slopes
  w1 and w2. The extra pieces come from differentiating phi. The
  factor 1/20 is the chain-rule derivative of sin(S1/20) or cos(S2/20).

  Args:
      s1: Price of asset 1.
      s2: Price of asset 2.
      w1: Shares held in asset 1. Default 100.
      w2: Shares held in asset 2. Default 80.
      k: Amplitude of the interaction term. Default 50.

  Returns:
      (dV_dS1, dV_dS2) at the given prices.
  """
  dV_dS1 = w1 + (k / 20) * np.cos(s1 / 20) * np.cos(s2 / 20)
  dV_dS2 = w2 - (k / 20) * np.sin(s1 / 20) * np.sin(s2 / 20)
  return dV_dS1, dV_dS2
