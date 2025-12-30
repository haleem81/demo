source_data = [
    {"customer_id": "C101", "amount": 500},
    {"customer_id": "C102", "amount": 300},
    {"customer_id": "C103", "amount": 700}
]

target_data = [
    {"customer_id": "C101", "amount": 500},
    {"customer_id": "C102", "amount": 350},
    {"customer_id": "C104", "amount": 200}
]

mismatched = []
missing_tgt = []

target_dict ={rec["customer_id"]:rec["amount"]for rec in target_data}

for src in source_data:
    cust_id = src["customer_id"]
    src_amnt = src["amount"]
    if cust_id not in target_dict:
        missing_tgt.append(src)
    elif src_amnt != target_dict[cust_id]:
        mismatched.append({
            "customer_id" : cust_id,
            "source_amount":src_amnt,
            "target_amount":target_dict[cust_id]

        })

print("Missing in Target:", missing_tgt)
print("Mismatched Amounts:", mismatched)