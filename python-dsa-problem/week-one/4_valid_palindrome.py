
def is_valid_palindrome_one(input_str):
    alpha_numeric_generator = (char.lower() for char in input_str if char.isalnum())
    alpha_numeric_content = "".join(alpha_numeric_generator)

    start_index = 0
    end_index = len(alpha_numeric_content) - 1
    while start_index < end_index:
        if alpha_numeric_content[start_index] != alpha_numeric_content[end_index]:
            return False

        start_index += 1
        end_index -=1

    return True

def is_valid_palindrome_two(input_str):

    def get_next_char_index(last_index, is_left_to_right):
        while 0 <= last_index < len(input_str) and not input_str[last_index].isalnum():
            if is_left_to_right:
                last_index += 1
            else:
                last_index -= 1

        return last_index

    stat_index = 0
    end_index = len(input_str) - 1
    while stat_index < end_index:
        stat_index = get_next_char_index(stat_index, True)
        end_index = get_next_char_index(end_index, False)

        if stat_index >= end_index:
            break


        if input_str[stat_index].lower() != input_str[end_index].lower():
            return False

        stat_index += 1
        end_index -= 1

    return True



print(is_valid_palindrome_two("PPP"))