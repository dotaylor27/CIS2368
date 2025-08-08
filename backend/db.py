import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="cis2368su25.c1gqondmvfrv.us-east-1.rds.amazonaws.com",
        user="admin",
        password="tayloraws2368",
        database="cis2368su25"
    )