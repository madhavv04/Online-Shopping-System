import pymysql

con = pymysql.connect(
    host = "localhost",
    user = "root",
    password = "root",
    database = "shopping_db" 
)

cur = con.cursor()