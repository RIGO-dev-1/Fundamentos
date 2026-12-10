from palindromo import es_palindromo, normalizar_texto

def test_frase_con_mayusculas_y_acentos_es_palindromo():
    texto = "Ánita lava la tina"
    limpio = normalizar_texto(texto)
    resultado = es_palindromo(limpio)
    assert resultado is True

def test_texto_vacio_no_es_palindromo():
    texto = ""
    limpio = normalizar_texto(texto)
    resultado = es_palindromo(limpio)
    assert resultado is False

def test_texto_normal_no_es_palindromo():
    texto = "Hola mundo!"
    limpio = normalizar_texto(texto)
    resultado = es_palindromo(limpio)
    assert resultado is False