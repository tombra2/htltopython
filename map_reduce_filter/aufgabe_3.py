# Map

scores = {
    "Alice": 10,
    "Bob": 5,
    "Charlie": 8,
}

names = map(lambda name: name.upper(), scores.keys())

print(list(names))


## Filter

hight_scores = filter(
    lambda score: score > 8,
)
