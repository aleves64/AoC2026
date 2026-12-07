from fractions import Fraction

with open("input", "r") as infile:
    myinput = infile.read()
myinput = myinput.split("\n")[:-1]
instructions = [x.split() for x in myinput]

def get_ids(instructions):
  col_labels = []
  for tokens in instructions:
    id = tokens[0]
    if not id in col_labels:
      col_labels.append(id)
    if tokens[1] == "is" and tokens[2] == "at":
      pass
    elif tokens[1] == "is" and tokens[2] == "between":
      u = tokens[3]
      v = tokens[5]
      if not u in col_labels:
        col_labels.append(u)
      if not v in col_labels:
        col_labels.append(v)
    else:
      u = tokens[4]
      if not u in col_labels:
        col_labels.append(u)
  return col_labels

col_labels = get_ids(instructions)
m = len(col_labels) + 1
X = []
Y = []

for tokens in instructions:
  i = col_labels.index(tokens[0])

  xrow = [0]*m
  yrow = [0]*m
  xrow[i] = Fraction(1, 1)
  yrow[i] = Fraction(1, 1)

  if tokens[1] == "is" and tokens[2] == "at":
    coords = tokens[3].split(",")
    x = int(coords[0])
    y = int(coords[1])

    xrow[m - 1] = x
    yrow[m - 1] = y

  elif tokens[1] == "is" and tokens[2] == "between":
    u = col_labels.index(tokens[3])
    v = col_labels.index(tokens[5])

    xrow[u] = Fraction(-1, 2)
    yrow[u] = Fraction(-1, 2)
    xrow[v] = Fraction(-1, 2)
    yrow[v] = Fraction(-1, 2)
    
  else:
    diff = tokens[2].split(",")
    dx = int(diff[0])
    dy = int(diff[1])
    u = col_labels.index(tokens[4])

    xrow[u] = Fraction(-1, 1)
    yrow[u] = Fraction(-1, 1)
    xrow[m - 1] = Fraction(dx, 1)
    yrow[m - 1] = Fraction(dy, 1)

  X.append(xrow)
  Y.append(yrow)

def rref(M):
  n = len(M)
  m = len(M[0])

  pivot = 0
  for r in range(n):
      if pivot >= m:
          break

      i = r
      while M[i][pivot] == 0:
          i += 1
          if i == n:
              i = r
              pivot += 1
              if pivot == m:
                  return M

      M[i], M[r] = M[r], M[i]
      pivot_val = M[r][pivot]
      M[r] = [val / pivot_val for val in M[r]]

      for i in range(n):
          if i != r and M[i][pivot] != 0:
              k = M[i][pivot]
              M[i] = [M[i][j] - k * M[r][j] for j in range(m)]
      pivot += 1

  return M

def rref_val(M, label):
  for x in M:
    if x[col_labels.index(label)] == 1:
      return int(x[m - 1])
  return None

print((rref_val(rref(X), "X"), rref_val(rref(Y), "X")))
