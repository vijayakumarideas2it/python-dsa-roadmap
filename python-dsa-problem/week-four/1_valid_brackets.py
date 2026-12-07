
def is_valid_brackets(ip_str):
    stack_list = []
    open_chars = {"(", "{", "["}

    for item in ip_str:
        if item in open_chars:
            stack_list.append(item)
        else:
            if item == ')' and (len(stack_list) == 0 or stack_list[-1] != '('):
                return False

            if item == '}' and (len(stack_list) == 0 or stack_list[-1] != '{'):
                return False

            if item == ']' and (len(stack_list) == 0 or stack_list[-1] != '['):
                return False

            stack_list.pop(-1)

    return len(stack_list) == 0

print(is_valid_brackets("((("))