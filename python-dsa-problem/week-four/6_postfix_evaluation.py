
def get_postfix_evaluation(ip_list):
    if len(ip_list) == 0:
        raise Exception("Empty List")

    def get_value(b, a, operator):
        if operator == "+":
            return a + b
        elif operator == "-":
            return a - b
        elif operator == "*":
            return a * b
        else:
            return int(a/b)


    operator_list = ["+", "-", "*", "/"]
    stack = []

    for item in ip_list:

        if item in operator_list:
            if len(stack) > 1:
                result = get_value(stack.pop(), stack.pop(), item)
                stack.append(result)
            else:
                raise Exception("Invalid Input")
        else:
            stack.append(int(item))

    if len(stack) == 1:
        return stack.pop()
    else:
        return None


print(get_postfix_evaluation(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]))