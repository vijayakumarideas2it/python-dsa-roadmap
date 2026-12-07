
def container_with_most_water(ip_list):
    if len(ip_list) <= 1:
        return 0

    li = 0
    ri = len(ip_list) - 1
    max_water = 0

    while li < ri:
        width = ri - li
        if ip_list[li] > ip_list[ri]:
            level = ip_list[ri]
            ri -= 1
        else:
            level = ip_list[li]
            li += 1

        current_max = width * level
        if max_water < current_max:
            max_water = current_max

    return max_water

print(container_with_most_water([1, 3, 2, 5, 4]))