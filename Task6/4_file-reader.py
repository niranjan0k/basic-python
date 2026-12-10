# File Reader with Exception handling

filename = input("Please enter your filename: ")
try:
    with open(filename, "r") as f:
        for i in range(3): # printing only three line
            print(f.readline().strip())
        # print("File content: ", f.read())
except FileNotFoundError as ex:
    print("File not found exception: ", ex)
except PermissionError as ex:
    print("Permission Error: ", ex)
finally:
    print("File operation attempted.")
