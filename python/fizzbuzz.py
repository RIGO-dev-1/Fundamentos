def multiplo_3(num: int) -> bool:
    return num % 3 == 0

def multiplo_5(num: int) -> bool:
    return num % 5 == 0

def fizz_buzz(n: int) -> list: 
    if isinstance(n, bool):
        raise TypeError("n solo acepta valores int")
    if not isinstance(n,int):
        raise TypeError("n debe de ser un numero entero")
    if n < 1:
        raise ValueError("n debe de ser un numero entero mayor o igual a 1")

    lista_FizzBuzz = []
    
    for numero in range(1, n+1):
        if multiplo_3(numero) and multiplo_5(numero):
            lista_FizzBuzz.append("FizzBuzz")
        elif multiplo_3(numero):
            lista_FizzBuzz.append("Fizz")
        elif multiplo_5(numero):
            lista_FizzBuzz.append("Buzz")
        else:
            lista_FizzBuzz.append(numero)
    return lista_FizzBuzz
        
if __name__ == "__main__":
    print(fizz_buzz(30))