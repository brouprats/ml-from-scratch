import pytest

from ml_from_scratch.batching import batches


@pytest.mark.parametrize(
    ("data_example", "batch_size", "expected"),
    [
        ([10, 20, 30, 40, 50], 2, [[10, 20], [30, 40], [50]]),
        ([10, 20, 30, 40], 2, [[10, 20], [30, 40]]),
        ([10, 20], 5, [[10, 20]]),
        ([], 2, []),
    ],
)
def test_batches(data_example, batch_size, expected):
    assert list(batches(data_example, batch_size)) == expected
