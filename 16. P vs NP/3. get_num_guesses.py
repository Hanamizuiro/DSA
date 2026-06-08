def get_num_guesses(length: int) -> int:
    total_guesses = 0
    for i in range(1, length + 1):
        total_guesses += 26 ** i
    return total_guesses