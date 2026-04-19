import pymysql

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="username",
        password="password",
        database="dbname"
        
    )