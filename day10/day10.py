import sys

import networkx as nx


def read_grid(path: str) -> list[list[list[str]]]:
    grids: list[list[list[str]]] = []
    current: list[list[str]] = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\r\n")
            if line.strip():                 
                current.append(list(line))
            elif current:                    
                grids.append(current)
                current = []
    if current:                             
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


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    grids = read_grid(path)
    for i, grid in enumerate(grids, 1):
        g, r, s = transform_grid_to_graph(grid)
        print(f"Region {i}: {calculate_shortest_path(g, r, s)}")
    print("Ergebnis:", calculate_size(grids))