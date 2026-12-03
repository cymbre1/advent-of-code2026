from day3.day3 import get_squares


def test_case_1():
    input = ["#...#", ".....", ".....", ".....", "#...#"]
    expected_output = 1
    assert get_squares(input) == expected_output


def test_case_2():
    input = ["#...#", ".....", ".....", ".....", "#...#"]
    expected_output = 1
    assert get_squares(input) == expected_output


def test_case_3():
    input = [".....", ".....", ".##..", ".##..", "....."]
    expected_output = 1
    assert get_squares(input) == expected_output


def test_case_4():
    input = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]
    expected_output = 5
    assert get_squares(input) == expected_output


def test_case_5():
    input = ["#..#", ".##.", ".##.", "#..#"]
    expected_output = 2
    assert get_squares(input) == expected_output


def test_case_6():
    input = ["#...#", ".....", "..#.#", ".....", "#.#.#"]
    expected_output = 2
    assert get_squares(input) == expected_output


def test_case_7():
    input = ["#...#..", ".......", "..#...#", ".......", "#...#..", ".......", "..#...#"]
    expected_output = 4
    assert get_squares(input) == expected_output


def test_case_8():
    input = [".##..", ".##.#", ".....", "#.##.", "..##."]
    expected_output = 3
    assert get_squares(input) == expected_output


def test_case_9():
    input = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]
    expected_output = 6
    assert get_squares(input) == expected_output


def test_case_10():
    input = ["#####", "#####", "#####", "#####", "#####"]
    expected_output = 50
    assert get_squares(input) == expected_output


def test_case_11():
    input = [".#...", "....#", ".....", "#....", "...#."]
    expected_output = 1
    assert get_squares(input) == expected_output


def test_case_12():
    input = ["..#..", ".....", "#...#", ".....", "..#.."]
    expected_output = 1
    assert get_squares(input) == expected_output


def test_case_13():
    input = ["....#..", ".......", "#......", ".......", "......#", ".......", "..#...."]
    expected_output = 1
    assert get_squares(input) == expected_output


def test_case_14():
    input = ["#..#..#", ".......", ".......", "#..#..#", ".......", ".......", "#..#..#"]
    expected_output = 6
    assert get_squares(input) == expected_output


def test_case_15():
    input = ["..#....", "....#..", ".#....#", "...#...", "#....#.", "..#....", "....#.."]
    expected_output = 6
    assert get_squares(input) == expected_output


def test_case_16():
    input = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]
    expected_output = 5
    assert get_squares(input) == expected_output


def test_case_17():
    input = ["#######", "#######", "#######", "#######", "#######", "#######", "#######"]
    expected_output = 196
    assert get_squares(input) == expected_output
