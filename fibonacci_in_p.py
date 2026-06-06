def fib(n: int) -> int:
    if n <= 1:
        return n 
    grandparent = 0 
    parent = 1
    current = 0
    for i in range(1, n):
        current = parent + grandparent
        grandparent, parent = parent, current
    return current