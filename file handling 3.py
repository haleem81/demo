import csv

file_path = "C:\\Users\\ACER\\OneDrive\\Desktop\\new job\\emme_copy1.csv"

with open(file_path, "r") as file:
    content = csv.reader(file)
    all_row = list(content)
    print(all_row)






