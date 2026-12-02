from collections import Counter


def multiply(x: int, y: int, z: int) -> int:
    return x * y * z


def three_most_common_ids(ids: list) -> list:
    return [item for item, count in Counter(ids).most_common(3)]


def three_least_common_ids(ids: list) -> list:
    return [item for item, count in Counter(ids).most_common()[:-4:-1]]


if __name__ == "__main__":
    input = "input.txt"
    with open(input, "r") as f:
        ids = [int(line.strip()) for line in f]

    print(multiply(*three_most_common_ids(ids)))
    print(multiply(*three_least_common_ids(ids)))
