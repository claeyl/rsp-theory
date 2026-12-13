from __future__ import annotations

class MinHeap:
    def __init__(self):
        self.q: list[int] = []
        self.q_size: int = 0 ###

    def insert(self, value: int) -> None:
        self.q.append(value)
        self.q_size += 1

        self._bubble_up(self.q_size - 1)


    def delete_min(self) -> int:
        if self.q_size <= 0:
            raise IndexError("no elements in the heap currently")

        min_elem = self.q[0]
        self.q[0] = self.q[self.q_size - 1]
        self.q_size -= 1
        self.q.pop()

        self._bubble_down(0)

        return min_elem

    # if we return -1, we know we are at the root, so no parent
    # else there is a parent
    def _parent_index(self, index: int) -> int:
        return (index - 1) // 2

    def _children_index(self, index: int) -> tuple[int, int]:
        return ((2 * index + 1), (2 * index + 2))

    # O(log n)
    def _bubble_up(self, index: int) -> None:
        curr_index = index
        parent_index = self._parent_index(index)

        if parent_index < 0:
            return

        if self.q[curr_index] > self.q[parent_index]:
            return

        self.q[curr_index], self.q[parent_index] = self.q[parent_index], self.q[curr_index]
        self._bubble_up(parent_index)


    def _bubble_down(self, index: int) -> None:
        left_child_index, right_child_index = self._children_index(index)

        if left_child_index >= self.q_size:
            return

        smaller_child_index = left_child_index
        if right_child_index < self.q_size and self.q[right_child_index] < self.q[left_child_index]:
            smaller_child_index = right_child_index

        if self.q[index] < self.q[smaller_child_index]:
            return

        self.q[index], self.q[smaller_child_index] = self.q[smaller_child_index], self.q[index]
        self._bubble_down(smaller_child_index)

#####################################################################################################################

def children_index(index: int) -> tuple[int, int]:
    return ((2 * index + 1), (2 * index + 2))


def heapify(arr: list[int], size: int, index: int) -> None:
    left_child_index, right_child_index = children_index(index)

    if left_child_index >= size:
        return

    smaller_child_index = left_child_index
    if right_child_index < size and arr[right_child_index] < arr[left_child_index]:
        smaller_child_index = right_child_index

    if arr[index] < arr[smaller_child_index]:
        return
    
    arr[index], arr[smaller_child_index] = arr[smaller_child_index], arr[index]
    heapify(arr, size, smaller_child_index)


def build_heap(arr: list[int]) -> None:
    for i in range(len(arr) // 2 - 1, -1, -1):
        heapify(arr, len(arr), i)


# assume it is already a valid heap
def heap_sort(arr: list[int]) -> None:
    n = len(arr)
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)


def main():
    my_list = [49, 22, 67, 12, 1, 34, 7, 18]
    build_heap(my_list)
    heap_sort(my_list)

    print(my_list)

main()