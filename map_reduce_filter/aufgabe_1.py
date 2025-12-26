from functools import reduce

numbers = [1, 2, 3, 4, 5]


## Map

print(numbers)


list_of_new_numbers = map(lambda x: x * 2, numbers)
print(list(list_of_new_numbers))

list_of_even_numbers = filter(lambda x: x % 2 == 0, numbers)
print(list(list_of_even_numbers))


def add(acc, num):
    return acc + num


sum_of_numbers = reduce(add, numbers)
print(sum_of_numbers)
