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
n_obstructions = sum([len(list(filter(lambda x: x == '#', y))) for y in grid])

def valid_vertex(i, j, grid):
    for di, dj in valid_exit_dirs[grid[i][j]]:
        ni = i + di
        nj = j + dj
        if not 0 <= ni < len(grid) or not 0 <= nj < len(grid[0]):
            return False
        elif not (di, dj) in valid_entry_dirs[grid[ni][nj]]:
            return False
    return True

def cross_valid(i, j, grid):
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
        if not valid_vertex(i, j, grid):
            return False

    return True

def fill_deducible(grid):
    grid = [x[:] for x in grid]
    while True:
        replacements = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '.':
                    valids = []

                    for candidate in candidates:
                        grid[i][j] = candidate
                        if cross_valid(i, j, grid):
                            valids.append(candidate)

                    if len(valids) == 1:
                        grid[i][j] = valids[0]
                        replacements += 1
                    else:
                        grid[i][j] = '.'

        if replacements == 0:
            break
    return grid

def generated_cycle(i, j, grid):
    di, dj = valid_exit_dirs[grid[i][j]][0]
    path = [(i, j), (i + di, j + dj)]

    while True:
        i, j = path[len(path) - 1]
        prev = path[len(path) - 2]

        if grid[i][j] == '.':
            return []

        for di, dj in valid_exit_dirs[grid[i][j]]:
            if (i + di, j + dj) == prev:
                continue
            else:
                break

        if (i + di, j + dj) in path:
            return path
        else:
            path.append((i + di, j + dj))
    return []

grid = fill_deducible(grid)
q = deque([grid])
iter = 0
end_grids = []
while q:
    cur = q.popleft()

    dots = [(i, j) for i in range(len(cur)) for j in range(len(cur[0])) if cur[i][j] == '.']
    if len(dots) == 0:
        break

    i, j = dots[0]

    valid_candidates = []
    for candidate in candidates:
        cur[i][j] = candidate
        if cross_valid(i, j, cur):
            valid_candidates.append(candidate)
        cur[i][j] = '.'

    for candidate in valid_candidates:
        new = [x[:] for x in cur]
        new[i][j] = candidate
        filled_new = fill_deducible(new)

        remaining_dots = [(ri, rj) for ri in range(len(filled_new)) for rj in range(len(filled_new[0])) if filled_new[ri][rj] == '.']
        filled_tiles = [x for x in dots if x not in remaining_dots]
        cycle = False
        for ci, cj in filled_tiles:
            if 0 < len(generated_cycle(ci, cj, filled_new)) < len(cur)*len(cur[0]) - n_obstructions:
                cycle = True
                break
        if cycle:
            continue
        else:
            q.appendleft(filled_new)

grid = cur
total = 0
for i in range(len(grid)):
    for j in range(len(grid[0])):
        total += (1 + i + 1000*j)*costs[grid[i][j]]
print(total)
