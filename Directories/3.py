import os

path = input("Enter the path: ")

if os.path.exists(path):
    print(f"\nThe path '{path}' exists ✅")

    directory = os.path.dirname(path)
    print("Directory portion:", directory)

    filename = os.path.basename(path)
    print("File name portion:", filename)

else:
    print(f"\nThe path '{path}' does not exist ❌")
