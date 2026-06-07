def find_max(nums: list[float]) -> float:
    if not nums:
        return 0.0
    max = float("-inf")
    for num in nums:
        if num > max:
            max = num
    return max
