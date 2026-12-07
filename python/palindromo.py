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

def es_palindromo(text: str) -> bool:
    if not text:
        return False
    
    return text == text[::-1]

if __name__ == "__main__":
    texto = "Ánita lava la tina"

    print(es_palindromo(normalizar_texto("123")))