"""Fit a straight line or a linear combination of features using NumPy.

The normal equation uses a matrix with one row and column per feature
(plus the optional intercept). Forming it can magnify numerical errors
when features are nearly dependent. Use this recipe to study the steps
on small arrays, not as a production solver.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class LinearRegressionScratch:
    """Predict a numeric target by minimizing the sum of squared residuals.

    This educational example solves the normal equation using the
    pseudoinverse of the Gram matrix. By default the first coefficient
    is the intercept; set fit_intercept=False to fit through the origin.
    """

    fit_intercept: bool = True
    coefficients_: np.ndarray | None = None

    def fit(self, X: np.ndarray, y: np.ndarray) -> "LinearRegressionScratch":
        if self.fit_intercept:
            ones = np.ones((X.shape[0], 1))
            X_design = np.hstack([ones, X])
        else:
            X_design = X

        # Solve (X.T @ X) @ theta = X.T @ y using the pseudoinverse.
        XtX = X_design.T @ X_design
        Xty = X_design.T @ y
        self.coefficients_ = np.linalg.pinv(XtX) @ Xty
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        if self.coefficients_ is None:
            raise RuntimeError("Model is not fitted yet.")

        if self.fit_intercept:
            ones = np.ones((X.shape[0], 1))
            X_design = np.hstack([ones, X])
        else:
            X_design = X

        return X_design @ self.coefficients_
