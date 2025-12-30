import csv

results = [('data', 3), ('pipelines', 2), ('engineers', 1)]

with open('word_count.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['word', 'count'])
    writer.writerows(results)


# Specify the filename
FILENAME = 'word_count.csv'

print(f"--- Reading data from {FILENAME} ---")

# Open the file for reading ('r')
try:
    with open(FILENAME, 'r', newline='') as f:
        # 1. Create a reader object
        reader = csv.reader(f)

        # 2. Iterate through each row and print it
        for row in reader:
            print(row)

except FileNotFoundError:
    print(f"Error: The file {FILENAME} was not found.")