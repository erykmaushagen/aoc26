import heapq
from collections import deque

INF = float("inf")
N, E, S, W, WA, EA = 0, 1, 2, 3, 4, 5   # WA = "irgendeine Tür links", EA = "irgendeine Tür rechts"


def read_input(path: str) -> list[str]:
    instructions: list[str] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            instructions.append(line)
    return instructions


def parse_rooms(lines: list[str]) -> dict[str, tuple[list[str], list[str]]]:
    rooms = {}
    i = 0
    while i < len(lines):
        name = lines[i].split('"')[1]          # Room "T":  ->  T
        n = len(lines[i + 1])                  # Raumgröße (5 im Beispiel, 19 im Input)
        rooms[name] = (lines[i + 1:i + 1 + n], lines[i + 1 + n:i + 1 + 2 * n])
        i += 1 + 2 * n
    return rooms


def tile_matrix(tile: list[str]) -> list[list[float]]:
    n = len(tile)
    h = n // 2
    doors = {N: (0, h), E: (h, n - 1), S: (n - 1, h), W: (h, 0)}
    d = [[INF] * 6 for _ in range(6)]
    for p, start in doors.items():
        dist = {start: 0}
        q = deque([start])
        while q:
            r, c = q.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < n and 0 <= nc < n and tile[nr][nc] == "." and (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    q.append((nr, nc))
        for qq, pos in doors.items():
            d[p][qq] = dist.get(pos, INF)
    for p in range(4):
        d[WA][p] = d[W][p]
        d[p][EA] = d[p][E]
    d[WA][EA] = d[W][E]
    return d


def block_matrix(grid: list[str], sub: dict[str, list[list[float]]]) -> list[list[float]]:
    n = len(grid)
    h = n // 2
    entry = {N: (0, h, N), E: (h, n - 1, E), S: (n - 1, h, S), W: (h, 0, W)}
    step = {N: (-1, 0, S), E: (0, 1, W), S: (1, 0, N), W: (0, -1, E)}
    d = [[INF] * 6 for _ in range(6)]

    for src in (N, E, S, W, WA):
        dist: dict[tuple[int, int, int], float] = {}
        heap = []
        if src == WA:
            for i in range(n):
                m = sub[grid[i][0]]
                for p in range(4):
                    heap.append((m[WA][p], i, 0, p))
        else:
            heap.append((0, *entry[src]))
        heapq.heapify(heap)

        while heap:
            cost, i, j, p = heapq.heappop(heap)
            if (i, j, p) in dist:
                continue
            dist[(i, j, p)] = cost
            m = sub[grid[i][j]]
            if j == n - 1:
                d[src][EA] = min(d[src][EA], cost + m[p][EA])
            for q in range(4):
                if m[p][q] < INF:
                    heapq.heappush(heap, (cost + m[p][q], i, j, q))
            di, dj, opp = step[p]
            ni, nj = i + di, j + dj
            if 0 <= ni < n and 0 <= nj < n:
                heapq.heappush(heap, (cost + 1, ni, nj, opp))

        for p, node in entry.items():
            d[src][p] = min(d[src][p], dist.get(node, INF))
    return d


def calculate_steps(rooms: dict[str, tuple[list[str], list[str]]], expansions: int) -> int:
    level = {name: tile_matrix(mund) for name, (_, mund) in rooms.items()}
    for _ in range(expansions + 1):
        level = {name: block_matrix(rec, level) for name, (rec, _) in rooms.items()}
    return level["T"][WA][EA]


if __name__ == "__main__":
    rooms = parse_rooms(read_input("input.txt"))
    print("result first: ", calculate_steps(rooms, 8))