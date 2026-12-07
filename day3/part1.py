import os

with open("input", "r") as infile:
    myinput = infile.read()
myinput = myinput.split("\n")[:-1]

grid = set()
for i, row in enumerate(myinput):
    for j, col in enumerate(row):
        if col == '#':
            grid.add((i,j))
sorted_grid = sorted(grid)

total = 0
for i in range(len(sorted_grid)):
    for j in range(i+1, len(sorted_grid)):
        pos1 = sorted_grid[i]
        pos2 = sorted_grid[j]
        if pos1[0] != pos2[0]:
            break

        x = pos1[0]
        y = pos1[1]
        dy = pos2[1] - pos1[1]
        if (x + dy, y) in grid and (x + dy, y + dy) in grid:
            total += 1

print(total)
