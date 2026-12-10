import sys

import networkx as nx


def read_grid(path: str) -> list[list[list[str]]]:
    grids: list[list[list[str]]] = []
    current: list[list[str]] = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\r\n")
            if line.strip():                 # Zeile gehört zum aktuellen Grid
                current.append(list(line))
            elif current:                    # Leerzeile beendet ein Grid
                grids.append(current)
                current = []
    if current:                              # letztes Grid, falls keine Leerzeile am Ende steht
        grids.append(current)
    return grids


def calculate_size(grids: list[list[list[str]]]) -> int:
    result = 1
    for grid in grids:
        graph, robots, shelters = transform_grid_to_graph(grid)
        result *= calculate_shortest_path(graph, robots, shelters)
    return result


def calculate_shortest_path(graph: nx.Graph,
                            robots: list[tuple[int, int]],
                            shelters: list[tuple[int, int]]) -> int:
    """Minimale Summe aller Schritte, sodass jeder Roboter in einem eigenen Shelter landet.

    1. BFS von jedem Roboter -> Distanz zu jedem Shelter
    2. Min-Cost-Flow: Quelle -> Roboter -> Shelter -> Senke (Kapazität 1)
       = optimale Zuordnung Roboter <-> Shelter
    """
    # Distanzen Roboter -> Shelter
    dist: dict[tuple[int, int], dict[tuple[int, int], int]] = {}
    for r in robots:
        lengths = nx.single_source_shortest_path_length(graph, r)
        dist[r] = {s: lengths[s] for s in shelters if s in lengths}

    # Flussnetzwerk aufbauen
    flow = nx.DiGraph()
    n = len(robots)
    flow.add_node("SRC", demand=-n)
    flow.add_node("SNK", demand=n)
    for r in robots:
        flow.add_edge("SRC", ("R", r), capacity=1, weight=0)
        for s, d in dist[r].items():
            flow.add_edge(("R", r), ("S", s), capacity=1, weight=d)
    for s in shelters:
        flow.add_edge(("S", s), "SNK", capacity=1, weight=0)

    flow_dict = nx.min_cost_flow(flow)
    return nx.cost_of_flow(flow, flow_dict)


def transform_grid_to_graph(grid: list[list[str]]):
    """Begehbare Felder ('.', '@', 'S') werden Knoten, Nachbarn werden mit Kanten verbunden."""
    G = nx.Graph()
    robots: list[tuple[int, int]] = []
    shelters: list[tuple[int, int]] = []

    height = len(grid)
    for y in range(height):
        for x in range(len(grid[y])):
            c = grid[y][x]
            if c == "#":
                continue
            G.add_node((y, x))
            if c == "@":
                robots.append((y, x))
            elif c == "S":
                shelters.append((y, x))
            # nur nach rechts und unten verbinden, reicht für ungerichteten Graphen
            for dy, dx in ((0, 1), (1, 0)):
                ny, nx_ = y + dy, x + dx
                if ny < height and nx_ < len(grid[ny]) and grid[ny][nx_] != "#":
                    G.add_edge((y, x), (ny, nx_))

    return G, robots, shelters


# ---------------------------------------------------------------------------
# Teil 2: Broadcast-Modus
# ---------------------------------------------------------------------------

DIRECTIONS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


def broadcast_step(state: tuple[tuple[int, int], ...],
                   free: set[tuple[int, int]],
                   dy: int, dx: int) -> tuple[tuple[int, int], ...]:
    """Alle Roboter bekommen dieselbe Richtung.

    Die Roboter, die in Bewegungsrichtung vorne stehen, ziehen zuerst. So kann ein
    Roboter nachrücken, wenn der vor ihm weiterfährt. Er bleibt stehen, wenn das
    Zielfeld eine Wand ist oder dort noch ein Roboter steht.
    """
    order = sorted(state, key=lambda p: -(p[0] * dy + p[1] * dx))
    occupied = set(state)
    for (y, x) in order:
        target = (y + dy, x + dx)
        if target in free and target not in occupied:
            occupied.remove((y, x))
            occupied.add(target)
    return tuple(sorted(occupied))


def broadcast_min_steps(grid: list[list[str]]) -> int:
    """A*-Suche über die Positionen aller Roboter gleichzeitig.

    Heuristik: der größte Abstand eines Roboters zum nächsten Shelter. Pro Befehl
    bewegt sich jeder Roboter höchstens ein Feld, also überschätzt die Heuristik nie.
    """
    import heapq

    graph, robots, shelters = transform_grid_to_graph(grid)
    free = set(graph.nodes)
    shelter_set = set(shelters)

    # Abstand jedes Feldes zum nächsten Shelter (Multi-Source-BFS)
    to_shelter: dict[tuple[int, int], int] = {}
    for s in shelters:
        for node, d in nx.single_source_shortest_path_length(graph, s).items():
            if d < to_shelter.get(node, 10**9):
                to_shelter[node] = d

    def h(state):
        return max(to_shelter.get(p, 10**9) for p in state)

    start = tuple(sorted(robots))
    best = {start: 0}
    heap = [(h(start), 0, start)]
    while heap:
        f, g, state = heapq.heappop(heap)
        if g > best.get(state, 10**9):
            continue
        if all(p in shelter_set for p in state):   # verschiedene Felder sind garantiert
            return g
        for dy, dx in DIRECTIONS.values():
            nxt = broadcast_step(state, free, dy, dx)
            if nxt == state:
                continue
            ng = g + 1
            if ng < best.get(nxt, 10**9):
                best[nxt] = ng
                heapq.heappush(heap, (ng + h(nxt), ng, nxt))
    raise ValueError("Keine Lösung für diese Region gefunden")


def calculate_size_part2(grids: list[list[list[str]]]) -> int:
    result = 1
    for grid in grids:
        result *= broadcast_min_steps(grid)
    return result


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    grids = read_grid(path)

    print("--- Teil 1 ---")
    for i, grid in enumerate(grids, 1):
        g, r, s = transform_grid_to_graph(grid)
        print(f"Region {i}: {calculate_shortest_path(g, r, s)}")
    print("Ergebnis:", calculate_size(grids))

    print("--- Teil 2 ---")
    result = 1
    for i, grid in enumerate(grids, 1):
        steps = broadcast_min_steps(grid)
        print(f"Region {i}: {steps}")
        result *= steps
    print("Ergebnis:", result)