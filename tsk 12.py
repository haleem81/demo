
server_log = r"C:\Users\ACER\Downloads\employees.txt"

log_count ={}

with open(server_log, 'r') as file:
    for line in file:
        parts = line.strip().split(', ')
        if len(parts) >=2 :
            log_level = parts[1]
            log_count[log_level] = log_count.get(log_level, 0) +1

print(log_count)

with open('log_summary.csv', 'w') as file:
    for level,count in log_count.items():
        file.write(f"{level}:{count}\n")