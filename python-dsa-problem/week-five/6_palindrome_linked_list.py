from node import Node
from util import print_linked_list

def get_reversed_linked_list(h_node: Node):
    node = None
    current_node = h_node

    while current_node:
        temp = current_node.next_node

        current_node.next_node = node
        node = current_node

        current_node = temp

    return node


def is_palindrome_one(node: Node):
    slow = node
    fast = node

    while fast and fast.next_node:
        slow = slow.next_node
        fast = fast.next_node.next_node

    reversed_node = get_reversed_linked_list(slow)
    un_reversed_node = node

    while reversed_node is not None:
        if un_reversed_node.value != reversed_node.value:
            return False

        un_reversed_node = un_reversed_node.next_node
        reversed_node = reversed_node.next_node

    return True


head_node = Node(1,
                 Node(2,
                      Node(2,
                        Node(1))))

#print_linked_list(get_reversed_linked_list(head_node))
print(is_palindrome_one(head_node))