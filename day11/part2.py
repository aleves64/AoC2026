import os

with open("input", "r") as infile:
    myinput = infile.read()
instructions = []
for line in myinput.split("\n")[:-1]:
    line = line[6:]
    if "if" in line:
        expr, condition = line.split(" if ")
        _, cond, val = condition.split()
        val = int(val)
        condpart = (cond, val)
        lhs, op, rhs = expr.split()
    else:
        lhs, op, rhs = line.split()
        condpart = None

    if lhs == "acc":
        arg = int(rhs)
        accsign = 1 - 2 * ("-" in lhs)
        if op == "-":
            arg = -arg
    else:
        arg = int(lhs)
        accsign = 1 - 2 * ("-" in rhs)
        if op == "-":
            accsign = -accsign

    instructions.append((accsign, arg, condpart))
instructions = instructions[::-1]

def merge(accs):
    accs = sorted(accs)
    merged_accs = [accs[0]]
    j = 0
    for i in range(1, len(accs)):
        prev = merged_accs[j]
        cur = accs[i]
        if prev[1] + 1 >= cur[0]:
            start = prev[0]
            end = max(prev[1], cur[1])
            merged_accs[j] = (start, end)
        else:
            merged_accs.append(cur)
            j += 1
    return merged_accs

def order(a, b):
    return tuple(sorted((a, b)))

accs = [(2026, 2026)]
for instr in instructions:
    new_accs = []
    accsign, arg, condpart = instr
    for interval in accs:
        a, b = interval
        na, nb = order(accsign*(a - arg), accsign*(b - arg))
        if condpart:
            op, cmp = condpart
            if op == "<":
                if na < cmp:
                    new_accs.append((na, min(nb, cmp - 1)))
                if b >= cmp:
                    new_accs.append(order(max(a, cmp), b))
            elif op == ">":
                if nb > cmp:
                    new_accs.append((max(na, cmp + 1), nb))
                if a <= cmp:
                    new_accs.append(order(a, min(b, cmp)))
        else:
            new_accs.append((na, nb))
    accs = merge(new_accs)

print(sum([b - a + 1 for a, b in accs]))
