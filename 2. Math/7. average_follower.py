def average_followers(nums: list[int]) -> float | None:
    if not nums:
        return None
    total = 0 
    for num in nums:
        total += num
    return total / len(nums)
