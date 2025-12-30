import os

file_path = "C:\\Users\\ACER\\OneDrive\\Desktop\\new job"

if os.path.exists(file_path):
    print(f"the location of '{file_path}' exist")
    if os.path.isfile(file_path):
        print("it's a file")
    elif os.path.isdir(file_path):
        print("it's a directory ")
else:
    print("the location doesn't exist")