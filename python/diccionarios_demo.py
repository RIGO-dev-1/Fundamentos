# 1. Lo básico
print("--- 1. Lo basico ---")
edades = {"Ana": 20, "Luis": 31}      # clave: valor
print(edades)
print("Leer Ana:", edades["Ana"])

edades["Marta"] = 25                  # clave nueva: se agrega
print("Agregar Marta:", edades)

edades["Ana"] = 21                    # clave que ya existe: se reemplaza
print("Cambiar Ana:", edades)

print("get de Pedro:", edades.get("Pedro", 0))   # no existe: devuelve 0
print("get no agrega nada:", edades)


# 2. Recorrer un diccionario
print("\n--- 2. Recorrer ---")
for nombre, edad in edades.items():   # nombre = clave, edad = valor
    print(nombre, "tiene", edad)


# 3. Acumular, paso a paso
print("\n--- 3. Acumular ---")
partidos = [
    {"equipo": "Rojos", "puntos": "3"},
    {"equipo": "Azules", "puntos": "1"},
    {"equipo": "Rojos", "puntos": "1"},
]

tabla = {}
for partido in partidos:
    equipo = partido["equipo"]
    puntos = int(partido["puntos"])
    antes = tabla.get(equipo, 0)
    tabla[equipo] = antes + puntos
    print(f"{equipo}: tenia {antes}, suma {puntos} -> {tabla}")
