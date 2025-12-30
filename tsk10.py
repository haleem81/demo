import csv

transaction = r"C:\Users\ACER\OneDrive\Desktop\customer_id,amount,status.txt"

result ={}

with open(transaction, mode='r') as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row['status'] == 'Success':
            cust_id = row['customer_id']
            amnt =int(row['amount'])
            result[cust_id] = result.get(cust_id,0) +amnt

print(result)