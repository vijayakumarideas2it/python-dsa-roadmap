from node import Node
from util import in_order_traversal, pre_order_traversal, post_order_traversal, leve_order_traversal, get_maximum_depth

root_tree = Node(1,
                 left=Node(2,
                           left=Node(4,
                                     left=Node(66))),
                 right=Node(3))

print(get_maximum_depth(root_tree))

