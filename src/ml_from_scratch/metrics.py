import numpy as np


def mse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Mean squared error between targets and predictions.

    Accepts arrays of shape (m,) or (m, 1).
    """

    t = y_true.ravel()
    p = y_pred.ravel()

    return ((p - t) ** 2).mean()
