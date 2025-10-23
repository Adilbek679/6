filename = input("Enter the file name or path: ")

try:
    with open(filename, 'r') as file:
        lines = file.readlines()
        print(f"The number of lines in '{filename}' is {len(lines)}")
except FileNotFoundError:
    print("Error: The file does not exist ❌")
except Exception as e:
    print("An error occurred:", e)
