import os
import re

with open("input", "r") as infile:
    myinput = infile.read()
myinput = myinput.split("\n")[:-1]

def match_instructions(instructions, target):
    if not instructions:
        return []
    while len(instructions) < len(target):
        instructions = instructions + instructions
    instructions = instructions[:len(target)]
    regex_pattern = re.escape(target).replace(r"\?", r"\w")
    return re.findall(regex_pattern, instructions)

def check_valid(instructions, target):
    tmp = match_instructions(instructions, target)
    if len(tmp) > 0:
        return len(tmp[0]) == len(target)
    return False

def search(instructions, target):
    if check_valid(instructions, target) == True:
        return len(instructions)
    if len(instructions) >= len(target):
        return 999999999999

    best = 99999999999
    if target[len(instructions)] == "?":
        for c in "roygbv":
            best = min(best, search(instructions + c, target))
    else:
        best = search(instructions + target[len(instructions)], target)

    return best

total = 0
for target in myinput:
    total += search("", target)
print(total)
