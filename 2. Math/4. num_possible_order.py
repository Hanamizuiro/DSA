def num_possible_orders(num_posts: int) -> int:
    total = 1 
    if num_posts == 0:
        return 1 
    for num in range(1, num_posts + 1):
        total *= num
    return total