from node import Node
from util import print_linked_list

def remove_nth_node_from_end(node: Node, n):
    head = Node(-1, node) # Add Dummy node for removing if first item
    slow_pointer = head
    fast_pointer = head

    counter = 0

    while counter < n and fast_pointer and fast_pointer.next_node:
        fast_pointer = fast_pointer.next_node
        counter += 1

    if counter < n:
        raise Exception("Can't delete nth index from end. Invalid n position in linked list")

    while fast_pointer.next_node:
        slow_pointer = slow_pointer.next_node
        fast_pointer = fast_pointer.next_node

    # now slow.next is the element to delete
    slow_pointer.next_node =  slow_pointer.next_node.next_node

    return head.next_node

head_node = Node(1,
                 Node(2,
                      Node(3,
                           Node(4,
                                Node(5)))))
res = remove_nth_node_from_end(head_node, 1)
print_linked_list(res)