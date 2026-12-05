"""
Day04a
What is the total number of required instructions?
Input: ./4a_input.txt
Test inputs:
- ./4a_test1.txt | 16 (3 + 2 + 5 + 4 + 1 + 1)
"""

# ----------
# rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???
# ----------

import time

start = time.monotonic()

with open("files/day04/4a_input.txt") as f:
    barcodes = f.readlines()

total_instructions = 0

for barcode in barcodes:
    barcode = barcode.strip("\n")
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
