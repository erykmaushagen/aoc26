from collections import defaultdict, deque
import numpy as np

def read_instruction_manual(path: str) -> list[tuple[int, list[int]]]:
    manual: list[tuple[int, list[int]]] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            licht, rest = line.split("-")
            nachbarn = [int(x) for x in rest.split(",")]
            manual.append((int(licht), nachbarn))
    return manual

def bfs(g, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def solve_part2(lights):
    g = defaultdict(set)
    for light, neighbours in lights:
        for n in neighbours:
            g[light].add(n)
            g[n].add(light)

    corners = [k for k in g if len(g[k]) == 2]
    dA = bfs(g, corners[0])
    dB = bfs(g, min(corners[1:], key=dA.get))   # nächste Ecke = Nachbarecke

    loc = lambda k: [dA[k], dB[k], 1]
    X = np.linalg.solve([loc(1), loc(2), loc(3)],
                        [[47, 30], [29, 59], [56, 35]])
    x, y = np.rint(np.array(loc(2026)) @ X).astype(int)
    return f"{x},{y}"


if __name__ == "__main__":
    print("solution is:", solve_part2(read_instruction_manual("input.txt")))