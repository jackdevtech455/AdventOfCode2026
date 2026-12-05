"""
Day04b
What is the fewest number of instructions required to reprint the single giant barcode?
Input: ./4a_input.txt (this time with no newlines)
Test inputs:
- ./4b_test1.txt | 16 (rrovbrgogryybvro)
"""

import time

start = time.monotonic()

with open("files/day04/4a_input.txt") as f:
    barcodes = ["".join([line.strip("\n") for line in f.readlines()])]

total_instructions = 0

for barcode in barcodes:
    instruction_len = 0
    char_mask = {}
    for instruction_len in range(1, len(barcode) + 1):
        skip_instruction_len = False
        barcode_chunks = [
            barcode[i:i+instruction_len]
            for i in range(
                0,
                len(barcode), 
                instruction_len,
            )
        ]
        char_mask = {k: "?" for k in range(0, instruction_len)}
        for char_pos in range(0, instruction_len):
            if skip_instruction_len:
                break
            for chunk in barcode_chunks:
                if char_pos >= len(chunk):
                    continue
                if char_mask[char_pos] == "?" and chunk[char_pos] != "?":
                    char_mask[char_pos] = chunk[char_pos]
                else:
                    if chunk[char_pos] != "?" and char_mask[char_pos] != chunk[char_pos]:
                        skip_instruction_len = True
                        break
        if skip_instruction_len is False:
            break
    total_instructions += instruction_len
    smallest_instruction = "".join([char_mask[n] for n in range(len(char_mask))])
    print(f"{barcode=}, {instruction_len=}, {smallest_instruction=}")
    pass
pass

print(total_instructions)
print("TIME: ", time.monotonic() - start)
