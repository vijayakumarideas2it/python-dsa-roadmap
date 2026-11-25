# Level 2 — Recursion with arrays and strings
#
# - Reverse string
# - Find maximum
# - Sum of array
# - Check palindrome
# - Check whether an array is sorted
# - Find an element recursively

def reverse_string(s):
    if len(s) == 0:
        return ""

    return reverse_string(s[1:]) + s[0]

def find_max(numbers):
    if len(numbers) == 1:
        return numbers[0]

    max_no = find_max(numbers[1:])
    if numbers[0] > max_no:
        return numbers[0]
    else:
        return max_no

def sum_of_array(numbers, index):
    if len(numbers) <= index:
        return 0

    return numbers[index] + sum_of_array(numbers, index+1)

cache = {}
def fibonacci(n):
    if n <= 1:
        return n

    if n in cache:
        return cache[n]

    result = fibonacci(n-1) + fibonacci(n-2)

    cache[n] = result

    return result

# print(fibonacci(8))

def is_palindrome(s):
    n = len(s)
    if len(s) == 0:
        return True

    if s[0] != s[-1]:
        return False

    return is_palindrome(s[1:n-1])

#print(is_palindrome("abba"))

def is_sorted(numbers, index=0):
    if index == len(numbers) - 1:
        return True

    if numbers[index] > numbers[index + 1]:
        return False

    return is_sorted(numbers, index+1)

#print(is_sorted([10,20,30,40,50, 43], 0))


def calculate_sum(input_ls):
    total = 0

    for item in input_ls:

        if type(item) == list:
            total = total + calculate_sum(item)
        else:
            total = total + item

    return total


def r_calculate_sum(input_list, index):
    if len(input_list) == index:
        return 0

    total = 0
    if type(input_list[index]) == list:
        total = total + r_calculate_sum(input_list[index], 0)
    else:
        total = total + input_list[index]

    total = total + r_calculate_sum(input_list, index + 1)

    return total


print(r_calculate_sum([1,[2,[3,4],5],6], 0))



