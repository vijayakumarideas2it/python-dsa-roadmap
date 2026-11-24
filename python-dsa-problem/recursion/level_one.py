# Level 1 — Recursion fundamentals
#
# - Base condition
# - Recursive relation
# - Call stack and return values
# - Linear and tree recursion

def sum_nums(no):
    if no == 0:
        return 0

    return no + sum_nums(no-1)


def factorial(no):
    if no == 1:
        return 1

    return no * factorial(no-1)


def reverse_strindddg(input_str, n):
    if n == 0:
        return input_str[0]

    return input_str[n] + reverse_strindddg(input_str, n-1)

#print(reverse_string("vijayakumar", 10))

def get_fibonacci_no(n):
    if n == 0 or n == 1:
        return n

    return get_fibonacci_no(n-1) + get_fibonacci_no(n-2)

#print(get_fibonacci_no(4))

def print_number(n):
    if n == 0:
        return

    print_number(n - 1)
    print(n)

def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n-1)

#print(sum_numbers(5))

def power(base, exponent):
    if exponent == 0: # Any number power 0 is 1
        return 1

    return base * power(base, exponent-1)

