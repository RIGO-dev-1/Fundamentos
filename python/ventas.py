import csv
import os

def crear_ventas(ruta: str, filas: list) -> None:
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerows(filas)

def ingreso_total(ruta: str) -> dict:
    with open(ruta, "r",newline="", encoding="utf-8") as archivo:
        lector_ventas = csv.DictReader(archivo)
        ventas = {}
        for fila in lector_ventas:
            nombre = fila["producto"]
            cantidad = int(fila["cantidad"])
            precio = int(fila["precio"])
            ingreso = cantidad * precio
            ventas[nombre] = ventas.get(nombre, 0) + ingreso
    return ventas

if __name__ == "__main__":
    carpeta = os.path.dirname(os.path.abspath(__file__))     # ...\Fundamentos\python
    carpeta_datos = os.path.join(carpeta, "datos")           # ...\Fundamentos\python\datos
    os.makedirs(carpeta_datos, exist_ok=True)
    ruta = os.path.join(carpeta_datos, "ventas.csv")
    filas = [
        ["producto", "cantidad", "precio"],
        ["laptop", "3", "18000"],
        ["celular", "10", "4000"],
        ["mouse", "30", "1000"],
        ["mousepad", "20", "500"],
        ["teclado mecanico", "25", "3000"],
        ["audifonos", "4", "900"],
        ["monitor", "15", "2500"],
        ["cargador tipo C", "9", "400"]
    ] 
    crear_ventas(ruta, filas)
    resultado = ingreso_total(ruta)

    for producto, total in resultado.items():   # recorre clave y valor
        print(producto, total)