from math import isqrt


def char_at(seed: str, position: int) -> str:
    seed_length = len(seed)

    while position >= seed_length:
        pos_after_seed = position - seed_length
        step = (isqrt(8 * pos_after_seed + 1) - 1) // 2 + 1
        while (step - 1) * step // 2 > pos_after_seed:   
            step -= 1
        while step * (step + 1) // 2 <= pos_after_seed:
            step += 1

        block_start = (step - 1) * step // 2
        offset_in_block = pos_after_seed - block_start

        source_start = step - 1
        source_end = source_start + step - 1
        position = source_end - offset_in_block

    return seed[position]


def calculate_passwort(seed: str, password_start: int, password_length: int) -> str:
    first_index = password_start - 1          
    return "".join(char_at(seed, first_index + i) for i in range(password_length))


if __name__ == "__main__":
    print(calculate_passwort("cdnbhrvq", 1290, 16))                    # Teil 1
    print(calculate_passwort("cdnbhrvq", 100000000000000 + 1290, 16))  # Teil 2