
def remove_duplicate_one(ip_list):
    if len(ip_list) == 0:
        return []

    non_repeat_index = 1
    index = 1

    while index < len(ip_list):
        if ip_list[index - 1] != ip_list[index]: # Not Equal
            ip_list[non_repeat_index] = ip_list[index]
            non_repeat_index += 1

        index += 1

    return ip_list[0:non_repeat_index]

print(remove_duplicate_one([1,1,1,1,1,1,1, 33, 44]))