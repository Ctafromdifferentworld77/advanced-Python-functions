numbers1 = [1, 2, 3]

numbers2 = [4, 5, 6]


result = map(lambda X, Y: X + Y, numbers1, numbers2)

print("Addition of two lists")
print(list(result))
