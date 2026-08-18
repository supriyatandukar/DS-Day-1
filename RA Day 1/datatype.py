# Data Forensic Case
data = ["25", 25, 25.0, True, "True", [25], (25,), {25}, {"age": 25}, "hello", [1, 2, 2, 3], (1, 2, 2, 3), {1, 2, 2, 3}]

# find datatype

# print(type(data[0]))
# print(type(data[1]))
# print(type(data[2]))
# print(type(data[3]))
# print(type(data[4]))
# print(type(data[5]))
# print(type(data[6]))
# print(type(data[7]))

print("Data Types: ")
for item in data:
    print(item, '->', type(item))

# find collection
print("Collections: ")
for item in data:
    if type(item) in [list, tuple, dict, set]:
        print(item, "is a collection")

# investigate individual items
print("Investigation: ")
print(data[4][0])
print(data[5][1])
print(data[6]["name"])