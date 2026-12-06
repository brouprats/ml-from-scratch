def batches(data: list[int], batch_size: int):
    for start in range(0, len(data), batch_size):
        yield data[start : start + batch_size]
