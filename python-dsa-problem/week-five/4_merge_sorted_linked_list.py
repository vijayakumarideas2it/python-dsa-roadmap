from node import Node
from util import print_linked_list

def merge_two_sorted_list(ll_1: Node, ll_2: Node):

    res_head = Node()
    current_node = res_head

    while ll_1 or ll_2:
        if ll_1 and ll_2:
            if ll_1.value < ll_2.value: # Move to ll_1.next node
                current_node.value = ll_1.value
                ll_1 = ll_1.next_node
            else:  # Move to ll_1.prev node
                current_node.value = ll_2.value
                ll_2 = ll_2.next_node

        elif ll_1 and ll_2 is None: # ll_2 is None so add all ll_1
            current_node.value = ll_1.value
            current_node.next_node = ll_1.next_node
            break

        else: # ll_1 is None so add all ll_2
            current_node.value = ll_2.value
            current_node.next_node = ll_2.next_node
            break

        current_node.next_node = Node()
        current_node = current_node.next_node

    return res_head

head_1 = Node(1,
            Node(3,
                 Node(5)))

head_2 = Node(2,
              Node(2,
                   Node(2,
                        Node(2))))

#print_linked_list(head_1)
#print_linked_list(head_2)
print_linked_list(merge_two_sorted_list(head_1, head_2))