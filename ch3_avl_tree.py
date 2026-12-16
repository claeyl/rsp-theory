from __future__ import annotations

class AvlNode:
    def __init__(self, val: int):
        self.left: AvlNode | None  = None
        self.right: AvlNode | None  = None
        self.val: int = val
        self.height: int = 1

class AvlTree:
    def __init__(self):
        self.root: AvlNode | None = None

    def search(self, value: int) -> bool:
        # iterative approach
        node = self.root

        while node is not None:
            if value == node.val:
                return True
            elif value < node.val:
                node = node.left
            else:
                node = node.right

        return False

    def insert(self, value: int) -> None:
        self.root = self._insert(self.root, value)

    """
    Every time we return from a recursive insertion call, we process the immediate parent
    The newly created leaf doesn't need processing cz the height is initialised correctly
    """
    def _insert(self, node: AvlNode | None, value: int) -> AvlNode:
        # the first part of insertion should be the same
        if node is None:
            newNode = AvlNode(value)
            return newNode
        elif value == node.val:
            return node
        elif value < node.val:
            node.left = self._insert(node.left, value)
        else:
            node.right = self._insert(node.right, value)
        
        return self._rebalance(node)

    def _height(self, node: AvlNode | None) -> int:
        if node is None:
            return 0

        return node.height

    def _updateHeight(self, node: AvlNode) -> None:
        node.height = 1 + max(
            self._height(node.left),
            self._height(node.right)
        )

    def _rotateRight(self, node: AvlNode) -> AvlNode:
        newParent = node.left
        # the line below is to silence the type checker
        assert newParent is not None

        node.left = newParent.right
        newParent.right = node

        # recalculate height
        self._updateHeight(node)
        self._updateHeight(newParent)

        return newParent

    def _rotateLeft(self, node: AvlNode) -> AvlNode:
        newParent = node.right
        assert newParent is not None

        node.right = newParent.left
        newParent.left = node

        self._updateHeight(node)
        self._updateHeight(newParent)

        return newParent

    def _balanceFactor(self, node: AvlNode) -> int:
        return self._height(node.left) - self._height(node.right)

    def delete(self, value: int) -> None:
        self.root = self._delete(self.root, value)

    def _delete(self, node: AvlNode | None, value: int) -> AvlNode | None:
        if node is None:
            return None
        elif value < node.val:
            node.left = self._delete(node.left, value)
        elif value > node.val:
            node.right = self._delete(node.right, value)
        else:
            # Case 1: leaf node
            if node.left is None and node.right is None:
                return None
            # Case 2: only 1 child
            elif node.left is None or node.right is None:
                return node.left if node.left else node.right
            # Case 3: 2 children
            else:
                # find in order successor
                successor = node.right
                while successor.left is not None:
                    successor = successor.left

                # overwrite curr node's value
                node.val = successor.val

                # recursively call delete
                node.right = self._delete(node.right, successor.val)

        return self._rebalance(node)


    def _rebalance(self, node: AvlNode) -> AvlNode:
        # update the node height after insertion
        self._updateHeight(node)

        # perform the balancing if needed
        balanceFactor = self._balanceFactor(node)

        # left height > right height
        if balanceFactor > 1:
            # LR (left-right) case
            if node.left is not None and self._balanceFactor(node.left) < 0:
                # we want to left rotate the node's left child
                node.left = self._rotateLeft(node.left)
            # LL (left-left) case, as well as LR (left-right) case
            #   Note after the if statement above, the LR case will look like the LL case
            return self._rotateRight(node)

        # right height > left height
        elif balanceFactor < -1:
            # RL (right-left) case
            if node.right is not None and self._balanceFactor(node.right) > 0:
                # we want to right rotate the node's right child
                node.right = self._rotateRight(node.right)
            return self._rotateLeft(node)

        return node