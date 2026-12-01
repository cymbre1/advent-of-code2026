from collections import Counter


def three_most_common_ids(ids: list):
    return [item for item, count in Counter(ids).most_common(3)]


def multiply_three_most_common_ids(ids: list):
    common_ids = three_most_common_ids(ids)
    result = 1
    for id in common_ids:
        result *= id
    return result


def three_least_common_ids(ids: list):
    return [item for item, count in Counter(ids).most_common()[:-4:-1]]


def multiply_three_least_common_ids(ids: list):
    common_ids = three_least_common_ids(ids)
    result = 1
    for id in common_ids:
        result *= id
    return result


input = "input.txt"
with open(input, "r") as f:
    ids = [int(line.strip()) for line in f]

print(multiply_three_most_common_ids(ids))
print(multiply_three_least_common_ids(ids))
