
def reverse_string_one(input_str):
    char_list = list(input_str)
    start_index = 0
    end_index = len(char_list)-1

    while start_index <= end_index:
        char_list[start_index], char_list[end_index] = char_list[end_index], char_list[start_index]
        start_index += 1
        end_index -= 1

    return "".join(char_list)

def reverse_string_two(input_str):
    reversed_object = reversed(input_str)
    return "".join(reversed_object)


def reverse_string_three(input_str):
    return input_str[::-1]


print(reverse_string_three("water can"))