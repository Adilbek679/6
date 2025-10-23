import os

path = input("Enter the path: ")

print(f"\nChecking access for: {path}\n")

if os.path.exists(path):
    print("Path exists: Yes ✅")
else:
    print("Path exists: No ❌")
    exit()  

if os.access(path, os.R_OK):
    print("Readable: Yes ✅")
else:
    print("Readable: No ❌")

if os.access(path, os.W_OK):
    print("Writable: Yes ✅")
else:
    print("Writable: No ❌")

if os.access(path, os.X_OK):
    print("Executable: Yes ✅")
else:
    print("Executable: No ❌")
