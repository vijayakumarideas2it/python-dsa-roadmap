
def contains_duplicate(input_list):
    if len(input_list) <= 1:
        return False

    number_trace = set()
    for no in input_list:
        if no in number_trace:
            return True

        number_trace.add(no)

    return False

print(contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]))
