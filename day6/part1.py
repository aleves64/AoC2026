import os
from collections import deque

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
            dist[v] = dist[u] + 1
            Q.append(v)

    return dist

sumdists = { v : sum(BFS(G,v).values()) for v in G.keys() }
id = min(sumdists, key = sumdists.get)
print(id)
