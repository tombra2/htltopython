import random

# InitRandom

list_of_numbers: list[int] = []

for i in range(0, 15):
    rand = random.randint(10, 101)
    list_of_numbers.append(rand)
    print(list_of_numbers)


print(list_of_numbers)
