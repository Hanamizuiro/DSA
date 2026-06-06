def insertion_sort(nums: list[int]) -> list[int]:
    end = len(nums)
    for sort in range(1, end):
        j = sort
        while j > 0 and nums[j-1] > nums[j]:
            nums[j], nums[j-1] = nums[j-1], nums[j]
            j -= 1
    return nums
            
    