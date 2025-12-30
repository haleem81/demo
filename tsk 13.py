customers = [
    {"id": 1, "name": "  john doe  ", "email": "john.doe@gmail.com"},
    {"id": 2, "name": "  alice SMITH", "email": ""},
    {"id": 3, "name": "BOB  ", "email": "  bob@yahoo.com  "}
]

cleaned_cust =[]

for cust in customers:
    name = cust['name'].strip().title()
    email = cust['email'].strip() if cust['email'].strip() != "" else "NA"

    cleaned_custm ={
        "id" :cust['id'],
        "name": name,
        "email": email
    }

    cleaned_cust.append(cleaned_custm)

print(cleaned_cust)