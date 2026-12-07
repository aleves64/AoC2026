import os
from collections import deque
from itertools import product

with open("input", "r") as infile:
    myinput = infile.read()
myinput = myinput.split("\n")[:-1]

G = {}
for line in myinput:
    u, vs = line.split("-")
    if not u in G:
        G[u] = []
    for v in vs.split(","):
        if not v in G:
            G[v] = []
        G[u].append(v)
        G[v].append(u)

def BFS(G, src):
    visited = set()
    Q = deque([src])
    dist = { src: 0 }

    while Q:
        u = Q.popleft()
        if not u in visited:
            visited.add(u)
        else:
            continue

        for v in G[u]:
            if not v in dist or dist[u] + 1 < dist[v]:
                dist[v] = dist[u] + 1
            Q.append(v)

    return dist

srcdists = { v : BFS(G,v) for v in ['1', '2', '3'] }
coords = { '1' : (47, 30), '2' : (29, 59), '3' : (56, 35) }
target = '2026'

def sol_candidates(x, y, d):
    cands = set()
    # abs(x - u) + abs(y - v) = d
    # xv < x, yv < y
    cands.add(("sum", x + y - d))
    # xv > x, yv < y
    cands.add(("diff", d + x - y))
    # xv < x, yv > y
    cands.add(("diff", x - y - d))
    # xv > x, yv > y
    cands.add(("sum", d + x + y))
    return cands

def valid(target, u, v):
    for src in ['1', '2', '3']:
        x, y = coords[src]
        d = srcdists[src][target]
        if abs(x - u) + abs(y - v) != d:
            return False
    return True

cands_ls = []
for src in ['1', '2', '3']:
    x, y = coords[src]
    d = srcdists[src][target]
    cands_ls.append(sol_candidates(x, y, d))

seen = set()
for c1, c2, c3 in product(*cands_ls):
    tag1, cand1 = c2
    tag2, cand2 = c3
    if tag1 == tag2:
        continue
    elif tag1 == "sum":
        S = cand1
        D = cand2
    else:
        S = cand2
        D = cand1

    if (S + D) % 2 != 0 or (S - D) % 2 != 0:
        continue
    u = (S + D) // 2
    v = (S - D) // 2

    if valid(target, u, v) and not (u,v) in seen:
        seen.add((u,v))
        print((u, v))
