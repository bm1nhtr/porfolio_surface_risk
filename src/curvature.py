import numpy as np


def compute_hessian(s1, s2, k=50):
  """
  Hessian matrix of second partial derivatives of V at (s1, s2).

  The share terms w1*S1 + w2*S2 have second derivatives equal to 0,
  so every entry comes from phi:

      h11 = h22 = -(k/400) * sin(s1/20) * cos(s2/20)
      h12 = h21 = -(k/400) * cos(s1/20) * sin(s2/20)

  400 = 20^2 because the chain rule contributes a factor 1/20 twice.
  w1 and w2 do not appear: a plane has no curvature.

  Args:
      s1: Price of asset 1.
      s2: Price of asset 2.
      k: Amplitude of the interaction term. Default 50.

  Returns:
      2x2 NumPy array [[h11, h12], [h12, h22]].
  """
  h11 = -(k / 400) * np.sin(s1 / 20) * np.cos(s2 / 20)
  h22 = h11
  h12 = -(k / 400) * np.cos(s1 / 20) * np.sin(s2 / 20)
  return np.array([[h11, h12], [h12, h22]])


def analyze_hessian(H):
  """
  Eigenvalues and eigenvectors of a Hessian matrix.

  Each eigenvalue is the curvature of V along the matching eigenvector.
  Positive means the surface bends upward in that direction. Negative
  means it bends downward. Near zero means almost no second-order bend.

  Args:
      H: 2x2 Hessian array.

  Returns:
      (eigenvalues, eigenvectors), sorted by absolute eigenvalue,
      largest first. Eigenvectors are stored as columns.
  """
  eigenvalues, eigenvectors = np.linalg.eig(H)

  # Put the strongest curvature first, whether it bends up or down.
  idx = np.argsort(np.abs(eigenvalues))[::-1]
  return eigenvalues[idx], eigenvectors[:, idx]
