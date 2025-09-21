#list comprehension = A concise way to create lists in python compact and easier to read than traditional loops [expressions for value in iterables if conition]

# doubles = []

# for x in range(1,11):
#   doubles.append(x * 2)

# print(doubles)

doubles = [x*2 for x in range(1,11)]
triples = [y*3 for y in range(1,11)]

print(doubles)
print(triples)

