import csv

employees = [["Name", "Age", "Job"],
             ["Spongebob", 30, "Cook"],
             ["Patrick", 37, "Unemployed"],
             ["Sandy", 27, "Scientist"]]

file_path = "C:\\Users\\ACER\\OneDrive\\Desktop\\new job\\emme_copy1.csv"

try:
    with open(file_path, "w", newline="\n") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)

        print(f"csv file '{file_path}' was created")
except FileExistsError:
    print("that file already exist")


