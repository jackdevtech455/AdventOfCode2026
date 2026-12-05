"""
Day03a
How many squares does the map contain?
Input: ./3a_input.txt
Test inputs:
- ./3a_test1.txt | 1
- ./3a_test2.txt | 2
- ./3a_test3.txt | 5
- ./3a_test4.txt | 30
"""

import time

start = time.monotonic()

grid: list[str] = []
squares_count = 0

with open("./3a_input.txt") as f:
    grid = [line.strip("\n") for line in f.readlines()]

grid_max = len(grid) - 1

for y, line in enumerate(grid):
    if y == grid_max:
        break

    for x, cell in enumerate(line):
        if x == grid_max:
            break
        if cell != "#":
            continue

        for corner in range(1, grid_max + 1):
            if (
                corner > grid_max - x
                or corner > grid_max - y
            ):
                break

            if (
                grid[y + corner][x] == "#"
                and grid[y][x + corner] == "#"
                and grid[y + corner][x + corner] == "#"
            ):
                squares_count += 1

print(squares_count)
print("TIME: ", time.monotonic() - start)
