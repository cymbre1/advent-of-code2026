from day1.day1 import (
    multiply,
    three_least_common_ids,
    three_most_common_ids,
)


IDS = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


def test_multiply_three_ids():
    assert multiply(76, 57, 43) == 186276


def test_three_most_common_ids():
    most_common_ids = three_most_common_ids(IDS)
    assert set(most_common_ids) == {57, 76, 43}
    assert multiply(*most_common_ids) == 186276


def test_three_least_common_ids():
    least_common_ids = three_least_common_ids(IDS)
    assert set(least_common_ids) == {45, 78, 55}
    assert multiply(*least_common_ids) == 193050
