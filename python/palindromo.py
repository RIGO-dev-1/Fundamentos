def es_palindromo(text: str) -> bool:
    letras = []    
    for letra in text:
        if letra.isalpha():
            letras.append(letra)

    text_junto = "".join(letras)
    txt_normalizado = text_junto.lower()
    if txt_normalizado == txt_normalizado[::-1]:
        return True
    else:
        return False

texto1 = "hola"
texto2 = "anita lava la tina"

resultado1 = es_palindromo(texto1)
resultado2 = es_palindromo(texto2)

print(f'resultado texto 1: {resultado1}')
print(f'resultado texto 2: {resultado2}')