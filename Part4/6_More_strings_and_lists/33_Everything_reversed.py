# Write your solution here

def everything_reversed(lista:list):

    nueva_lista = []

    for palabra in lista[::-1]:

        nueva_lista.append(palabra[::-1])

    return nueva_lista