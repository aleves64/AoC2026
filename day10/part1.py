import os
from collections import deque
from math import inf

with open("input", "r") as infile:
    myinput = infile.read()

grids = [[list(x) for x in region.split("\n") if len(x) > 0] for region in myinput.split("\n\n")]

def BFS(grid, start):
    visited = set()
    dist = { start: 0 }

    q = deque([start])
    while q:
        u = q.popleft()

        if u in visited:
            continue
        visited.add(u)

        i, j = u
        if grid[i][j] == 'S':
            goal = u

        for di, dj in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
            ni = i + di
            nj = j + dj
            v = ni, nj

            if grid[ni][nj] != '#':
                if not v in dist or dist[v] > dist[u] + 1:
                    dist[v] = dist[u] + 1
                q.append(v)

    return goal, dist

total = 1
for grid in grids:
    starts = [(i, j) for i in range(len(grid)) for j in range(len(grid[0])) if grid[i][j] == '@']
    dist_sum = 0
    for start in starts:
        goal, dist = BFS(grid, start)
        dist_sum += dist[goal]
    total *= dist_sum
print(total)
