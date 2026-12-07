def multiplo_3(num: int) -> bool:
    return num % 3 == 0

def multiplo_5(num: int) -> bool:
    return num % 5 == 0

def Fizz_Buzz(numeros: list) -> list: 
    lista_FizzBuzz = []

    if not numeros:
        lista_FizzBuzz.append("Lista vacia")
        return lista_FizzBuzz
    
    for numero in numeros:
        if multiplo_3(numero) and multiplo_5(numero):
            lista_FizzBuzz.append("FizzBuzz")
        elif multiplo_3(numero):
            lista_FizzBuzz.append("Fizz")
        elif multiplo_5(numero):
            lista_FizzBuzz.append("Buzz")
        else:
            lista_FizzBuzz.append("N/A")
    return lista_FizzBuzz
        

numeros = []

print(Fizz_Buzz(numeros))