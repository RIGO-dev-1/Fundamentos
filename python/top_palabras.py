import unicodedata

def normalizar_palabras(texto: str) -> list:
    text_dividido = texto.split()
    palabras_limpias = []

    for palabra in text_dividido:
        letras_sin_simbolos = []

        for letra in palabra:
            if letra.isalpha():
                letras_sin_simbolos.append(letra)

        texto_sin_simbolos = "".join(letras_sin_simbolos)

        texto_minusculas = texto_sin_simbolos.lower()
        descompuesto = unicodedata.normalize("NFD", texto_minusculas)

        letras = []
        for letra in descompuesto:
                if unicodedata.category(letra) == "Ll":
                    letras.append(letra)

        text_sin_acentos = "".join(letras)

        if not text_sin_acentos:
            continue

        palabras_limpias.append(text_sin_acentos)

    return palabras_limpias


def top_palabras(palabras_limpias: list, n: int) -> list[tuple[str, int]]:
    dict_palabras = {}

    for palabra in palabras_limpias:
        if palabra in dict_palabras:
            dict_palabras[palabra] += 1
        else:
            dict_palabras[palabra] = 1

    tupla_diccionario = dict_palabras.items()
    tupla_ordenado = sorted(tupla_diccionario, key=lambda x: x[1] , reverse=True)
    return tupla_ordenado[:n]

if __name__ == "__main__":
    palabras = normalizar_palabras("Gato, perro. ¡gato!")
    print(palabras)                 # ['gato', 'perro', 'gato']
    print(top_palabras(palabras, 2))  # [('gato', 2), ('perro', 1)]
