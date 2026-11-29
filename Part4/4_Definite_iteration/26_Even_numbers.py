# Write your solution here

def even_numbers(lista:list):

    new_lista = []

    for valor in lista:

        if valor%2 == 0:
            new_lista.append(valor)

    return new_lista
