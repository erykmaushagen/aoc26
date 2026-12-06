
from collections import defaultdict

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


def calculate_middle(lights : list[tuple[int, list[int]]]) -> int: 
    node_map : dict[int, set[int]] = defaultdict(set)

    # Adjazenzliste aufbauen (beide Richtungen)
    for light, neighbours in lights:
        for node in neighbours:
            node_map[light].add(node)
            node_map[node].add(light)

    # finde Mitte
    node_map = dict(node_map)  
    while len(node_map) > 1:
        rand = []
        for light, neighbours in node_map.items():
            if len(neighbours) < 4:
                rand.append(light)
                
        for light in rand:
            for entry in node_map.pop(light):
                if entry in node_map:
                    node_map[entry].discard(light)

    return next(iter(node_map))




if __name__ == "__main__":
    print("solution is:", calculate_middle(read_instruction_manual("input.txt")))