import random

# InitRandom

list_of_numbers: list[int] = []

for i in range(20, 0, -1):
    rand = random.randint(-49, 50)
    list_of_numbers.append(rand)


# print(list_of_numbers)

list_reversed_numbers: list[int] = []


for n in range(len(list_of_numbers) - 1, -1, -1):
    list_reversed_numbers.append(list_of_numbers[n])

print(list_reversed_numbers)

count = len(list_reversed_numbers) // 2 - 1

print(count)

for num in range(0, count, 1):
    tmp = list_reversed_numbers[num]
    list_reversed_numbers[num] = list_reversed_numbers[
        len(list_reversed_numbers) - num - 1
    ]
    list_reversed_numbers[len(list_reversed_numbers) - num - 1] = tmp

print(list_reversed_numbers)
