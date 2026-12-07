import re, sys
import sympy as sp   # pip install sympy

text = open(sys.argv[1] if len(sys.argv) > 1 else "input.txt").read()
TARGET = sys.argv[2] if len(sys.argv) > 2 else "X"

rules = []
for line in text.strip().splitlines():
    if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
        rules.append(("at", m[1], int(m[2]), int(m[3])))
    elif m := re.fullmatch(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line):
        rules.append(("off", m[1], int(m[2]), int(m[3]), m[4]))
    elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
        rules.append(("mid", m[1], m[2], m[3]))
    else:
        print("Unbekannte Zeile:", line)

# Welche Namen hängen (über irgendwelche Regeln) zusammen?
adj = {}
for r in rules:
    names = [v for v in r[1:] if isinstance(v, str)]
    for a in names:
        adj.setdefault(a, set()).update(names)

comp, stack = {TARGET}, [TARGET]
while stack:
    for n in adj.get(stack.pop(), ()):
        if n not in comp:
            comp.add(n); stack.append(n)

# Gleichungen nur für diese Komponente aufstellen
X = {n: sp.Symbol(n + "_x") for n in comp}
Y = {n: sp.Symbol(n + "_y") for n in comp}
eqs = []
for r in rules:
    if r[1] not in comp:
        continue
    if r[0] == "at":
        _, n, x, y = r
        eqs += [sp.Eq(X[n], x), sp.Eq(Y[n], y)]
    elif r[0] == "off":
        _, n, dx, dy, o = r
        eqs += [sp.Eq(X[n], X[o] + dx), sp.Eq(Y[n], Y[o] + dy)]
    else:
        _, n, a, b = r
        eqs += [sp.Eq(2 * X[n], X[a] + X[b]), sp.Eq(2 * Y[n], Y[a] + Y[b])]

vars_ = [X[TARGET], Y[TARGET]] + [v for n in comp if n != TARGET for v in (X[n], Y[n])]
(sol,) = sp.linsolve(eqs, vars_)
print(f"{TARGET}: {sol[0]},{sol[1]}")