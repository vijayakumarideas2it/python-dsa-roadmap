
def rotate_array_by_k_one(input_list, k):
    n = len(input_list)

    if n == 0:
        return []

    k = k % n
    result = [0] * len(input_list)

    for index, element in enumerate(input_list):
        new_index = (index + k) % n
        result[new_index] = element

    return result


def rotate_array_by_k_two(input_list, k):

    def reverse_list(list_item, start_index, end_index):
        while start_index < end_index:
            list_item[start_index], list_item[end_index] = list_item[end_index], list_item[start_index]
            start_index += 1
            end_index -= 1

    n = len(input_list)
    if n == 0:
        return []

    # find the balanced rotation
    k = k % n

    # No need to rotate anything
    if k == 0:
        return input_list

    # 1. Reverse entire array
    reverse_list(input_list, 0, n-1)

    # 2. Reverse elements till Kth position
    reverse_list(input_list, 0, k - 1)

    # 3. Reverse element after Kth position
    reverse_list(input_list, k, n-1)

    return input_list


print(rotate_array_by_k_two([1,2,3,4,5,6,7], 6))
