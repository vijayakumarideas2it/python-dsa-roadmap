from node import Node
from util import print_linked_list

def get_reversed_linked_list(head_node: Node):
    node = None
    current_node = head_node

    while current_node:
        temp = current_node.next_node

        current_node.next_node = node
        node = current_node

        current_node = temp

    return node


def get_reverse_linked_list_recursive(head_node: Node):
    if head_node is None or head_node.next_node is None:
        return head_node


    new_head = get_reverse_linked_list_recursive(head_node.next_node)

    head_node.next_node.next_node = head_node
    head_node.next_node = None

    return new_head


head = Node(1,
            Node(2,
                 Node(3,
                      Node(4,
                           Node(5)))))

print_linked_list(get_reverse_linked_list_recursive(head))

#print_linked_list(head)
#print_linked_list(get_reversed_linked_list(head))

