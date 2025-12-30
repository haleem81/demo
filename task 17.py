import csv

def avg_salary_by_department(file_path):
    dept_data ={}

    with open(file_path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            dept = row['department']
            salary = float(row['salary'])

            if dept not in dept_data:
                dept_data[dept] = [salary , 1]
            else:
                dept_data[dept][0] += salary
                dept_data[dept][1] += 1

    for dept in sorted(dept_data.keys()):
        total, count = dept_data[dept]
        avg_salary = total / count
        print(f"{dept}: {avg_salary:.2f}")


avg_salary_by_department("C:\\Users\\ACER\\OneDrive\\Desktop\\tst18.txt")

