"""
Day02b
Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?
Input: ./2b_input.txt
Test inputs:
- ./2b_test1.txt | 33
- ./2b_test2.txt | 55
- ./2b_test3.txt | 103
"""

import time

start = time.monotonic()

# roygbvroygbv
# rrvvbbggyyoo
# 665656565656 = 67

"""
sort into
{
    r: 2,
    o: 2,
    y: 2,
    etc.
}
output = ""
output += "r" * num_of_rs
next_letter chosen in this order for r: vbgyo
output += next_letter * num_of_next_letter
next letter chosen like this:
"""
next_waypoints = {
    "r": "vbgyo",
    "o": "",
    "y": "o",
    "g": "yo",
    "b": "gyo",
    "v": "bgyo",
}
current_step = "r"
distance = 0

with open("./2b_input.txt") as f:
    counts = {}
    ordered_program = ""
    for program in f:
        for step in program.strip("\n"):
            if step not in counts:
                counts[step] = 0
            counts[step] += 1
    if "r" in counts:
        distance = 6
    while counts:
        if counts.get(current_step):
            ordered_program += current_step * counts[current_step]
            distance += (counts[current_step] - 1) * 6
        counts.pop(current_step)
        for index, next_step in enumerate(next_waypoints[current_step]):
            if next_step in counts:
                current_step = next_step
                distance += (5 - index)
                break
print(distance)
print("TIME: ", time.monotonic() - start)
