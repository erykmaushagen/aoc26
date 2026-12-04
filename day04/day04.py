


def read_instructions(path: str) -> list[str]:
    with open(path, "r", encoding="utf-8") as f:
        barcodes = []
        for line in f:
            line = line.strip()          
            if line:
                barcodes.append(line)
        return barcodes


def fits(barcode: str, k: int) -> bool:
    """Prüft, ob ein Muster der Länge k den Barcode erzeugen kann."""
    pattern = [None] * k                 # bekannte Farbe pro Gruppe (i mod k)
    for i, c in enumerate(barcode):
        if c == "?":
            continue
        slot = i % k
        if pattern[slot] is None:
            pattern[slot] = c            
        elif pattern[slot] != c:
            return False                 
    return True


def calculate_instruction_size(barcodes: list[str]) -> int:
    total = 0
    for barcode in barcodes:
        for instr_size in range(1, len(barcode) + 1):   # 1, 2, 3, ...
            if fits(barcode, instr_size):
                total += instr_size
                break
    return total

def min_instructions(barcode: str) -> int:
    for k in range(1, len(barcode) + 1):
        if fits(barcode, k):
            return k


if __name__ == "__main__":
    barcodes = read_instructions("input.txt")
    print("Part 1:", calculate_instruction_size(barcodes))
    print("Part 2:", min_instructions("".join(barcodes)))