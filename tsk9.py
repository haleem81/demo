employees = [
    {"name": "Alice", "department": "IT", "salary": 60000},
    {"name": "Bob", "department": "HR", "salary": 45000},
    {"name": "Charlie", "department": "Finance", "salary": 70000},
    {"name": "David", "department": "IT", "salary": 50000}
]

result ={}

for emp in employees:
    if emp["salary"]> 50000:
        result[emp["name"]] = emp["department"]

print(result)

result ={emp["name"]:emp["department"] for emp in employees if emp["salary"]> 50000 }
print(result)