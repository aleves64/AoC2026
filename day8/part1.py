import os

with open("input", "r") as infile:
    myinput = infile.read()
myinput = myinput.split("\n")[:-1]
seed = myinput[0].split(":")[1].strip()
start = int(myinput[1].split(":")[1].strip())
length = int(myinput[2].split(":")[1].strip())

step = 0
while len(seed) < start + length + 1:
    seed = seed + seed[step : 2*step + 1][::-1]
    step += 1
print(seed[start-1:(start + length - 1)])
