class Node:

    def __init__(self, value = None, next_node= None):
        self.value = value
        self.next_node = next_node

    def __str__(self):
        return f"Node(value={self.value}, next_node={self.next_node})"
