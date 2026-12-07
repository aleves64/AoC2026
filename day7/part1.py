import os
from functools import lru_cache

with open("input", "r") as infile:
    myinput = infile.read()
myinput = myinput.split("\n")[:-1]
instructions = [x.split() for x in myinput]

G = {}
for tokens in instructions:
  id = tokens[0]
  if tokens[1] == "is" and tokens[2] == "at":
    coords = tokens[3].split(",")
    x = int(coords[0])
    y = int(coords[1])
    G[id] = lru_cache(maxsize=None)(lambda x=x, y=y: (x, y))
  elif tokens[1] == "is" and tokens[2] == "between":
    u = tokens[3]
    v = tokens[5]
    G[id] = lru_cache(maxsize=None)(
        lambda u=u, v=v: ((G[u]()[0] + G[v]()[0]) // 2, (G[u]()[1] + G[v]()[1]) // 2)
    )
  else:
    diff = tokens[2].split(",")
    dx = int(diff[0])
    dy = int(diff[1])
    u = tokens[4]
    G[id] = lru_cache(maxsize=None)(
        lambda u=u, dx=dx, dy=dy: (G[u]()[0] + dx, G[u]()[1] + dy)
    )

print(G["SHOVEL"]())
