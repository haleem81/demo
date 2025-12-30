emails = [
    "alice@gmail.com",
    "bob@yahoo.com",
    "charlie@outlook.com",
    "david@gmail.com",
    "eva@icloud.com"
]


domain = [email.split('@')[1] for email in emails ]

print(domain)

domain_set = set(domain)

print(sorted(domain_set)) 
