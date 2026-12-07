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

        x = pos2[0]
        y = pos2[1]
        dy = pos2[1] - pos1[1]
        dx = pos2[0] - pos1[0]
        
        ok = True
        for step in range(2):
            nx = x + dy
            ny = y - dx
            dx = nx - x
            dy = ny - y
            x = nx
            y = ny
            if not (x,y) in grid:
                ok = False
        if ok:
            total += 1

print(total // 2)
