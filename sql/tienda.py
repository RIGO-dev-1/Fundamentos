import sqlite3
import os

carpeta = os.path.dirname(os.path.abspath(__file__))     # ...\Fundamentos\sql
ruta_sql = os.path.join(carpeta, "tienda.sql")           # ...\Fundamentos\sql\tienda.sql
ruta_db = os.path.join(carpeta, "tienda.db")             # ...\Fundamentos\sql\tienda.db

with open(ruta_sql, "r", encoding="utf-8") as archivo:
    contenido_sql = archivo.read()

conexion = sqlite3.connect(ruta_db)
cursor = conexion.cursor()

cursor.executescript(contenido_sql)
conexion.commit()
conexion.close()