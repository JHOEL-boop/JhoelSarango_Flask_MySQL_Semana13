import mysql.connector

def obtener_conexion():
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="jhseb0305",  # tu contraseña
        database="tienda_flask"
    )
    return conexion