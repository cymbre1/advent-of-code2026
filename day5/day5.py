from collections.abc import Sequence
from itertools import product


def append_number(displayed: str, number: int) -> str:
    if displayed == "0":
        return str(number)
    return displayed + str(number)


def multiply(displayed: str, number: int) -> str:
    return str(int(displayed) * number)


def divide(displayed: str, number: int) -> str:
    return str(int(displayed) // number)


def replace(displayed: str, old: str, new: str) -> str:
    return displayed.replace(old, new)


def octal(displayed: str) -> str:
    return format(int(displayed), "o")


def backspace(displayed: str) -> str:
    if len(displayed) <= 1:
        return "0"
    return displayed[:-1]


def parse_button(displayed: str, button: str) -> str:
    if "*" in button:
        return multiply(displayed, int(button.replace("*", "")))
    if "/" in button:
        return divide(displayed, int(button.replace("/", "")))
    if "->" in button:
        old, new = button.split("->")
        return replace(displayed, old, new)
    if "oct" in button:
        return octal(displayed)
    if "bksp" in button:
        return backspace(displayed)
    return append_number(displayed, int(button))


def all_permutations_of_button_presses(
    buttons: list[str],
) -> list[tuple[str, ...]]:
    return [sequence for length in range(1, 4) for sequence in product(buttons, repeat=length)]


def get_value_of_permutation(permutation: Sequence[str]) -> str:
    displayed = "0"
    for button in permutation:
        displayed = parse_button(displayed, button)
    return displayed


def sum_reachable_unlimited(buttons: list[str]) -> int:
    seen = {"0"}
    pending = ["0"]

    while pending:
        displayed = pending.pop()
        for button in buttons:
            result = parse_button(displayed, button)
            if len(result) <= 4 and result not in seen:
                seen.add(result)
                pending.append(result)

    return sum({int(value) for value in seen})


def sum_reachable_values(buttons: list[str]) -> int:
    values = {0}
    for sequence in all_permutations_of_button_presses(buttons):
        values.add(int(get_value_of_permutation(sequence)))
    return sum(values)


if __name__ == "__main__":
    input = "input.txt"
    with open(input) as f:
        buttons = [line.strip() for line in f]
        button_trimmed = buttons[0].replace("[", "").replace("]", "")
        all_buttons = button_trimmed.split(" ")
    total = sum_reachable_values(all_buttons)
    print("Total:", total)

    part_2_total = sum_reachable_unlimited(all_buttons)
    print("Part 2 Total:", part_2_total)
