import os

with open("input", "r") as infile:
    myinput = infile.read()
myinput = myinput.strip().split("\n")

counts = {}
for entry in myinput:
    if not entry in counts:
        counts[entry] = 1
    else:
        counts[entry] += 1

ordered = sorted(counts.items(), key = lambda x : x[1])
n = len(ordered)
res =  int(ordered[0][0]) * int(ordered[1][0]) * int(ordered[2][0])
print(res)
