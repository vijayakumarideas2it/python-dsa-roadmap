from node import Node

def print_linked_list(node: Node):
    print("############################")
    while node:
        print(node.value)
        node = node.next_node

    print("############################")