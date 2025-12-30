import json

employees_data = [
  {"id": 1, "name": "Alice", "department": "Data Engineering", "skills": ["Python", "SQL", "Airflow"]},
  {"id": 2, "name": "Bob", "department": "HR", "skills": ["Communication", "Recruiting"]},
  {"id": 3, "name": "Charlie", "department": "Data Engineering", "skills": ["PySpark", "AWS", "SQL", "ETL"]},
  {"id": 4, "name": "David", "department": "Finance", "skills": ["Excel"]}
]

output_filename = "employee_records.json"

try:
    with open(output_filename, 'w') as json_file:
        json.dump(employees_data, json_file, indent=4)
    print(f"✅ Successfully saved {len(employees_data)} employee records to {output_filename}")

except IOError as e:
    print(f"❌ An error occurred while writing the file: {e}")


with open('employee_records.json','r') as file:
    data = json.load(file)

filtered = [{"name":emp["name"],"skill_count":len(emp["skills"])}
for emp in data if emp["department"] == "Data Engineering"
]
print(filtered)

with open("filtered_employee.json",'w') as file:
    json.dump(filtered, file, indent=2)
print("Filtered data saved to filtered_employees.json")
