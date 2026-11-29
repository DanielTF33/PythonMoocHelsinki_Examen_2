# Write your solution here

def all_the_longest(lista:list):

    nueva_lista = []
    larga = ""

    for palabra in lista:
        if len(larga) <= len(palabra):
            larga = palabra

    for palabra in lista:
        if len(palabra) == len(larga):
            nueva_lista.append(palabra)

    return nueva_lista
