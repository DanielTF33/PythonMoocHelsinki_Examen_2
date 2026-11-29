# Write your solution here

def distinct_numbers(lista:list):

    lista_nueva = []

    for numero in lista:

        if numero not in lista_nueva:
            lista_nueva.append(numero)

    lista_nueva.sort()

    return lista_nueva

