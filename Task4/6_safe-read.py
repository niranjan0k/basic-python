# Read File Safely (Error Handling Inside File Handling Only)
import os

filename = input("Enter your file name: ")
if os.path.exists(filename):
    with open(filename, "r") as f:
        content = f.read()
        print("=======File content=======")
        print(content)
else:
    print("File not found, please check filename")