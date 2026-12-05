import re


def read_buttons(path: str) -> list[str]:
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    
    return re.findall(r"\[(.*?)\]", text)


def calculate_button_numbers(buttons: list[str]) -> int:
    generated = {0}
    solution = {0}

    for _ in range(3):
        new_values = set()
        for value in generated:
            for button in buttons:
                new_values.add(press_button(value, button))
        solution |= new_values
        generated = new_values

    return sum(solution)


def press_button(value: int, button: str) -> int:
    match button:
        case "oct":
            return int(oct(value)[2:])
        case "bksp":
            return value // 10
        case b if "->" in b:
            a, c = b.split("->")
            return int(str(value).replace(a, c))
        case b if b.startswith("*"):
            return value * int(b[1:])
        case b if b.startswith("/"):
            return value // int(b[1:])
        case _:
            return int(str(value) + button)


if __name__ == "__main__":
    beispiel = ['1->9', '*5', '/3', '2', '0->8', '*7', 'bksp', 'oct', '9'] 
    print("Beispiel:", calculate_button_numbers(beispiel))   # sollte 4268 sein

    print("solution for first:", calculate_button_numbers(read_buttons("input.txt")))