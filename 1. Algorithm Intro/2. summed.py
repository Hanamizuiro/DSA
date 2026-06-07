def summed(nums: list[int]) -> int:
    if not nums:
        return 0
    total = 0
    for num in nums:
        total += num
    return total
