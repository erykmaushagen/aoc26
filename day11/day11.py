
import operator


def read_input(path : str) -> list[str]:    
    instructions : list[str] = []
    with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                instructions.append(line)
    return instructions


def calculate_instructions(instructions: list[str]) -> int:
    acc = 2026

    for line in instructions:
        # "acc = acc + 5 if acc < 10"  ->  "acc = acc + 5"  und  "acc < 10"
        rechnung, _, bedingung = line.partition(" if ")

        if bedingung:
            _, op, limit = bedingung.split()      # ["acc", "<", "10"]
            limit = int(limit)
            if op == "<" and not acc < limit:
                continue
            if op == ">" and not acc > limit:
                continue

        teile = rechnung.split()
        # ["acc", "=", "acc", "+", "5"]   oder   ["acc", "=", "5", "-", "acc"]
        if teile[2] == "acc":
            acc = acc + int(teile[4])
        else:
            acc = int(teile[2]) - acc

    return acc



if __name__ == "__main__": 
    print("result first: ", calculate_instructions(read_input("input.txt")))