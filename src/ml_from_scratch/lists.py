def append_to(item: int, bucket: list | None = None) -> list[int]:
    if bucket is None:
        bucket= []
    bucket.append(item)
    return bucket