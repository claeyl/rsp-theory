def merge_sort(arr: list[int]) -> list[int]:
    merge_sort_recursive(arr, 0, len(arr))

def merge_sort_recursive(arr: list[int], l: int, r: int):
    if (r - l) <= 1:
        return

    m = l + (r - l) // 2

    merge_sort_recursive(arr, l, m)
    merge_sort_recursive(arr, m, r)
    merge(arr, l, m, r)


def merge(arr: list[int], l: int, m: int, r: int) -> list[int]:
    left = arr[l:m]
    right = arr[m:r]

    i = 0
    j = 0
    k = l

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1

        k += 1

    while i < len(left):
        arr[k] = left[i]
        i += 1
        k += 1

    while j < len(right):
        arr[k] = right[j]
        j += 1
        k += 1


my_list = [8, 65, 21, 4, 23, 1]
merge_sort(my_list)

print(my_list)