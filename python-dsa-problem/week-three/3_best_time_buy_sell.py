
def get_best_time(ip_list):
    if len(ip_list) <= 1: # empty list and one item. so profit 0
        return 0

    min_stock = ip_list[0]
    max_profit = 0

    for index in range(1, len(ip_list)):

        if ip_list[index] < min_stock:
            min_stock = ip_list[index]
        else:
            diff = ip_list[index] - min_stock
            if max_profit < diff:
                max_profit = diff

    return max_profit

print(get_best_time([]))