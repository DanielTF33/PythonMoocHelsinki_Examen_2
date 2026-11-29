# Write your solution here

def no_shouting(lista:list):

    nueva_lista = []

    for palabra in lista:
        if not palabra.isupper():
            nueva_lista.append(palabra)

    return nueva_lista
