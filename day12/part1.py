import os
from collections import deque
from heapq import heappush, heappop
from math import inf

with open("input", "r") as infile:
    myinput = infile.read()

room_specs = [x.split("\n\n") for x in myinput[:-1].split("\n\n\n")]
recursive = {}
mundane = {}

for name, rec, mund in room_specs:
    id = name[6]
    rec = [list(x) for x in rec.split("\n")]
    mund = [list(x) for x in mund.split("\n")]

    recursive[id] = rec
    mundane[id] = mund

def mund_BFS(room, start):
    m = len(room)
    n = len(room[0])
    dist = {start: 0}
    visited = set()

    q = deque([start])
    while q:
        u = q.popleft()

        if u in visited:
            continue
        visited.add(u)

        i, j = u
        for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            ni = i + di
            nj = j + dj
            if not 0 <= ni < m or not 0 <= nj < n:
                continue
            if room[ni][nj] == '#':
                continue

            v = (ni, nj)
            if not v in dist or dist[v] > dist[u] + 1:
                dist[v] = dist[u] + 1
            if not v in q:
                q.append(v)
    return dist

def mundane_to_G(room):
    m = len(room)
    n = len(room[0])

    G = {}
    starts = [(0, n // 2), (m - 1, n // 2), (m // 2, 0), (m // 2, n - 1)]
    for start in starts:
        dist = mund_BFS(room, start)
        G[start] = {}
        for end in starts:
            if end in dist:
                d = dist[end]
                G[start][end] = d
    return G

def expand_rec(recursive, Gs, depth = 1):
    F = {}
    for id in recursive:
        F[id] = {}
        rec = recursive[id]
        m = len(rec)
        n = len(rec[0])

        for i in range(m):
            for j in range(n):
                for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    ni = i + di
                    nj = j + dj

                    if not 0 <= ni < m or not 0 <= nj < n:
                        continue

                    G = Gs[rec[i][j]]
                    G = { u: v.copy() for u, v in G.items() }
                    G = { (i*(m**depth) + w, j*(n**depth) + x): { (i*(m**depth) + y, j*(n**depth) + z): G[(w, x)][(y, z)] for y, z in G[(w, x)] } for w, x in G }

                    H = Gs[rec[ni][nj]]
                    H = { u: v.copy() for u, v in H.items() }
                    H = { (ni*(m**depth) + w, nj*(n**depth) + x): { (ni*(m**depth) + y, nj*(n**depth) + z): H[(w, x)][(y, z)] for y, z in H[(w, x)] } for w, x in H }

                    J = {}
                    for w, x in G:
                        J[(w, x)] = {}
                        for y, z in H:
                            if abs(w - y) + abs(x - z) == 1:
                                J[(w, x)][(y, z)] = 1
                    for u in G:
                        G[u].update(J[u])
                    for u, v in G.items():
                        F[id].setdefault(u, {}).update(v)
    return F

def shrink_rec(recursive, Gs):
    m = len(recursive['T'][0])
    n = len(recursive['T'][0][0])


    F = {}
    for id in Gs:
        F[id] = {}
        G = Gs[id]

        positions = G.keys()
        ws, xs = zip(*positions)
        rightmost = max(xs)
        bottomest = max(ws)

        left = [(w, 0) for w, x in positions if x == 0]
        right = [(w, rightmost) for w, x in positions if x == rightmost]
        top = [(0, x) for w, x in positions if w == 0]
        bottom = [(bottomest, x) for w, x in positions if w == bottomest]
        boundary = set(left + right + top + bottom)

        for u in boundary:
            F[id][u] = {}
            for v in boundary:
                d = start_to_end(G, u, v)
                if d < inf:
                    F[id][u][v] = d
            if len(F[id][u]) <= 1:
                del F[id][u]
        for u in F[id]:
            for v in F[id][u]:
                if not v in F[id]:
                    del F[id][u][v]
    return F

def start_to_end(G, start, end):
    visited = set()
    dist = {start: 0}
    q = [(0, start)]

    while q:
        _, pos = heappop(q)

        if pos == end:
            break
        if pos in visited:
            continue
        visited.add(pos)

        for next in G[pos]:
            weight = G[pos][next]
            if not next in dist or dist[next] > dist[pos] + weight:
                dist[next] = dist[pos] + weight
            heappush(q, (dist[next], next))

    if not end in dist:
        return inf
    return dist[end]

mundane = { id: mundane_to_G(mundane[id]) for id in mundane }
F = mundane
for i in range(9):
    F = expand_rec(recursive, F, i + 1)
    F = shrink_rec(recursive, F)

G = F['T']
n = len(recursive['T'][0])
left = [(w, x) for w, x in G if x == 0]
right = [(w, x) for w, x in G if x == max([z for y, z in G.keys()])]

min_dist = inf
for start in left:
    for end in right:
        dist = start_to_end(G, start, end)
        if dist < min_dist:
            min_dist = dist
print(min_dist)
