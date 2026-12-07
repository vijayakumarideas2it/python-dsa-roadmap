from node import Node
from util import print_linked_list

def get_middle_item(node: Node):
    one_step_node = node
    two_step_node = node

    while two_step_node and two_step_node.next_node:
        one_step_node = one_step_node.next_node
        two_step_node = two_step_node.next_node.next_node

    return one_step_node


head = Node(1,
            Node(2,
                 Node(3, Node(4))))

print(get_middle_item(head))