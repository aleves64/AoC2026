import os

with open("input", "r") as infile:
    myinput = infile.read()
myinput = myinput.split("\n")

counts = {}
for entry in myinput:
    if not entry in counts:
        counts[entry] = 1
    else:
        counts[entry] += 1

ordered = sorted(counts.items(), key = lambda x : x[1])
n = len(ordered)
res = int(ordered[n - 1][0]) * int(ordered[n - 2][0]) * int(ordered[n - 3][0])
print(res)
