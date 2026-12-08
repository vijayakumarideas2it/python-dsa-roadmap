
# Parameterised Recursion call
def get_sum_of_arr_one(ip_list, total_sum, index):
    if len(ip_list) == index:
        return total_sum

    return get_sum_of_arr_one(ip_list, total_sum + ip_list[index], index + 1)

# Functional Recursion call
def get_sum_of_arr_two(ip_list, i):
    if i == len(ip_list):
        return 0

    return ip_list[i] + get_sum_of_arr_two(ip_list, i+1)

input_list = [2,1,3,5]
#print(get_sum_of_arr_two(input_list, 0))

def get_fibonacci_no(n):
    if n <= 1:
        return n

    return get_fibonacci_no(n-1) + get_fibonacci_no(n-2)

print(get_fibonacci_no(2))

