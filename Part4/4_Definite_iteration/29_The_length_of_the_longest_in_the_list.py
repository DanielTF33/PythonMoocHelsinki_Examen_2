# Write your solution here

def length_of_longest(lista:list):

    larga = ""

    for palabra in lista:

        if len(larga) < len(palabra):
            larga = palabra

    return len(larga)