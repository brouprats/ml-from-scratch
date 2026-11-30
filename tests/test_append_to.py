from ml_from_scratch.src.lists import append_to


def test_calls_without_bucket_do_not_share_state() -> None:
    first = append_to(1)
    second = append_to(2)
    assert first == [1] and second == [2]  # what should each list contain?


def test_uses_callers_list() -> None:
    mine: list[int] = []
    result = append_to(1, mine)
    assert result == [1]  # what is mine now? is result the same object as mine?