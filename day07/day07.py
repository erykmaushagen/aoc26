import re
import sys                                   
sys.setrecursionlimit(100_000)               

def read_input(path : str) -> list[str]:    
    instructions : list[str] = []
    with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                instructions.append(line)
    return instructions


# 

def compute_shovel_coordinates(instructions : list[str]) -> tuple[int, int]: 

    map_dependancy : dict[str, str] = {}
    for instruction in instructions: 
        text = instruction.split(" is ", 1)
        map_dependancy[text[0]] = text[1]


    found_coord : dict[str, tuple[int, int]] = {}

    def resolution(location : str) -> tuple[int, int]:
        command = map_dependancy[location]

        if command.startswith("at "):       
            x, y = map(int, command.split("at ")[1].split(",")) 
            found_coord[location] = (x,y)
            return (x, y)
        
        if "from" in command: 
            depend_location = command.split("from ")[1].strip()  
            x_rel, y_rel = map(int, re.findall(r"[+-]\d+", command))

            if depend_location in found_coord:                  
                x, y = found_coord[depend_location]
            else: 
                x, y = resolution(depend_location)

            found_coord[location] = (x + x_rel, y + y_rel)        
            return (x + x_rel, y + y_rel)

        if "between" in command: 
            m = re.search(r"between (\w+) and (\w+)", command)
            a, b = m.group(1), m.group(2)
            

            if a not in found_coord:                              
                a_x, a_y= resolution(a)
            else: 
                a_x, a_y = found_coord[a]

            if b not in found_coord:                              
                b_x, b_y = resolution(b)
            else: 
                b_x, b_y = found_coord[b]

            assert (a_x + b_x) % 2 == 0 and (a_y + b_y) % 2 == 0 
            found_coord[location] = ((a_x + b_x) // 2, (a_y + b_y) // 2)  
            return ((a_x + b_x) // 2, (a_y + b_y) // 2)


    return resolution("X")            



if __name__ == "__main__": 
    print("solution 1: ", compute_shovel_coordinates(read_input("input.txt")))