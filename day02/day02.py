

def read_file(path: str) -> str:
    with open(path) as f:
        return f.read().strip()   
    

def measure_movement(program : str) -> int: 
    distance : int = 0
    cur_position : int = 0
    pos_ref = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    for code in program: 
        if pos_ref[code] < cur_position: 
            distance += (6 - cur_position) + pos_ref[code]
        elif pos_ref[code] == cur_position: 
            distance += 6
        else: 
            distance += pos_ref[code] - cur_position

        cur_position = pos_ref[code]

    return distance


def maximize_distance(program: str) -> int:
    colors = "roygbv"
    distance = 0
    pos = 0                                   # Start bei rot
    for c in "rvbgyo":                        # rückwärts im Kreis
        n = program.count(c)
        if n:
            i = colors.index(c)
            distance += (i - pos) % 6 or 6    # erster Schritt zu dieser Farbe
            distance += 6 * (n - 1)           # der Rest: je 6
            pos = i
    return distance

    


if __name__ == "__main__": 
    # print(measure_movement(read_file("input.txt")))
    print(maximize_distance(read_file("input.txt")))