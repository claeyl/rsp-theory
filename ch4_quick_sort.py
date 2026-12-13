def partition(arr: list[int], l: int, r: int) -> None:
    pivot = r - 1

    i = l

    for j in range(l, pivot):
        if arr[j] <= arr[pivot]:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
        j += 1

    arr[i], arr[pivot] = arr[pivot], arr[i]
    return i


def quicksort(arr: list[int], l: int, r: int) -> None:
    if (r - l) <= 1:
        return

    pivot = partition(arr, l, r)
    quicksort(arr, l, pivot)
    quicksort(arr, pivot + 1, r)

def sort(arr: list[int]) -> None:
    quicksort(arr, 0, len(arr))

arr = [67, 22, 47, 32, 11, 7, 54]
sort(arr)

print(arr)