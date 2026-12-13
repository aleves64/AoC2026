import os

with open("input", "r") as infile:
    myinput = infile.read()
instructions = '\n'.join([(line + " else acc" if "if" in line else line) for line in myinput.split("\n")])

acc = 2026
exec(instructions)
print(acc)
