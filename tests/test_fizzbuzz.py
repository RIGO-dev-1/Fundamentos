import pytest
from fizzbuzz import multiplo_3, multiplo_5, fizz_buzz

def test_numero_multiplo_3():
    numero = 9
    resultado = multiplo_3(numero)
    assert resultado is True

def test_numero_no_es_multiplo_3():
    numero = 2
    resultado = multiplo_3(numero)
    assert resultado is False

def test_numero_es_multiplo_5():
    numero = 10
    resultado = multiplo_5(numero)
    assert resultado is True

def test_numero_no_es_multiplo_5():
    numero = 9
    resultado = multiplo_5(numero)
    assert resultado is False

def test_numero_es_multiplo_3_y_5():
    numero = 15
    assert multiplo_3(numero) is True and multiplo_5(numero) is True

def test_fizz_buzz():
    lista_normal = []

    for numero in range(15):
        numero += 1
        lista_normal.append(numero)

    lista_normal[-1] = "FizzBuzz"
    lista_normal[2] = "Fizz"
    lista_normal[4] = "Buzz"
    lista_normal[5] = "Fizz"
    lista_normal[8] = "Fizz"
    lista_normal[9] = "Buzz"
    lista_normal[11] = "Fizz"

    numero = 15
    lista_fizz_buzz = fizz_buzz(numero)

    assert lista_normal == lista_fizz_buzz

def test_valor_bool_fizz_buzz_lanza_type_error():
    numero = True
    with pytest.raises(TypeError):
        fizz_buzz(numero)

def test_valor_diferente_a_tipo_int_lanza_type_error():
    numero = 0.32
    with pytest.raises(TypeError):
        fizz_buzz(numero)

def test_valor_menor_que_1_lanza_Value_error():
    numero = 0
    with pytest.raises(ValueError):
        fizz_buzz(numero)