"""
Day 1b
What do you get if you multiply together the three IDs which appear least often?
Input: ./1a_input.txt
"""

import time

start = time.monotonic()

nums_count = {}

with open(
    file="1a_input.txt",
    newline="",
    encoding="UTF-8",
) as f:
    for num in f:
        num = num.strip("\n")
        if num not in nums_count:
            nums_count[num] = 0
        nums_count[num] += 1

counts = []
for num, count in nums_count.items():
    counts.append((int(num), count))

counts = sorted(counts, key=lambda x : x[1], reverse=False)

product = counts[0][0] * counts[1][0] * counts [2][0]

print(product)
print("TIME: ", time.monotonic() - start)
