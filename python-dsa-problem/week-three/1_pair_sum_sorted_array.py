
def pair_sum_one(ip_list, target):
    if len(ip_list) == 0:
        return []

    s_index = 0
    e_index = len(ip_list) - 1

    while s_index < e_index:
        pair_sum = ip_list[s_index] + ip_list[e_index]
        if pair_sum == target:
            return [ip_list[s_index], ip_list[e_index]]
        elif pair_sum > target:
            e_index -= 1
        else:
            s_index += 1

    return []

print(pair_sum_one([1, 2, 4, 6, 8, 9], 10))

def pair_sum_two(ip_list, target):
    if len(ip_list) == 0:
        return []

    pair_sum_list = []
    s_index = 0
    e_index = len(ip_list) - 1

    while s_index < e_index:
        pair_sum = ip_list[s_index] + ip_list[e_index]
        if pair_sum == target:
            pair_sum_list.append( [ip_list[s_index], ip_list[e_index]])
            s_index += 1
            e_index -= 1
        elif pair_sum > target:
            e_index -= 1
        else:
            s_index += 1

    return pair_sum_list