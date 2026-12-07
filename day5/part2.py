import os
import sys
from itertools import product

sys.setrecursionlimit(5000)

with open("input", "r") as infile:
    myinput = infile.read()
myinput = [x.strip()[1:] for x in myinput.split("]")[:-1]]

def oct(num):
    return int(f"{num:o}")
def mul_creator(m):
    return lambda num : num * m
def div_creator(m):
    return lambda num : num // m
def app_creator(m):
    return lambda num : int(str(num) + str(m))
def repl_creator(m, n):
    return lambda num : int(str(num).replace(str(m), str(n)))
def bksp(num):
    return int(str(num)[:-1]) if len(str(num)) > 1 else 0

buttons = []
for entry in myinput:
    if entry == "oct":
        buttons.append(oct)
    elif entry == "bksp":
        buttons.append(bksp)
    elif entry[1:3] == "->":
        buttons.append(repl_creator(int(entry[0]), int(entry[3])))
    elif entry[0] == "/":
        buttons.append(div_creator(int(entry[1])))
    elif entry[0] == "*":
        buttons.append(mul_creator(int(entry[1])))
    else:
        buttons.append(app_creator(int(entry[0])))


outcomes = set()
def dfs(num):
    global outcomes
    outcomes.add(num)

    for button in buttons:
        next_num = button(num)
        if len(str(next_num)) <= 4 and not next_num in outcomes:
            dfs(next_num)

    return

dfs(0)
print(sum(outcomes))
