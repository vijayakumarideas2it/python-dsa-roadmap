def move_zeroes(input_list):
    non_zero_index = 0
    for index, no in enumerate(input_list):
       if no != 0:
           if non_zero_index != index:
               input_list[non_zero_index] = input_list[index]
               input_list[index] = 0

           non_zero_index += 1

    return input_list

print(move_zeroes([4, 0, 5, 0, 0, 8, 2]))
