def promedio(numeros: list) -> float:
    if not numeros:
        raise ValueError("Lista vacia")

    cantidad_numeros = len(numeros)
    suma = 0

    for numero in numeros:
        if isinstance(numero, bool):
            raise TypeError("La lista solo acepta valores int y float")
        if not isinstance(numero, (int, float)):
            raise TypeError("Elemento diferente a un numero")
        suma += numero

    resultado = suma / cantidad_numeros
    return resultado

if __name__ == "__main__":
    lista_numeros = [2, 2]
    print(promedio(lista_numeros))
