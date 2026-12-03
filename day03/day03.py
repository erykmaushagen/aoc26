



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


def count_rotated_squares(matrix : list[list[str]]) -> int: 
    sqr_counter : int = 0
    
    for line in range(len(matrix)): 
        for l_top_corner in range(len(matrix[line])): 
            if matrix[line][l_top_corner] == '#': 
                for r_corner_y in range(line, len(matrix)):     
                    for r_corner_x in range(l_top_corner + 1, len(matrix[r_corner_y])):

                        if matrix[r_corner_y][r_corner_x] == '#': 
                            d_y = r_corner_y - line
                            d_x = r_corner_x - l_top_corner

                            left  = (line + d_x,       l_top_corner - d_y)
                            bottom  = (line + d_x + d_y,  l_top_corner + d_x - d_y)

                            if left[1] >= 0 and bottom[0] < len(matrix) and matrix[left[0]][left[1]] == '#' and matrix[bottom[0]][bottom[1]] == '#': 
                                sqr_counter += 1

    return sqr_counter



if __name__ == "__main__":

    matrix = read_in_as_matrix("input.txt")
    print(count_rotated_squares(matrix))
