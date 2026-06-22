import mysql.connector


def obter_conexao():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="SUA_SENHA",
        database="lanchonete_db"
    )
