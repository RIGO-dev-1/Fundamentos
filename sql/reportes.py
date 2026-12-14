import os
import sqlite3
import sys

ruta_db = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tienda.db")
ruta_consultas = os.path.join(os.path.dirname(os.path.abspath(__file__)), "consultas.sql")


if not os.path.exists(ruta_db):
    print("No existe la base de datos. Ejecuta primero 'tienda.py'")
    sys.exit(1)

with open (ruta_consultas, "r", encoding="utf-8") as archivo:
    consultas = archivo.read().split(";")

conexion = sqlite3.connect(ruta_db)
cursor = conexion.cursor()

elegidas = [1,3,5]

for numero, sql in enumerate(consultas, start=1):
    if numero not in elegidas:
        continue
    if not sql.strip():
        continue

    cursor.execute(sql)
    filas = cursor.fetchall()

    nombres_columnas = [columna[0] for columna in cursor.description]

    print(f"\n--- Consulta {numero} ---")
    print(" | ".join(nombres_columnas))
    for fila in filas:
        print(" | ".join(str(valor) for valor in fila))

conexion.close()
