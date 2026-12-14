from __future__ import annotations
from collections import deque

class TreeNode:
    def __init__(self, val: int):
        self.left: TreeNode | None  = None
        self.right: TreeNode | None  = None
        self.val: int = val

"""
This BST does not support duplicate values
Most of these functions are recursive by nature, so there's a public callable interface, and a hypened prefixed one
"""
class BinarySearchTree:
    def __init__(self):
        self.root: TreeNode | None = None
        self.length = 0

    def __len__(self):
        return self.length

    def insert(self, value: int) -> None:
        self.root = self._insert(self.root, value)

    """
    For insertion, the key idea is that we want to return a TreeNode type
    The base case is if the current node we are looking at is None - this means we want to create a new node to be inserted AND return that new node
    Else we need to keep travelling down the BST to find a suitable point of insertion.
        - if the value we want to insert is < the current node's val, then we recurse left
        - if the value we want to insert is > the current node's val, then we recurse right
        - if the value we want to insert is == the current node's val, we don't want to do anything as this tree does not support duplicates
    For both of these recursive cases, we can do the shorthand of node.left OR node.right = res of recursive func call
    In the end, we want to return the root of the updated subtree
    """
    def _insert(self, node: TreeNode | None, value: int) -> TreeNode:
        if node is None:
            newNode = TreeNode(value)
            self.length += 1
            return newNode
        
        if value < node.val:
            node.left = self._insert(node.left, value)
        elif value > node.val:
            node.right = self._insert(node.right, value)
        return node
        

    # O(log n) amortised, O(n) worst case if tree is unbalanced
    def search(self, value: int) -> bool:
        return self._search(self.root, value)

    def _search(self, node: TreeNode | None, value: int) -> bool:
        if node is None:
            return False
        
        if node.val == value:
            return True

        if value < node.val:
            return self._search(node.left, value)
        else:
            return self._search(node.right, value)

    def find_min(self) -> int | None:
        if not self.root:
            return None
        
        currNode = self.root

        while currNode and currNode.left:
            currNode = currNode.left

        return currNode.val

    def find_max(self) -> int | None:
        if not self.root:
            return None
        
        currNode = self.root

        while currNode and currNode.right:
            currNode = currNode.right

        return currNode.val

    def successor(self, value: int) -> int | None:
        return self._successor(self.root, value)

    """
    For successor, we might not actually have a return value if the node is the largest in the BST
    Else there will be a successor

    So base case is if node is none, then we return None - case where node is largest OR tree is empty
    Then if the current node's value is larger than the target, we want to recurse to the current node's left subtree, cz continuing on to recurse right will just find us increasing larger values, not what we want. We want the next greater element.
        But we could come to a case where continuing to recurse left returns None so we need to explicitly check that
        Else we found a valid value. Since this code is inside the if statement of `node.val > target`, we can be assured that the value we found by recursing on the LHS is > target, so we can just return the minimum
    If the current node's value is < target, then we recurse right
    """
    def _successor(self, node: TreeNode | None, target: int) -> int | None:
        if node is None:
            return None

        if node.val > target:
            leftExploration = self._successor(node.left, target)

            if leftExploration is None:
                return node.val
            return leftExploration
        else:
            return self._successor(node.right, target)

    def predecessor(self, value: int) -> int | None:
        return self._predecessor(self.root, value)

    def _predecessor(self, node: TreeNode | None, target: int) -> int | None:
        if node is None:
            return None

        if node.val < target:
            rightExploration = self._predecessor(node.right, target)

            if rightExploration is None:
                return node.val
            return rightExploration
        else:
            return self._predecessor(node.left, target)

    def preorder(self) -> list[int]:
        preorderList = []
        self._preorder(self.root, preorderList)
        return preorderList

    def _preorder(self, node: TreeNode | None, preorderList: list[int]) -> None:
        if node is None:
            return
        preorderList.append(node.val)
        self._preorder(node.left, preorderList)
        self._preorder(node.right, preorderList)

    def inorder(self) -> list[int]:
            inorderList = []
            self._inorder(self.root, inorderList)
            return inorderList
    
    def _inorder(self, node: TreeNode | None, inorderList: list[int]) -> None:
        if node is None:
            return
        self._inorder(node.left, inorderList)
        inorderList.append(node.val)
        self._inorder(node.right, inorderList)
    
    def postorder(self) -> list[int]:
        postorderList = []
        self._postorder(self.root, postorderList)
        return postorderList

    def _postorder(self, node: TreeNode | None, postorderList: list[int]) -> None:
        if node is None:
            return
        self._postorder(node.left, postorderList)
        self._postorder(node.right, postorderList)
        postorderList.append(node.val)
    
    def levelorder(self, node: TreeNode | None) -> list[int]:
        if node is None:
            return []
        
        # we need a queue
        q = deque()
        q.append(node)
        levelorder: list[int] = []

        while q:
            currNode = q.popleft()
            levelorder.append(currNode.val)

            if currNode.left:
                q.append(currNode.left)

            if currNode.right:
                q.append(currNode.right)

        return levelorder

    def height(self) -> int:
        return self._height(self.root)

    def _height(self, node: TreeNode | None) -> int:
        if node is None:
            return 0

        return 1 + max(self._height(node.left), self._height(node.right))

    # helper func for delete
    def _find_next_greater(self, node: TreeNode | None, target: int) -> TreeNode | None:
        if node is None:
            return None

        if node.val > target:
            leftExploration = self._find_next_greater(node.left, target)
            if leftExploration is None:
                return node
            return leftExploration
        else:
            return self._find_next_greater(node.right, target)
    
    def delete(self, value: int) -> None:
        self.root = self._delete(self.root, value)

    def _delete(self, node: TreeNode | None, value: int) -> TreeNode | None:
        if node is None:
            return None

        if value < node.val:
            node.left = self._delete(node.left, value)
        elif value > node.val:
            node.right = self._delete(node.right, value)
        else:   # we found the current node to delete
            # Case 1: it is a leaf node. We just return None
            if node.left is None and node.right is None:
                self.length -= 1
                return None
            # Case 2: it has 1 child. For this, we just return the child
            elif node.left is None or node.right is None:
                self.length -= 1
                return node.left if node.left else node.right
            # Case 3: it has 2 children
            else:
                # We need to find the maximum val from left subtree OR the minimum val from the right subtree
                # In this impl, we choose the minimum val from the right subtree
                successorNode = self._find_next_greater(node.right, node.val)   # successorNode should NEVER be null as we are only finding the next greater elem if there is a right child
                assert successorNode is not None
                node.val = successorNode.val
                node.right = self._delete(node.right, successorNode.val)
        
        return node

                
