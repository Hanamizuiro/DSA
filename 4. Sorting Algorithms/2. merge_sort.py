def merge_sort(nums: list[int]) -> list[int]:
    if len(nums) < 2:
        return nums
    mid = len(nums) // 2 
    left_half = nums[:mid]
    right_half = nums[mid:]

    sorted_left = merge_sort(left_half)
    sorted_right = merge_sort(right_half)

    return merge(sorted_left, sorted_right)


def merge(first: list[int], second: list[int]) -> list[int]:
    final = []
    i = j = 0 
    while i < len(first) and  j < len(second):
        if first[i] <= second[j]:
            final.append(first[i])
            i += 1 
        else:
            final.append(second[j])
            j += 1 

    final.extend(first[i:])
    final.extend(second[j:])

    return final
        
