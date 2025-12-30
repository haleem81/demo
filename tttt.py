file_path = "C:\\Users\\ACER\\OneDrive\\Pictures\\wlppr.jpeg"


with open ('wlppr.jpeg', 'wb') as f1:
    with open(file_path, 'rb') as f:
        for i in f:
            f1.write(i)




