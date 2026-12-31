"""Day 31: Unique Paths via dynamic programming."""


def unique_paths(m: int, n: int) -> int:
    """Return paths from top-left to bottom-right moving only right/down."""
    if m <= 0 or n <= 0:
        return 0
    row = [1] * n
    for _ in range(1, m):
        for col in range(1, n):
            row[col] += row[col - 1]
    return row[-1]


def unique_paths_with_obstacles(grid: list[list[int]]) -> int:
    """Same count, where 1 marks a blocked cell."""
    if not grid or not grid[0] or grid[0][0] == 1:
        return 0
    cols = len(grid[0])
    row = [0] * cols
    row[0] = 1
    for cells in grid:
        for col, blocked in enumerate(cells):
            if blocked:
                row[col] = 0
            elif col > 0:
                row[col] += row[col - 1]
    return row[-1]


if __name__ == "__main__":
    assert unique_paths(3, 7) == 28
    assert unique_paths(3, 2) == 3
    assert unique_paths(1, 1) == 1
    assert unique_paths(0, 5) == 0
    assert unique_paths_with_obstacles([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    assert unique_paths_with_obstacles([[0, 1], [0, 0]]) == 1
    assert unique_paths_with_obstacles([[1]]) == 0
    print("All tests passed")
