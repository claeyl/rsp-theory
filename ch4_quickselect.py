"""
Quickselect - O(n) average case, O(n^2) worst case
"""
def partition(nums: list[int], l: int, r: int) -> int:
    partitionIndex = r - 1

    i = l
    for j in range(l, r - 1):
        if nums[j] < nums[partitionIndex]:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1

    nums[i], nums[partitionIndex] = nums[partitionIndex], nums[i]
    return i

def quickselect(nums: list[int], k: int, l: int, r: int) -> int:
    k -= 1

    partitionIndex = partition(nums, l, r)

    if k == partitionIndex:
        return nums[partitionIndex]
    elif k < partitionIndex:
        return quickselect(nums, k, l, partitionIndex)
    else:
        return quickselect(nums, k, partitionIndex + 1, r)