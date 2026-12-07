
def get_daily_temperature(ip_list):
    n = len(ip_list)
    if n == 0:
        raise Exception("Invalid Inputs")

    result_arr = [0] * n
    stack = []
    for i in range(0, n):
        while stack and ip_list[i] > ip_list[stack[-1]]:
            index = stack.pop()
            result_arr[index] = i - index

        stack.append(i)

    return result_arr

print(get_daily_temperature([30, 40, 50, 60]))