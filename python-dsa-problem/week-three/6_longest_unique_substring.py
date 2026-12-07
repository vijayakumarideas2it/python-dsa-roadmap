
def get_longest_substring_one(ip_str):
    max_str = ""
    max_length = 0

    for index in range(len(ip_str)):
        current_char = ip_str[index]
        if current_char in max_str:
            slice_index = max_str.index(current_char)
            max_str = max_str[slice_index:]
        else:
            max_str = max_str + current_char

        if max_length < len(max_str):
            max_length = len(max_str)

    return max_length

def get_longest_substring_two(ip_str):
    unique_start_index = 0
    char_pos = {}
    max_length = 0
    for index in range(len(ip_str)):
        current_char = ip_str[index]
        if current_char in char_pos and char_pos[current_char] >= unique_start_index:
            unique_start_index = char_pos[current_char] + 1

        char_pos[current_char] = index
        max_seq_count = index - unique_start_index + 1

        if max_length < max_seq_count:
            max_length = max_seq_count


    return max_length


print(get_longest_substring_two("abcabcbb"))