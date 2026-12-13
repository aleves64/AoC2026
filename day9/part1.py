import os
from collections import deque

with open("input", "r") as infile:
    myinput = infile.read()
grid = [list(x) for x in myinput.split("\n")[:-1]]

valid_exit_dirs = {
    '#': [],
    '|': [(1, 0), (-1, 0)],
    '-': [(0, 1,), (0, -1)],
    'F': [(1, 0), (0, 1)],
    '7': [(1, 0), (0, -1)],
    'L': [(-1, 0), (0, 1)],
    'J': [(-1, 0), (0, -1)]
}
valid_entry_dirs = {
    '#': [],
    '.': [(1, 0), (0, 1), (-1, 0), (0, -1)],
    '|': [(1, 0), (-1, 0)],
    '-': [(0, 1,), (0, -1)],
    'F': [(-1, 0), (0, -1)],
    '7': [(-1, 0), (0, 1)],
    'L': [(1, 0), (0, -1)],
    'J': [(1, 0), (0, 1)]
}
costs = {
    '#': 0,
    '.': 0,
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}
candidates = ['|', '-', 'F', '7', 'L', 'J']

def valid_vertex(i, j):
    for di, dj in valid_exit_dirs[grid[i][j]]:
        ni = i + di
        nj = j + dj
        if not 0 <= ni < len(grid) or not 0 <= nj < len(grid[0]):
            return False
        elif not (di, dj) in valid_entry_dirs[grid[ni][nj]]:
            return False
    return True

def cross_valid(i, j):
    neighbor_dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    vertices = [(i, j)]
    for di, dj in neighbor_dirs:
        ni = i + di
        nj = j + dj
        if not 0 <= ni < len(grid) or not 0 <= nj < len(grid[0]):
            continue
        vertices.append((ni, nj))

    for i, j in vertices:
        if grid[i][j] == '.':
            continue
        if not valid_vertex(i, j):
            return False

    return True

while True:
    replacements = 0

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '.':
                valids = []

                for candidate in candidates:
                    grid[i][j] = candidate
                    if cross_valid(i, j):
                        valids.append(candidate)

                if len(valids) == 1:
                    grid[i][j] = valids[0]
                    replacements += 1
                else:
                    grid[i][j] = '.'

    if replacements == 0:
        break

total = 0
for i in range(len(grid)):
    for j in range(len(grid[0])):
        total += (1 + i + 1000*j)*costs[grid[i][j]]

print(total)