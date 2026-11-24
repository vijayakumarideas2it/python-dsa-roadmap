
def get_first_unique_char(ip_str):
    if len(ip_str) == 1:
        return 0

    char_count = {}
    for ch in ip_str:
        char_count[ch] = char_count.get(ch, 0) + 1

    for key, value in char_count.items():
        if value == 1:
            return key

    return None


def get_first_unique_char_pos(ip_str):
    if len(ip_str) == 1:
        return 0

    char_count = {}
    char_index = {}
    for index, ch in enumerate(ip_str):
        char_count[ch] = char_count.get(ch, 0) + 1
        char_index[ch] = index

    for key, value in char_count.items():
        if value == 1:
            return char_index[key]

    return None

print(get_first_unique_char_pos("loveleetcode"))