import os
from heapq import heappush, heappop

with open("input", "r") as infile:
    myinput = infile.read()

grids = [[list(x) for x in region.split("\n") if len(x) > 0] for region in myinput.split("\n\n")]

def get_dists(grid, starts, goals):
    visited = set()
    dist = { starts: 0 }

    q = [(0, 0, starts)]
    while q:
        _, _, U = heappop(q)

        if U in visited:
            continue
        if U == goals:
            break
        visited.add(U)

        for di, dj in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
            V = ()
            maxdist = 0
            for k in range(len(U)):
                i, j = U[k]
                ni = i + di
                nj = j + dj
                v = ni, nj

                goal = goals[k]
                maxdist = max(maxdist, abs(ni - goal[0]) + abs(nj - goal[1]))

                if grid[ni][nj] != '#':
                    V = V + (v, )
                else:
                    V = V + ((i, j), )

            if not V in dist or dist[V] > dist[U] + 1:
                dist[V] = dist[U] + 1
            if not V in visited:
                heappush(q, (dist[V] + maxdist, dist[V], V))

    return dist

total = 1
for grid in grids:
    starts = tuple([(i, j) for i in range(len(grid)) for j in range(len(grid[0])) if grid[i][j] == '@'])
    goals = tuple([(i, j) for i in range(len(grid)) for j in range(len(grid[0])) if grid[i][j] == 'S'])
    dist = get_dists(grid, starts, goals)
    total *= dist[goals]
print(total)
