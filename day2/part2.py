import os
from collections import deque
from collections import Counter

with open("input", "r") as infile:
    myinput = infile.read()
prog = Counter(myinput[:-1])
order = list(zip("roygbv", range(6)))

def search(prog, i):
    res = 0
    i = 0
    for instruction, j in order:
        res += prog[instruction] * 6 + (i - j)
        i = j
    return res

total = search(prog, 0)
print(total)
