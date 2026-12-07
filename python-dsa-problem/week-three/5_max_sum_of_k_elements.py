
def max_sum_of_k_elements(ip_list, k):
    if len(ip_list) < k :
        raise Exception("Invalid input")

    current_sum = 0

    for index in range(k): # Add first k number sum
        current_sum += ip_list[index]

    max_sum = current_sum
    for index in range(k, len(ip_list)):
        current_sum = current_sum - ip_list[index-k] # Subtract the previous element
        current_sum = current_sum + ip_list[index] # Add current element to get k numbers sum

        if max_sum < current_sum:
            max_sum = current_sum

    return max_sum

print(max_sum_of_k_elements([4, 2, 1, 7, 8, 1, 2], 3))