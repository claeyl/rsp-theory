from __future__ import annotations

class MaxHeap:
    def __init__(self):
        self.q: list[int] = []
        self.q_size: int = 0

    # bottom up method of building heap
    # insert all elements in order
    # then heapify using _bubble_down
    # this is an alternative constructor
    # we traverse right to left because a node can only be heapified if its children are already valid heaps
    # note this creates a new heap, instead of modifying the underlying input array in place
    @classmethod
    def from_arr(cls, arr: list[int]) -> MaxHeap:
        heap = cls()
        heap.q = arr.copy()
        heap.q_size = len(arr)

        for i in range(heap.q_size // 2 - 1, -1, -1):
            heap._bubble_down(i)

        return heap


    # insert at the end position of the array
    # then increase the size by 1
    # then we need to bubble up
    # TC: O(log n)
    def insert(self, key: int) -> None:
        self.q.append(key)
        self.q_size += 1

        self._bubble_up(self.q_size - 1)


    # overwrites the first node's value with the last element in the array
    # then we bubble down
    # TC: O(log n)
    def delete_max(self) -> int:
        if self._is_empty():
            raise IndexError("Heap is currently empty")

        max_elem = self.q[0]
        self.q_size -= 1

        if self.q_size > 0:
            self.q[0] = self.q[-1]
            self._bubble_down(0)

        self.q.pop()
        return max_elem


    def _is_empty(self) -> bool:
        return self.q_size == 0


    # we need to adjust to make the index 1-based
    # and then adjust it back to be zero-based
    def _parent_index(self, index: int) -> int:
        one_based_index = index + 1
        
        return (one_based_index // 2) - 1


    def _has_parent(self, index: int) -> bool:
        return self._parent_index(index) >= 0


    def _children_index(self, index: int) -> tuple[int, int]:
        return (index * 2 + 1, index * 2 + 2)


    # we need to adjust to make the index 1-based
    #   due to edge case that index 0 * 2 always yields 0
    def _has_children(self, index: int) -> bool:
        left_child_index, _ = self._children_index(index)

        # just need to check for left_child_index
        # since this is a complete binary tree, if there is right_child_index, there will be left_child_index
        return left_child_index < self.q_size


    # for bubble up
    # while the curr_value > parent_value, swap it
    def _bubble_up(self, index: int) -> None:
        curr_index = index
        while (parent_index := self._parent_index(curr_index)) >= 0:

            curr_value = self.q[curr_index]
            parent_value = self.q[parent_index]

            if curr_value <= parent_value:
                break
            
            self.q[curr_index], self.q[parent_index] = parent_value, curr_value
            curr_index = parent_index


    # for bubble down
    # while there is children AND while it is not biggest amongst its children 
    def _bubble_down(self, index: int) -> None:
        curr_index = index
        left_child_index, right_child_index = self._children_index(curr_index)
        
        while left_child_index < self.q_size:
            larger_child_index = left_child_index

            if right_child_index < self.q_size and self.q[right_child_index] > self.q[left_child_index]:
                larger_child_index = right_child_index

            if self.q[curr_index] >= self.q[larger_child_index]:
                break

            self.q[curr_index], self.q[larger_child_index] = self.q[larger_child_index], self.q[curr_index]
            
            curr_index = larger_child_index
            left_child_index, right_child_index = self._children_index(curr_index)

###############################################################################################################################################

# build a heap, with the faster construction, in place
def children_index(index: int) -> tuple[int, int]:
    return (index * 2 + 1, index * 2 + 2)


# n = size of heap
def heapify(arr: list[int], n: int, index: int) -> None:
    curr_index = index

    left_child_index, right_child_index = children_index(curr_index)

    while left_child_index < n:
        larger_child_index = left_child_index

        if right_child_index < n and arr[right_child_index] > arr[left_child_index]:
            larger_child_index = right_child_index

        if arr[curr_index] >= arr[larger_child_index]:
            break

        arr[curr_index], arr[larger_child_index] = arr[larger_child_index], arr[curr_index]
                    
        curr_index = larger_child_index
        left_child_index, right_child_index = children_index(curr_index)


def build_heap(arr: list[int]) -> None:
    heap_size = len(arr)

    for i in range(heap_size // 2 - 1, -1, -1):
        heapify(arr, heap_size, i)


def heap_sort(arr: list[int]) -> None:
    build_heap(arr)

    n = len(arr)

    for i in range(n - 1, -1, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)