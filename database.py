import mysql.connector

def conectar():
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sm3134107332.",
        database="tienda_db"
    )

    return conexion