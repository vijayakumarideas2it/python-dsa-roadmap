

def get_factorial(no):
    if no <= 1:
        return 1

    return no * get_factorial(no-1)

def get_sum_of_digits(no):
    print(no)
    if no == 0:
        return 0

    return no % 10 + get_sum_of_digits(no//10)

def get_reversed_no_normal(no):
    reversed_no = 0

    while no > 0:
        reversed_no = (reversed_no * 10) + (no % 10)
        no = no // 10

    print(reversed_no)



def get_fibonacci(no):
    if no <= 1:
        return no

    return get_fibonacci(no-1) + get_fibonacci(no-2)

print(get_fibonacci(8))
