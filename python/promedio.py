def promedio(numeros: list) -> float:
    if not numeros:
        raise ValueError("Lista vacia")

    cantidad_numeros = len(numeros)
    suma = 0

    for numero in numeros:
            if numero != int or float:
                raise TypeError("Elemento diferente a un numero")
            suma += numero
            

    resultado = suma / cantidad_numeros
    return resultado

lista_numeros = [1, "a"]
print(promedio(lista_numeros))
