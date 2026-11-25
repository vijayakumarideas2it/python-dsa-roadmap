
def longest_consecutive(ip_list):
    res_set = set(ip_list)
    max_count = 0

    for item in res_set:
        current_count = 1

        if item-1 in res_set:
            continue

        while item+1 in res_set:
            current_count += 1
            item = item+1

        if max_count < current_count:
            max_count = current_count

    return max_count

print(longest_consecutive([]))