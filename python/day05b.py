"""
Day05a
What is the sum of every number reachable in any number of button presses?
Input: ./5a_input.txt
Test inputs:
- ./5a_test1.txt | 35332647
"""

import re
import time

start = time.monotonic()

with open("files/day05/5a_input.txt") as f:
    buttons_list = f.readline().split(" ")

# TEST1: [9] [*9] [/2] [1->9] [oct] [bksp]
# INPUT: [1->9] [*5] [/3] [2] [0->8] [*7] [bksp] [oct] [9]

# r"^\[([0-9]+)\]$"             [9] [2]
# r"^\[\*([0-9]+)\]$"           [*9] [*5] [*7]
# r"^\[/([0-9]+)\]$"            [/2] [/3]
# r"^\[([0-9]+)->([0-9]+)\]$"   [1->9] [0->8]
# r"^\[oct\]$"                  [oct]
# r"^\[bksp\]$"                 [bksp]

def press_button(display: int, button_text: str) -> int:
    if match := re.findall(pattern=r"^\[([0-9]+)\]$", string=button_text):  # [9] [2]
        # print(f"{button_text=}, {match=}, append")
        num = int(match[0])
        new_display = (display * 10) + num
    elif match := re.findall(pattern=r"^\[\*([0-9]+)\]$", string=button_text):  # [*9] [*5] [*7]
        # print(f"{button_text=}, {match=}, multiply")
        num = int(match[0])
        new_display = display * num
    elif match := re.findall(pattern=r"^\[/([0-9]+)\]$", string=button_text):  # [/2] [/3]
        # print(f"{button_text=}, {match=}, divide")
        num = int(match[0])
        new_display = display // num
    elif match := re.findall(pattern=r"^\[([0-9]+)->([0-9]+)\]$", string=button_text):  # [1->9] [0->8]
        # print(f"{button_text=}, {match=}, replace")
        a = int(match[0][0])
        b = int(match[0][1])
        str_display = str(display)
        replaced = str_display.replace(str(a), str(b))
        new_display = int(replaced)
    elif match := re.findall(pattern=r"^\[oct\]$", string=button_text):  # [oct]
        # print(f"{button_text=}, {match=}, oct")
        new_display = int(oct(display)[2:])
    elif match := re.findall(pattern=r"^\[bksp\]$", string=button_text):  # [bksp]
        # print(f"{button_text=}, {match=}, bksp")
        new_display = display // 10
    else:
        raise Exception("Unknown button")

    return new_display


all_displays: set[int] = set()
valid_displays: set[int] = set()
visited_displays: set[int] = set()

all_displays.add(0)
valid_displays.add(0)

def press_next_buttons(display: int):
    visited_displays.add(display)
    for button in buttons_list:
        if (new_display := press_button(display=display, button_text=button)) > 9999:
            continue
        all_displays.add(new_display)
        valid_displays.add(new_display)

while valid_displays:
    valid_display = valid_displays.pop()
    if valid_display in visited_displays:
        continue
    press_next_buttons(valid_display)

print(sum(all_displays))
print("TIME: ", time.monotonic() - start)
