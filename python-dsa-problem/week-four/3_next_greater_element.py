
def get_next_greater_element_one(ip_list):

    if len(ip_list) == 0:
        raise Exception("Invalid input")

    start_index = 0
    max_element = ip_list[0]
    for i in range(1, len(ip_list)):
        if max_element < ip_list[i]:
            max_element = ip_list[i]
            while i > start_index:
                ip_list[start_index] = ip_list[i]
                start_index += 1
            start_index = i

    while len(ip_list) > start_index:
        ip_list[start_index] = -1
        start_index += 1

    return ip_list


def get_next_greater_element(ip_list):
    if len(ip_list) == 0:
        raise Exception("Invalid input")

    res_stack = [-1] * len(ip_list)
    stack = []

    for i in range(len(ip_list)):
        while stack and ip_list[i] > ip_list[stack[-1]]:
            prev_index = stack.pop()
            res_stack[prev_index] = ip_list[i]

        stack.append(i)

    return res_stack





print(get_next_greater_element([5, 3, 8, 4, 2, 10, 6]))