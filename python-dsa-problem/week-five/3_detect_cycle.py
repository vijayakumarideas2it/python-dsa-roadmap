from node import Node
from util import print_linked_list

def is_cycled_linked_list(node: Node):
    if node is None or node.next_node is None: # Only contains none or single node
        return False

    one_step_node = node
    two_step_node = node.next_node

    while two_step_node and two_step_node.next_node:
        if one_step_node is two_step_node:
            return True

        one_step_node = one_step_node.next_node
        two_step_node = two_step_node.next_node.next_node
    

    return False

node_1 = Node(1)
node_2 = Node(2)
node_3 = Node(3)
node_4 = Node(4)
node_5 = Node(5)

node_1.next_node = node_2
node_2.next_node = node_3
node_3.next_node = node_4
node_4.next_node = node_5

# Cycle reference
#node_5.next_node = node_3


print(is_cycled_linked_list(node_1))