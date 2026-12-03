Point = tuple[int, int]


def find_points(grid: list[str]) -> set[Point]:
    """Return the (row, col) position of every '#' in the grid."""
    return {(row, col) for row, line in enumerate(grid) for col, cell in enumerate(line) if cell == "#"}


def edges_from(start: Point, points: set[Point]) -> list[Point]:
    """Return the edge vectors (d_row, d_col) from `start` to every point that can be its first edge.

    Each square has exactly one counter-clockwise edge with d_row > 0 and d_col >= 0,
    so restricting to these vectors counts every square once.
    """
    row, col = start
    return [(r - row, c - col) for r, c in points if r > row and c >= col]


def other_corners(start: Point, edge: Point) -> tuple[Point, Point]:
    """Return the two corners not on `edge` of the square that has `edge` starting at `start`."""
    row, col = start
    d_row, d_col = edge
    # Rotating the edge 90 degrees gives the adjacent side (-d_col, d_row).
    return (
        (row - d_col, col + d_row),
        (row + d_row - d_col, col + d_col + d_row),
    )


def get_squares(input: list[str]) -> int:
    """Count squares of any size and rotation whose four corners are all '#'."""
    points = find_points(input)
    return sum(
        all(corner in points for corner in other_corners(start, edge))
        for start in points
        for edge in edges_from(start, points)
    )


if __name__ == "__main__":

    input = open("day3/input.txt").read().splitlines()
    squares = get_squares(input)
    print(squares)
