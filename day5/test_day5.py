from day5 import (
    append_number,
    multiply,
    divide,
    replace,
    octal,
    backspace,
    parse_button,
    get_value_of_permutation,
    all_permutations_of_button_presses,
    sum_reachable_values,
    sum_reachable_unlimited,
)


def test_append_number():
    assert append_number("123", 4) == "1234"
    assert append_number("0", 5) == "5"
    assert append_number("", 7) == "7"


def test_multiply():
    assert multiply("123", 2) == "246"
    assert multiply("0", 5) == "0"
    assert multiply("7", 3) == "21"


def test_divide():
    assert divide("123", 3) == "41"
    assert divide("0", 5) == "0"
    assert divide("21", 7) == "3"


def test_replace():
    assert replace("123", "2", "4") == "143"
    assert replace("0", "0", "5") == "5"
    assert replace("777", "7", "1") == "111"


def test_octal():
    assert octal("8") == "10"
    assert octal("0") == "0"
    assert octal("7") == "7"


def test_backspace():
    assert backspace("123") == "12"
    assert backspace("0") == "0"
    assert backspace("") == "0"


def test_parse_button():
    assert parse_button("1", "1") == "11"
    assert parse_button("0", "0") == "0"

    assert parse_button("1", "*2") == "2"
    assert parse_button("4", "/2") == "2"
    assert parse_button("123", "2->4") == "143"
    assert parse_button("8", "oct") == "10"
    assert parse_button("123", "bksp") == "12"


def test_get_value_of_permutation():
    assert get_value_of_permutation(["1", "2", "3"]) == "123"
    assert get_value_of_permutation(["*2", "/2"]) == "0"
    assert get_value_of_permutation(["8", "oct"]) == "10"


def test_all_permutations_of_button_presses():
    sequences = all_permutations_of_button_presses(["1", "2"])
    assert len(sequences) == 14
    assert ("1", "1") in sequences
    assert ("1", "2") in sequences
    assert ("2", "1") in sequences
    assert ("2", "2", "2") in sequences
    assert all(1 <= len(sequence) <= 3 for sequence in sequences)


def test_sum_reachable_values():
    assert sum_reachable_values(["9", "*9", "/2", "1->9", "oct", "bksp"]) == 4268
    assert sum_reachable_values(["1"]) == 123
    assert sum_reachable_values([]) == 0


def test_sum_reachable_unlimited():
    assert sum_reachable_unlimited(["1", "/2"]) == 6971908
    assert sum_reachable_unlimited(["1"]) == 1234
