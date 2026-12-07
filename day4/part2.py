import os

with open("input", "r") as infile:
    myinput = infile.read()
myinput = myinput.replace("\n", "")

def check_valid(instructions, target):
    if not instructions:
        return []
    while len(instructions) < len(target):
        instructions = instructions + instructions
    instructions = instructions[:len(target)]

    for i in range(len(target)):
        if instructions[i] != '?' and target[i] != '?' and target[i] != instructions[i]:
            return False
    return True

target = myinput
total = 0
n = 0
for n in range(len(target)):
    instructions = target[:n]
    if instructions == "?" * len(instructions):
        continue
    if check_valid(instructions, target):
        total = n
        break
print(total)
