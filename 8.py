import os

file_path = input("Enter the file path to delete: ")

print(f"\nChecking file: {file_path}\n")

if not os.path.exists(file_path):
    print("❌ The specified path does not exist.")
else:
    if not os.path.isfile(file_path):
        print("⚠️ The specified path is not a file (it might be a directory).")
    else:
        if os.access(file_path, os.W_OK):
            try:
                os.remove(file_path)
                print(f"✅ File '{file_path}' has been deleted successfully.")
            except Exception as e:
                print("⚠️ Error occurred while deleting:", e)
        else:
            print("❌ You do not have permission to delete this file.")
