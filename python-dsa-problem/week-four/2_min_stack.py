

class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, element):
        self.stack.append(element)

        if len(self.min_stack) == 0:
            self.min_stack.append(element)
        else:
            top_min = self.min_stack[-1]
            if top_min > element:
                self.min_stack.append(element)
            else:
                self.min_stack.append(top_min)

    def pop(self):
        if len(self.stack) == 0:
            raise Exception("Empty Stack")

        self.min_stack.pop()
        return self.stack.pop()

    def top(self):
        if len(self.stack) == 0:
            raise Exception("Empty Stack")

        return self.stack[-1]

    def get_min(self):
        if len(self.stack) == 0:
            raise Exception("Empty Stack")

        return self.min_stack[-1]

def get_min(ip_list):
    if len(ip_list) == 0:
        return None

    stack = []
    min_stack = ip_list[0]
    stack.append(ip_list[0])

    for index in range(1, len(ip_list)):
        stack.append(ip_list[index])

        if min_stack > ip_list[index]:
            min_stack = ip_list[index]


    return min_stack

print(get_min([-2,0,-3]))