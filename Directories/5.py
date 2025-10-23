b = []
c = int(input())
for i in range (c):
    a = str(input())
    b.append(a)

filename = input("Enter the file name to save (e.g. fruits.txt): ")

with open(filename, 'w') as file:
    for item in b:
        file.write(item + '\n')

print(f"List has been written to '{filename}' successfully ✅")
