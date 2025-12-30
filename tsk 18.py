def find_high_error_date(file_path,threshold = 10):
    log_date = {}

    with open(file_path , 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) < 2:
                continue

            date = parts[0].split()[0]
            status = parts[1]

            if date not in log_date:
                log_date[date] = {'total':0, 'error':0}

            log_date[date]['total'] +=1
            if status == 'ERROR':
                log_date[date]['error'] +=1

    for date, stats in log_date.items():
        error_rate = (stats['error']/stats['total'])* 100
        if error_rate > threshold:
            print(f"Date:{date} - ERROR RATE: {error_rate:.2f}%")


find_high_error_date("C:\\Users\\ACER\\OneDrive\\Desktop\\log.txt", threshold = 10)