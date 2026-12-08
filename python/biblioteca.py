prestamos = [
    {"alumno": "Sofia", "libro": "Dune"},
    {"alumno": "Mario", "libro": "Emma"},
    {"alumno": "Sofia", "libro": "Ulises"},
    {"alumno": "Elena", "libro": "Dune"},
    {"alumno": "Sofia", "libro": "Emma"},
]

def libros_por_alumno(prestamos: list) -> dict:
    prestamo_alumno = {}

    for fila in prestamos:
        alumno = fila["alumno"]
        libros = fila["libro"]
        antes = prestamo_alumno.get(alumno, [])
        antes.append(libros)
        prestamo_alumno[alumno] = antes
    return prestamo_alumno

if __name__ == "__main__":
    resultado = libros_por_alumno(prestamos)
    for alumno, libros in resultado.items():
        print(alumno, libros)