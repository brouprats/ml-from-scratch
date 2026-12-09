from ml_from_scratch.streams import chunked


def no_divisible() -> None:
    batch_size = 5
    iterable = chunked(range(6), batch_size)
    assert len(next(iterable)) == 5
    assert len(next(iterable)) == 1
