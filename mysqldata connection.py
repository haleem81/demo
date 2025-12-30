import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="root",
    database ="companydb"
)


mycursor = mydb.cursor()

mycursor.execute("select * from employees")

for i in mycursor:
    print(i)