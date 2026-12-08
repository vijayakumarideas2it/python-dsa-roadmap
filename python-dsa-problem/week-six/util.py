from collections import deque

from node import Node

#  Left, Root, Right
def in_order_traversal(root: Node):
    if root is None:
        return None

    in_order_traversal(root.left)
    print(root.value)
    in_order_traversal(root.right)
    return root


# Root, Left, Right
def pre_order_traversal(root: Node):
    if root is None:
        return None

    print(root.value)
    pre_order_traversal(root.left)
    pre_order_traversal(root.right)
    return root


# Left, Right, Root
def post_order_traversal(root: Node):
    if root is None:
        return None

    post_order_traversal(root.left)
    post_order_traversal(root.right)
    print(root.value)
    return root

def leve_order_traversal(root: Node):
    queue = deque()
    if root:
        queue.append(root)

    while queue:
        item = queue.popleft()
        print(item.value)

        if item.left:
            queue.append(item.left)

        if item.right:
            queue.append(item.right)


def get_maximum_depth(root: Node):
    if root is None:
        return 0

    left_height = get_maximum_depth(root.left)
    right_height = get_maximum_depth(root.right)

    return 1+ max(left_height, right_height)

def get_min_depth(root: Node):
    if root is None:
        return 0

    if root.left is None:
        return 1 + get_min_depth(root.right)

    if root.right is None:
        return 1 + get_min_depth(root.left)

    left_height = get_min_depth(root.left)
    right_height = get_min_depth(root.right)

    return 1 + min(left_height, right_height)

def is_valid_bst(root: Node):
    if root is None:
        return True

    if root.left and root.right:
        if root.value < root.left.value or root.value > root.right.value:
            return False

        return is_valid_bst(root.left) and is_valid_bst(root.right)


    if root.left is None:
        if root.value > root.right.value:
            return False

        return is_valid_bst(root.right)

    if root.right is None:
        if root.value < root.left.value:
            return False

        return is_valid_bst(root.left)

    return True

