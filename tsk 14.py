import csv
transaction = r"C:\Users\ACER\OneDrive\Desktop\customer_id,customer_name,amount,st.txt"

with open(transaction,'r') as infile, open('cleaned_transactions.csv','w') as outfile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames
    writer = csv.DictWriter(outfile,fieldnames =fieldnames)
    writer.writeheader()

    for row in reader:
        row['customer_name'] = row['customer_name'].strip().title() if row['customer_name'].strip else ''
        row['status'] = row['status'].strip()
        row['customer_id'] = row['customer_id'].strip()
        row['amount'] = row['amount'].strip()

        if row['amount'] == '' or float(row['amount']) == 0 or row['customer_name'] == '':
            continue
        print(row)
        writer.writerow(row)

with open('cleaned_transactions.csv','r') as f:
    csv_r =csv.reader(f)
    for line in csv_r:
        print(line)

