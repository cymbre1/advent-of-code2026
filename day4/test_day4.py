import pytest

from day4 import get_num_buckets, get_num_buckets_for_all


def test_full():
    input = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

    result = get_num_buckets_for_all(input)
    assert result == 16


def test_full_long_barcode():
    input = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
    result = get_num_buckets(input)
    assert result == 16


def test_line_1():
    input = "rgbrgbrgbr"
    result = get_num_buckets(input)
    assert result == 3


def test_line_2():
    input = "?rv"
    result = get_num_buckets(input)
    assert result == 2


def test_line_3():
    input = "o??v???y"
    result = get_num_buckets(input)
    assert result == 5


def test_line_4():
    input = "??bg?v??"
    result = get_num_buckets(input)
    assert result == 4


def test_line_5():
    input = "??b?????"
    result = get_num_buckets(input)
    assert result == 1


def test_unknowns_do_not_hide_conflicting_colors():
    assert get_num_buckets("?r?g?") == 3


def test_full_length_is_required():
    assert get_num_buckets("rgb") == 3


def test_empty_barcode_is_rejected():
    with pytest.raises(ValueError, match="Barcode must not be empty"):
        get_num_buckets("")


def test_lots_question_marks():
    input = "y?????o"
    result = get_num_buckets(input)
    assert result == 4


def test_tatiana():
    input = "y???rv"
    result = get_num_buckets(input)
    assert result == 3
