
class TwoStackQueue:

    def __init__(self):
        self.append_queue = []
        self.pop_queue = []

    def enqueue(self, element):
        self.append_queue.append(element)

    def get_next_items(self):
        if len(self.pop_queue) > 0:
            return

        while len(self.append_queue) > 0:
            self.pop_queue.append(self.append_queue.pop())

    def dequeue(self):
        self.get_next_items()

        if len(self.pop_queue) == 0:
            raise Exception("No Element in stack")

        return self.pop_queue.pop()

    def peek(self):
        self.get_next_items()
        if len(self.pop_queue) == 0:
            raise Exception("No Element in stack")

        return self.pop_queue[-1]

queue = TwoStackQueue()
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
print(queue.peek())
print(queue.dequeue())
print(queue.dequeue())
queue.enqueue(40)
print(queue.peek())
print(queue.dequeue())
print(queue.dequeue())