from functools import reduce

## Map


words = ["haus", "baum", "auto"]

new_words = map(lambda word: word.upper(), words)

print(list(new_words))

## Filter

fruits = ["apfel", "auto", "boot", "arm"]

new_fruits = filter(lambda fruit: fruit.startswith("a"), fruits)

print(list(new_fruits))


## Reduce


words = ["Python", "ist", "cool"]

new_words = reduce(lambda a, b: a + " " + b, words)

print(new_words)
