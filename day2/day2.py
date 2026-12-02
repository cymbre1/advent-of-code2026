from collections import Counter


def waypoints():
    return ["r", "o", "y", "g", "b", "v"]


def get_next_waypoint(current: str | None) -> str | None:
    wp = waypoints()
    if current not in wp:
        return None
    index = wp.index(current)
    return wp[(index + 1) % len(wp)]


def get_previous_waypoint(current: str | None) -> str | None:
    wp = waypoints()
    if current not in wp:
        return None
    index = wp.index(current)
    return wp[(index - 1) % len(wp)]


def advance_to_waypoint(current: str | None, waypoint_to_seek_to: str) -> int:
    number_of_steps = 0
    while current != waypoint_to_seek_to or number_of_steps == 0:
        current = get_next_waypoint(current)
        number_of_steps += 1
    return number_of_steps


def get_all_waypoints_by_key(key: str, input: str) -> int:
    return Counter(input)[key]


def get_total_number_of_steps(start: str, data: str) -> int:
    total_steps = 0
    for waypoint in data:
        steps = advance_to_waypoint(start, waypoint)
        print(f"Advancing from {start} to {waypoint} takes {steps} steps.")
        total_steps += steps
        start = waypoint
    return total_steps


def get_furthest_unused_letter(curent: str, remaining: set) -> str | None:
    wp = waypoints()
    for letter in reversed(wp):
        if letter != curent and letter in remaining:
            return letter
    return None


def get_next_letter_count(current: str, next_letter: str, input: str) -> int:
    count = 0
    count += advance_to_waypoint(current, next_letter)
    count += 6 * (get_all_waypoints_by_key(next_letter, input) - 1)
    return count


def longest_possible_path(current: str, input: str) -> int:
    count = 0
    remaining: set[str] = set(input)

    count += 6 * (get_all_waypoints_by_key(current, input))
    remaining.discard(current)

    while not len(remaining) == 0:
        next_letter = get_furthest_unused_letter(current, remaining)
        if next_letter:
            count += get_next_letter_count(current, next_letter, input)
            remaining.discard(next_letter)
            current = next_letter
        else:
            break
    return count


if __name__ == "__main__":
    start = waypoints()[0]
    input = "input.txt"
    with open(input) as f:
        data = f.read().strip()

    print(f"Total steps: {get_total_number_of_steps(start, data)}")

    start = waypoints()[0]
    print(f"Longest possible path starting from {start}: {longest_possible_path(start, data)}")
