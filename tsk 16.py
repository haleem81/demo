import csv
from datetime import datetime, timedelta

source_File = "C:\\Users\\ACER\\OneDrive\\Desktop\\source_data.txt"
targt_file = "C:\\Users\\ACER\\OneDrive\\Desktop\\target_data.txt"
def count_rows(filepath):
    with open(filepath, 'r') as f:
        reader = csv.reader(f)
        next(reader)
        return sum(1 for _ in reader)


def validator(source_File,targt_file):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    src_cnt = count_rows(source_File)
    tgt_cnt = count_rows(targt_file)


    if src_cnt == tgt_cnt:
        message = f"{timestamp} - ✅ Validation passed: {src_cnt} rows in both systems."
    else:
        message = f"{timestamp} - ❌ Validation failed: Source={src_cnt}, Target={tgt_cnt}"

    print(message)

    with open('validation_log' , 'a', encoding='utf-8') as log:
        log.write(message + '\n')

validator(source_File,targt_file)