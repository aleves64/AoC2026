import os
from math import sqrt

with open("input", "r") as infile:
    myinput = infile.read()
myinput = myinput.split("\n")[:-1]
seed = myinput[0].split(":")[1].strip()
start = int(myinput[1].split(":")[1].strip()) + 100000000000000
length = int(myinput[2].split(":")[1].strip())

step = 0
initial_len = len(seed)
required_steps = int(1/2 * sqrt(8*length - 8*initial_len + 8*start + 1) - 1/2)

while len(seed) <= 2*required_steps:
    seed = seed + seed[step : 2*step + 1][::-1]
    step += 1

step = required_steps
tail = seed[(step - 1) : 2*(step - 1) + 1][::-1] + seed[step : 2*step + 1][::-1]
offset = initial_len + (step-1)*step // 2

passw = tail[(start - offset - 1):(start - offset + length - 1)]

print(passw)
