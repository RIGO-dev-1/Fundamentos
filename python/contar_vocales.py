import unicodedata

def normalizar_texto(text: str) -> str:
    letras_sin_simbolos = []
    letras = []

    for letra in text:
        if letra.isalpha():
            letras_sin_simbolos.append(letra)

    texto_sin_simbolos = "".join(letras_sin_simbolos)
    text_minusculas = texto_sin_simbolos.lower()
    descompuesto = unicodedata.normalize("NFD",text_minusculas)

    for letra in descompuesto:
        if unicodedata.category(letra) == "Ll":
            letras.append(letra)

    text_sin_acentos = "".join(letras)
    return text_sin_acentos

def contar_vocales(text: str) -> dict:
    dict_vocales = {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}

    for vocal in text:
        if vocal in dict_vocales:
            dict_vocales[vocal] += 1
    return dict_vocales

if __name__ == "__main__":
    texto = "Ánita lavaaa"

    print(contar_vocales(normalizar_texto(texto)))