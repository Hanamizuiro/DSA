def exponential_growth(n: int, factor: int, days: int) -> list[int]:
    result = [n]
    for _ in range(days):
        next_day = result[-1] * factor
        result.append(next_day)
    return result
        
