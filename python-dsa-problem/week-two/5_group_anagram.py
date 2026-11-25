def group_anagram_list_one(ip_list):
    res_dict = {}

    for item in ip_list:
        sorted_item = "".join(sorted(item))
        if sorted_item in res_dict:
            res_dict[sorted_item].append(item)
        else:
            res_dict[sorted_item] = [item]

    return res_dict.values()

#print(group_anagram_list_one(["eat", "tea", "tan", "ate", "nat", "bat"]))



def group_anagram_list_two(ip_list):
    res_dict = {}

    def get_word_frequency(word):
        word_freq_list = [0] * 26
        adjusting_index = ord('a')
        for i in range(len(word)):
            index = ord(word[i]) - adjusting_index
            word_freq_list[index] =  word_freq_list[index] + 1

        return tuple(word_freq_list)


    for item in ip_list:
        key = get_word_frequency(item)
        if key in res_dict:
            res_dict[key].append(item)
        else:
            res_dict[key] = [item]

    return list(res_dict.values())


print(group_anagram_list_two(["eat", "tea", "tan", "ate", "nat", "bat"]))