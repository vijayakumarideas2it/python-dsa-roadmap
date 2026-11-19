def two_sum(input_list, target_sum):
    if len(input_list) == 0:
        raise ValueError("Invalid input for target sum")

    result_dict = {}
    for index, no in enumerate(input_list):
        if no in result_dict:
            return result_dict[no] , index

        result_dict[target_sum-no] = index

    return -1, -1

print(two_sum([3, 2,4], 6))