def try_with_num_buckets(input: str, num_buckets: int) -> bool:
    buckets = ["?"] * num_buckets
    for position, char in enumerate(input):
        if char == "?":
            continue
        bucket_index = position % num_buckets
        if buckets[bucket_index] not in ("?", char):
            return False
        buckets[bucket_index] = char
    return True


def get_num_buckets(input: str) -> int:
    if not input:
        raise ValueError("Barcode must not be empty")
    for num_buckets in range(1, len(input)):
        if try_with_num_buckets(input, num_buckets):
            return num_buckets
    return len(input)


def get_num_buckets_for_all(input: list[str]) -> int:
    return sum(get_num_buckets(line) for line in input)


if __name__ == "__main__":

    input = "input.txt"
    with open(input) as f:
        input = [line.strip() for line in f]

    result = get_num_buckets_for_all(input)
    print("Part 1 result", result)

    part_2_input = "".join(input)
    result_part2 = get_num_buckets(part_2_input)
    print("Part 2 result", result_part2)
