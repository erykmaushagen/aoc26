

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



if __name__ == "__main__": 
    print(measure_movement(read_file("input.txt")))