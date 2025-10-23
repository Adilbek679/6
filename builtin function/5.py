b = []
c = int(input())
for i in range (c):
    a = str(input())
    b.append(a)
t = tuple(b)

result = all(t)

print(result)
