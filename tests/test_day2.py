from day2.day2 import (
    get_next_waypoint,
    get_previous_waypoint,
    get_total_number_of_steps,
    longest_possible_path,
)


def test_waypoint_navigation_wraps_around():
    assert get_next_waypoint("v") == "r"
    assert get_previous_waypoint("r") == "v"


def test_total_distance_matches_examples():
    assert get_total_number_of_steps("r", "roygbv") == 11
    assert get_total_number_of_steps("r", "vbgyor") == 30
    assert get_total_number_of_steps("r", "vvvvvv") == 35
    assert get_total_number_of_steps("r", "obbvb") == 16


def test_longest_rearranged_path_matches_examples():
    assert longest_possible_path("r", "rybryb") == 32
    assert longest_possible_path("r", "vrvbvg") == 33
    assert longest_possible_path("r", "groovyyoyo") == 55
    assert longest_possible_path("r", "roygbvroygbvroygbv") == 103
