def get_maximum_subarray_sum(input_list):
    if len(input_list) == 0:
        return 0

    max_sum = input_list[0]
    compute_sum = 0

    for no in input_list:
        compute_sum += no

        max_sum = max(max_sum, compute_sum)
        compute_sum = max(compute_sum, no)

    return max_sum

def get_maximum_subarray_sum_with_elements(input_list):
    if len(input_list) == 0:
        return 0, []

    max_sum = input_list[0]
    max_sum_elements = []
    current_sum = 0
    current_sum_elements = []

    for no in input_list:
        current_sum += no

        if current_sum < no:
            current_sum = no
            current_sum_elements = [no]
        else:
            current_sum_elements.append(no)

        if max_sum < current_sum:
            max_sum = current_sum
            max_sum_elements = current_sum_elements.copy()

    return max_sum, max_sum_elements

print(get_maximum_subarray_sum_with_elements([-2, 1, -3, 4, -1, 2, 1, -5, 4]))