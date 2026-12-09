import numpy as np
import pytest

from ml_from_scratch.metrics import mse


@pytest.mark.parametrize(
    "y_true, y_pred, expected",
    [
        # TODO: perfect predictions, both arrays shape (3,); expected 0.0
        # TODO: y_true = [1, 2, 3] and y_pred = [2, 2, 5], both shape (3,);
        #       compute expected by hand and write it as a fraction, e.g. 7 / 4
        # TODO: perfect predictions, y_true shape (3, 1) and y_pred shape (3,);
        #       expected 0.0 (this is the broadcasting bug from today)
        (np.array([2, 2, 2]), np.array([2, 2, 2]), 0.0),
        (np.array([1, 2, 3]), np.array([2, 2, 5]), 5 / 3),
        (np.array([[1], [2], [3]]), np.array([1, 2, 3]), 0.0),
    ],
)
def test_mse(y_true: np.ndarray, y_pred: np.ndarray, expected: float) -> None:
    # TODO: one assert comparing mse(y_true, y_pred) with expected via pytest.approx
    assert mse(y_true, y_pred) == pytest.approx(expected)
