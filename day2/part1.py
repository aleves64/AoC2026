import os
from collections import deque

with open("input", "r") as infile:
    myinput = infile.read()
prog = myinput[:-1]
order = deque("roygbv")

total = 0
for instruction in prog:
    i = order.index(instruction)
    if i == 0:
        i = len(order)
    total += i
    order.rotate(-i)
print(total)
