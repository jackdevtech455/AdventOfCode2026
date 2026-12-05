"""
Day03b
Allowing for rotated squares, how many squares does the map contain?
Input: ./3a_input.txt
Test inputs:
- ./3b_test1.txt | 1
- ./3b_test2.txt | 1
- ./3b_test3.txt | 1
- ./3b_test4.txt | 1
- ./3b_test5.txt | 6
- ./3b_test6.txt | 6
- ./3b_test7.txt | 5
- ./3b_test8.txt | 196
"""

import time

start = time.monotonic()

grid: list[str] = []
squares_count = 0

with open("./3a_input.txt") as f:
    grid = [line.strip("\n") for line in f.readlines()]

grid_max = len(grid) - 1

for y, line in enumerate(grid[:-1]):
    for x, cell in enumerate(line[:-1]):
        if cell != "#":
            continue

        for o1 in range(-grid_max, grid_max + 1):
            for o2 in range(-grid_max, grid_max + 1):
                tl_x, tl_y = x, y
                bl_x, bl_y = x - o1, y + o2
                tr_x, tr_y = x + o2, y + o1
                br_x, br_y = x + -o1 + o2, y + o1 + o2

                try:
                    if (
                        tl_x >= 0
                        and tl_y >= 0
                        and bl_x >= 0
                        and bl_y >= 0
                        and tr_x >= 0
                        and tr_y >= 0
                        and br_x >= 0
                        and br_y >= 0
                        and grid[tl_y][tl_x] == "#"
                        and grid[bl_y][bl_x] == "#"
                        and grid[tr_y][tr_x] == "#"
                        and grid[br_y][br_x] == "#"
                        and not bl_x > tl_x
                        and not bl_y <= tl_y
                    ):
                        squares_count += 1
                except IndexError:
                    continue

print(squares_count)
print("TIME: ", time.monotonic() - start)
