import re


def read_buttons(path: str) -> list[str]:
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    
    return re.findall(r"\[(.*?)\]", text)


def calculate_button_numbers(buttons: list[str], max_presses: int | None = None) -> int:
    generated = {0}
    solution = {0}
    presses = 0

    while generated and (max_presses is None or presses < max_presses):
        new_values = set()
        for value in generated:
            for button in buttons:
                new_values.add(press_button(value, button))
        new_values -= solution        # nur wirklich neue Werte behalten
        solution |= new_values
        generated = new_values
        presses += 1

    return sum(solution)


def press_button(value: int, button: str) -> int:
    prev_val = value
    match button:
        case "oct":
            value = int(oct(value)[2:])
        case "bksp":
            value =  value // 10
        case b if "->" in b:
            a, c = b.split("->")
            value =  int(str(value).replace(a, c))
        case b if b.startswith("*"):
            value =  value * int(b[1:])
        case b if b.startswith("/"):
            value =  value // int(b[1:])
        case _:
            value =  int(str(value) + button)
    if len(str(value)) > 4:
        return prev_val
    else: 
        return value

if __name__ == "__main__":
    beispiel = ["9", "*9", "/2", "1->9", "oct", "bksp"]
    print("Beispiel 1:", calculate_button_numbers(beispiel, 3))   # 4268
    print("Beispiel 2:", calculate_button_numbers(beispiel))      # 35332647

    buttons = read_buttons("input.txt")
    print("Teil 1:", calculate_button_numbers(buttons, 3))
    print("Teil 2:", calculate_button_numbers(buttons))