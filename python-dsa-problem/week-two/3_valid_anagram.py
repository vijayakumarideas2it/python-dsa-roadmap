from collections import Counter

def is_valid_anagram_one(input_s, input_t):
    if len(input_s) != len(input_t):
        return False

    res_1 = Counter(input_s)
    res_2 = Counter(input_t)
    return res_1 == res_2


def is_valid_anagram_two(input_s, input_t):
    if len(input_s) != len(input_t):
        return False

    char_count = {}
    for ch in input_s:
        char_count[ch] = char_count.get(ch, 0) + 1

    for ch in input_t:
        if ch in char_count:
            exist_count = char_count[ch]
            if exist_count > 1:
                char_count[ch] = char_count[ch] - 1
            else:
                del char_count[ch]
        else:
            return False

    return True


print(is_valid_anagram_two("listen", "silent"))

