from functools import reduce

b = []
c = int(input())
for i in range (c):
    a = int(input())
    b.append(a)


result = reduce(lambda x, y: x * y, b)

print("The product of all numbers is:", result)
