



def read_input(path: str) -> list[list[str]]:
    with open(path, "r", encoding="utf-8") as f:
        matrix = []
        for line in f:                  
            if line.strip():            
                matrix.append(list(line.strip()))
        return matrix


def compute_traces(grid: list[list[str]]) -> int:
    height = len(grid)                  
    width = len(grid[0])

    change_counter = 1
    while change_counter != 0:         
        change_counter = 0
        for row in range(height):       
            for column in range(width): 
                if grid[row][column] != '.':   
                    continue

                top    = check(grid, row - 1, column)
                right  = check(grid, row, column + 1)
                bottom = check(grid, row + 1, column)
                left   = check(grid, row, column - 1)   

                new_tile = check_neighbor(top, right, left, bottom)
                if new_tile != '.':                     
                    grid[row][column] = new_tile
                    change_counter += 1

    return calculate_grid_costs(grid)


def check(grid: list[list[str]], row: int, column: int) -> str | None:
    height = len(grid)
    width = len(grid[0])

    if 0 <= row < height and 0 <= column < width:
        return grid[row][column]
    else:
        return None


CONN = {'|': "NS", '-': "EW", 'F': "SE", '7': "SW", 'L': "NE", 'J': "NW"}


def check_neighbor(top: str | None, right: str | None, left: str | None, bottom: str | None) -> str:
    
    neighbors = {
        'N': (top,    'S'),
        'E': (right,  'W'),
        'S': (bottom, 'N'),
        'W': (left,   'E'),
    }

    must = set()     #
    cannot = set()   

    for direction, (tile, back) in neighbors.items():
        if tile is None or tile == '#':
            cannot.add(direction)            
        elif tile == '.':
            pass                             
        elif back in CONN[tile]:
            must.add(direction)              
        else:
            cannot.add(direction)            

    if len(must) == 2:
        dirs = must                          
    elif len(cannot) == 2:
        dirs = set("NESW") - cannot         
    else:
        return '.'                           

    for shape, conn in CONN.items():
        if set(conn) == dirs:
            return shape
    return '.'

def calculate_grid_costs(grid: list[list[str]]) -> int:
    cost_map = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

    costs = 0
    for row in range(len(grid)):                  
        for column in range(len(grid[0])):        
            tile = grid[row][column]             
            if tile in cost_map:                  
                factor = 1 + row + 1000 * column 
                costs += factor * cost_map[tile]

    return costs


if __name__ == "__main__":
    print(compute_traces(read_input("input.txt")))   # FIX: Ergebnis ausgeben