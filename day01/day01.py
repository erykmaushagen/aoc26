from collections import Counter


def read_file(path: str) -> list[int]:
    with open(path, encoding="utf-8") as f:
        return [int(zeile) for zeile in f if zeile.strip()]


def find_most_three_freq(zahlen: list[int]) -> list[int]:
    counts = {}
    for element in zahlen:
        counts[element] = counts.get(element, 0) + 1

    sorted_ids = sorted(counts, key=counts.get, reverse=True)
    return sorted_ids[:3]

def find_least_three_freq(zahlen: list[int]) -> list[int]: 
    counts = {}
    for element in zahlen:
        counts[element] = counts.get(element, 0) + 1
    
    sorted_ids = sorted(counts, key=counts.get, reverse=False)
    return sorted_ids[:3]

if __name__ == "__main__":
    zahlen = read_file("input.txt")
    # top3 = find_most_three_freq(zahlen) # solution for first task
    least3 = find_least_three_freq(zahlen)

    # result = top3[0] * top3[1] * top3[2] # solution for first task
    result = least3[0] * least3[1] * least3[2] 
    print(f"the result is: {result}")