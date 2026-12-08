


def calculate_passwort(seed: str, p_word_start: int, p_word_l: int) -> str:

    size = 1
    start = 0                                        
    generated = seed
    overall_size = len(seed)

    while overall_size < (p_word_start - 1 + p_word_l):   
        sub_string = generated[start:(start + size)]  
        sub_string = sub_string[::-1]
        generated += sub_string
        start += 1
        size += 1
        overall_size += len(sub_string)

    return generated[p_word_start - 1 : p_word_start - 1 + p_word_l]  


if __name__ == "__main__":
    print(calculate_passwort("cdnbhrvq", 100000000000000+1290, 16))