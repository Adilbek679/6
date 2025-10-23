word = input()

a = sum(1 for i in word if i.isupper())
b = sum(1 for j in word if j.islower())

print(a)
print(b)
