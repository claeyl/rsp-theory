from __future__ import annotations

"""
A linked list is a data strucutre where elements are not stored contiguous in memory.
But it is still a collection type data structure

In order to keep track of the previous/subsequent element, each node has a `pointer`, which is a memory address to direct us to the next/prev element so we can traverse the collection

Pros:
- fast for insertions/deletions that are not at the end (provided we have reference to relevant node and don't need to traverse list)
- no need to resize/copy the collection as memory allocation is dynamic

Cons:
- random memory access N/A
- memory overhead due to each node having to also store pointers
"""

class ListNode:
    def __init__(self, val: int):
        self.next: ListNode | None = None
        self.val: int = val

"""
Some notes on implementation
    - If list is empty, head and tail is None
    - If list has 1 element, head and tail will be pointing at same node, so will be non-null
"""
class SinglyLinkedList:
    def __init__(self):
        self.head: ListNode | None = None
        self.tail: ListNode | None = None
        
        self.length: int = 0

    # O(1)
    def append(self, new_val: int) -> None:
        new_node = ListNode(new_val)

        # Case 1: list is empty
        if self.isempty():
            self.head = new_node
            self.tail = new_node

        # Case 2: list is non-empty
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.length += 1

    # O(1)
    def appendleft(self, new_val: int) -> None:
        new_node = ListNode(new_val)

        # Case 1: list is empty
        if self.isempty():
            self.head = new_node
            self.tail = new_node

        # Case 2: list is non-empty
        else:
            new_node.next = self.head
            self.head = new_node

        self.length += 1

    # O(n)
    def pop(self) -> int | None:
        if self.isempty():
            return None

        else:
            curr_tail = self.tail
            
            if self.length == 1:
                self.head = None
                self.tail = None
            else:
                new_tail = self.head
                while new_tail.next is not self.tail:
                    new_tail = new_tail.next
                
                new_tail.next = None
                self.tail = new_tail

            self.length -= 1
            return curr_tail.val

    # O(1)
    def popleft(self) -> int | None:
        if self.isempty():
            return None

        else:
            curr_head = self.head
            if self.length == 1:
                self.head = None
                self.tail = None
            else:
                self.head = curr_head.next

            self.length -=1 
            return curr_head.val

    # O(n)
    def get(self, index: int) -> int | None:
        if index >= len(self) or index < 0:
            return None

        curr = self.head
        for _ in range(index):
            curr = curr.next

        return curr.val

    # O(n)
    def contains(self, value: int) -> bool:
        curr = self.head

        while curr is not None:
            if curr.val == value:
                return True
            curr = curr.next

        return False

    # O(n)
    def insert(self, index: int, value: int) -> None:
        # largest value of index = len of list
        if index > len(self) or index < 0:
            raise IndexError("Index out of range")

        if index == 0:
            self.appendleft(value)
        elif index == len(self):
            self.append(value)
        else:
            before_node = self.head
            for _ in range(index - 1):
                before_node = before_node.next

            new_node = ListNode(value)
            new_node.next = before_node.next
            before_node.next = new_node

            self.length += 1

    # O(n)
    def delete(self, index: int) -> None:
        if index >= len(self) or index < 0:
            raise IndexError("Index out of range")

        if index == 0:
            self.popleft()
        elif index == len(self) - 1:
            self.pop()
        else:
            before_node = self.head
            for _ in range(index - 1):
                before_node = before_node.next

            before_node.next = before_node.next.next

            self.length -= 1

    # O(n)
    def reverse(self) -> None:
        curr = self.head
        
        # perform the swap first
        self.head, self.tail = self.tail, self.head

        prev = subq = None

        while curr is not None:
            subq = curr.next
            curr.next = prev
            prev = curr
            curr = subq

    # O(1)
    def isempty(self) -> bool:
        return self.head is None

    # O(n)
    def display(self) -> None:
        curr = self.head

        while curr is not None:
            print(curr.val, end=" -> ")
            curr = curr.next

        print("X")

    # O(1)
    def __len__(self) -> int:
        return self.length

## Testing Insertion
ll1 = SinglyLinkedList()

ll1.append(21)
ll1.append(47)
ll1.appendleft(9)
ll1.appendleft(34)
ll1.insert(4, 6)
ll1.display()

## Testing Deletion
ll2 = SinglyLinkedList()

ll2.append(71)
ll2.appendleft(6)
ll2.insert(2, 5)
ll2.display()

ll2.delete(2)
ll2.display()

## Testing Reverse
ll3 = SinglyLinkedList()

ll3.append(65)
ll3.append(67)
ll3.append(74)
ll3.append(82)
ll3.append(101)

ll3.display()
ll3.reverse()
ll3.display()