
# 1. Print Subset of numbers in array
def print_subset(numbers, i, ls):
    if i == len(numbers):
        print(ls)
        return

    ls.append(numbers[i])
    print_subset(numbers, i+1, ls)
    ls.pop()
    print_subset(numbers, i+1, ls)

#print_subset([1,2,3], 0, [])

# 2. Return List of Subset of numbers in array
def get_number_subset(numbers, i, ls, res):
    if i == len(numbers):
        res.append(ls.copy())
        return

    ls.append(numbers[i])
    get_number_subset(numbers, i+1, ls, res)
    ls.pop()
    get_number_subset(numbers, i+1, ls, res)


result = []
get_number_subset([1,2,3], 0, [],result)
print(result)

# 3. Print Sum of subsets in the array
def print_subarray_sum(numbers, i, sum):
    if i == len(numbers):
        print(sum)
        return

    print_subarray_sum(numbers, i+1, sum+numbers[i])
    print_subarray_sum(numbers, i+1, sum)


print_subarray_sum([1,2,3], 0, 0)

