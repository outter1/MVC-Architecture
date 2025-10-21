import mysql.connector
from mysql.connector import Error

def create_db_connection(host_name, user_name, user_password, db_name):
    connection= None

    try:
        connection = mysql.connector.connect(
            host=host_name,
            user = user_name,
            password = user_password,
            database = db_name
        )
        print("Conexão ao banco de dados MySQL foi um sucesso")
    except Error as err:
        print(f"Erro: {err}")
    return connection

def execute_query(connection, query):
    cursor = connection.cursor()