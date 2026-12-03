



def read_in_as_matrix(path: str) -> list[list[str]]:
    with open(path, "r", encoding="utf-8") as f:
        matrix = []
        for line in f:                  # Datei Zeile für Zeile durchgehen
            if line.strip():            # leere Zeilen überspringen
                matrix.append(list(line.strip()))
        return matrix


def count_squares(matrix : list[list[str]]) -> int: 

    sqr_counter : int = 0

    
    for line in range(len(matrix)): 
        for l_corner in range(len(matrix[line])): 
            if matrix[line][l_corner] == '#': 
                for r_corner in range(l_corner + 1, len(matrix[line])):
                    if matrix[line][r_corner] == '#': 
                        dist = r_corner - l_corner

                        # check 
                        if line + dist < len(matrix) and matrix[line+dist][l_corner] == '#' and matrix[line+dist][r_corner] == '#':
                            sqr_counter += 1

    return sqr_counter

def count_rotated_squares(matrx : list[list[str]]) -> int: 
    



if __name__ == "__main__":

    matrix = read_in_as_matrix("input.txt")
    print(count_squares(matrix))
