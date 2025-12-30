from datetime import datetime

# Input date in yyyy-mm-dd format
date_str = "2025-10-10"

# Convert to datetime object
dat_obj = datetime.strptime(date_str , "%Y-%m-%d")

# Convert back to desired format (dd-mm-yyyy)

formatted_date = dat_obj.strftime("%d-%m-%Y")


print("Converted date:", formatted_date)

date_str = "2025-10-10"t
converted_date = "-".join(date_str.split("-")[::-1])
print("Converted date:", converted_date)