
def n_largest_number_one(input_list, n):
    if len(input_list) < n:
        raise Exception("Invalid input list")

    index = 0

    while index < n:
        max_element = input_list[index]
        max_index = index

        for i in range(index+1, len(input_list)):
            if max_element < input_list[i]:
                max_element = input_list[i]
                max_index = i

        input_list[index], input_list[max_index] = input_list[max_index], input_list[index]
        index += 1

    return input_list[n-1]

def second_largest_number_one(input_list):
    largest_number = input_list[0]
    for no in input_list:
        if largest_number < no:
            largest_number = no

    second_largest = input_list[0]
    for no in input_list:
        if second_largest < no and largest_number != no:
            second_largest = no

    return second_largest

#print(second_largest_number_one([10, 25, 8, 45, 32, 15]))

def second_largest_number_two(input_list):
    if len(input_list) < 2:
        raise ValueError("Invalid input")

    largest = input_list[0]
    s_largest = None

    for no in input_list:
        if largest < no:
            s_largest = largest
            largest = no

        if largest != no and (s_largest is None or s_largest < no):
            s_largest = no

        print(largest, s_largest)

    if s_largest is None:
        return "No second-largest distinct number"

    return s_largest

print(second_largest_number_two([-100, -200, -300]))