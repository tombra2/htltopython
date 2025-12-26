import random

# -----SAM3--------

list_of_random_numbers: list[int] = []


for i in range(0, 20):
    list_of_random_numbers.append(random.randint(5, 15))

print(list_of_random_numbers)


summe = 0
min = float("inf")
max = float("-inf")

for num in list_of_random_numbers:
    summe += num
    if num < min:
        min = num
    if num > max:
        max = num

avg = summe / len(list_of_random_numbers)

print(f"Summe: {summe}")
print(f"max Wert: {max}")
print(f"min Wert: {min}")
print(f"avg Wert: {avg}")

# Calculation der geraden Elemente im Array(List)

count = 0

even_list: list[int] = []

for i in range(0, len(list_of_random_numbers), 1):
    if i % 2 == 0:
        count += 1
        even_list.append(list_of_random_numbers[i])

print(f"Count: {count}")
print(even_list)

## Multiplication von 2 list

list_of_count: list[int] = [1, 2, 3]
list_of_prices: list[float] = [1.99, 3.99, 2.99]
summe = 0

for i in range(3):
    summe += list_of_count[i] * list_of_prices[i]


print(summe)
