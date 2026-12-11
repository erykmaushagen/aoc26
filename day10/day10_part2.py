import sys
import networkx as nx


DIRECTIONS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


def calculate_shortest_path(graph: nx.Graph,
                            robots: list[tuple[int, int]],
                            shelters: list[tuple[int, int]]) -> int:
    dist: dict[tuple[int, int], dict[tuple[int, int], int]] = {}
    for r in robots:
        lengths = nx.single_source_shortest_path_length(graph, r)
        dist[r] = {s: lengths[s] for s in shelters if s in lengths}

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


def calculate_size(grids: list[list[list[str]]]) -> int:
    result = 1
    for grid in grids:
        graph, robots, shelters = transform_grid_to_graph(grid)
        result *= calculate_shortest_path(graph, robots, shelters)
    return result


def transform_grid_to_graph(grid: list[list[str]]):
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
                
            for dy, dx in ((0, 1), (1, 0)):
                ny, nx_ = y + dy, x + dx
                if ny < height and nx_ < len(grid[ny]) and grid[ny][nx_] != "#":
                    G.add_edge((y, x), (ny, nx_))

    return G, robots, shelters


def broadcast_step(state: tuple[tuple[int, int], ...],
                   free: set[tuple[int, int]],
                   dy: int, dx: int) -> tuple[tuple[int, int], ...]:
    order = sorted(state, key=lambda p: -(p[0] * dy + p[1] * dx))
    occupied = set(state)
    for (y, x) in order:
        target = (y + dy, x + dx)
        if target in free and target not in occupied:
            occupied.remove((y, x))
            occupied.add(target)
    return tuple(sorted(occupied))


def broadcast_min_steps(grid: list[list[str]]) -> int:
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