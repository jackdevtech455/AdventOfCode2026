"""
Day02a
Starting at a red waypoint, what distance would the program cause the robot to travel?
Input: ./2a_input.txt
Test inputs:
- ./2a_test1.txt | 11
- ./2a_test2.txt | 30
- ./2a_test3.txt | 35
"""

import time

start = time.monotonic()

def next_waypoint(current_waypoint: str) -> str:
    if current_waypoint == "r":
        return "o"
    if current_waypoint == "o":
        return "y"
    if current_waypoint == "y":
        return "g"
    if current_waypoint == "g":
        return "b"
    if current_waypoint == "b":
        return "v"
    if current_waypoint == "v":
        return "r"
    raise Exception()  # noqa: TRY002


waypoint = "r"
distance = 0

# roygbv
# roygbvroygbvroygbv
# 

with open("./2a_input.txt") as f:
    for program in f:
        for step in program.strip("\n"):
            distance += 1
            waypoint = next_waypoint(waypoint)
            while step != waypoint:
                distance += 1
                waypoint = next_waypoint(waypoint)

print(distance)
print("TIME: ", time.monotonic() - start)
