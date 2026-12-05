"""
Day05a
what is the sum of every number reachable in at most three button presses?
Input: ./5a_input.txt
Test inputs:
- ./5a_test1.txt | 4268:
    0: (no buttons pushed)
    1: [9][oct][bksp]
    2: [9][/2][/2]
    4: [9][/2]
    5: [9][oct][/2]
    8: [9][*9][bksp]
    9: [9]
    11: [9][oct]
    13: [9][oct][oct]
    36: [9][/2][*9]
    40: [9][*9][/2]
    49: [9][9][/2]
    81: [9][*9]
    89: [9][*9][1->9]
    99: [9][9]
    119: [9][oct][9]
    121: [9][*9][oct]
    143: [9][9][oct]
    729: [9][*9][*9]
    819: [9][*9][9]
    891: [9][9][*9]
    999: [9][9][9]
"""

import re
import time

start = time.monotonic()

with open("files/day05/5a_input.txt") as f:
    buttons_text_list = f.readline().split(" ")

# TEST1: [9] [*9] [/2] [1->9] [oct] [bksp]
# INPUT: [1->9] [*5] [/3] [2] [0->8] [*7] [bksp] [oct] [9]

# r"^\[([0-9]+)\]$"             [9] [2]
# r"^\[\*([0-9]+)\]$"           [*9] [*5] [*7]
# r"^\[/([0-9]+)\]$"            [/2] [/3]
# r"^\[([0-9]+)->([0-9]+)\]$"   [1->9] [0->8]
# r"^\[oct\]$"                  [oct]
# r"^\[bksp\]$"                 [bksp]

button_combinations = []
for button1 in buttons_text_list:
    for button2 in buttons_text_list:
        for button3 in buttons_text_list:
            button_combinations.append((button1, button2, button3))
        button_combinations.append((button1, button2))
    button_combinations.append((button1,))

displays = set()
for combination in button_combinations:
    display = 0
    for button_text in combination:
        if match := re.findall(pattern=r"^\[([0-9]+)\]$", string=button_text):  # [9] [2]
            # print(f"{button_text=}, {match=}, append")
            num = int(match[0])
            display = (display * 10) + num
        elif match := re.findall(pattern=r"^\[\*([0-9]+)\]$", string=button_text):  # [*9] [*5] [*7]
            # print(f"{button_text=}, {match=}, multiply")
            num = int(match[0])
            display = display * num
        elif match := re.findall(pattern=r"^\[/([0-9]+)\]$", string=button_text):  # [/2] [/3]
            # print(f"{button_text=}, {match=}, divide")
            num = int(match[0])
            display = display // num
        elif match := re.findall(pattern=r"^\[([0-9]+)->([0-9]+)\]$", string=button_text):  # [1->9] [0->8]
            # print(f"{button_text=}, {match=}, replace")
            a = int(match[0][0])
            b = int(match[0][1])
            str_display = str(display)
            replaced = str_display.replace(str(a), str(b))
            display = int(replaced)
        elif match := re.findall(pattern=r"^\[oct\]$", string=button_text):  # [oct]
            # print(f"{button_text=}, {match=}, oct")
            display = int(oct(display)[2:])
        elif match := re.findall(pattern=r"^\[bksp\]$", string=button_text):  # [bksp]
            # print(f"{button_text=}, {match=}, bksp")
            display = display // 10

    displays.add(display)

display_total = sum(displays)

print(display_total)
print("TIME: ", time.monotonic() - start)
