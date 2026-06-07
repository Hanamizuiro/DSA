import math

def log_scale(data: list[float], base: float) -> list[float]:
    log_list = list(map(lambda x: math.log(x, base), data))
    return log_list
