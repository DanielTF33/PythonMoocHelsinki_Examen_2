# Write your solution here

def shortest(lista:list):

    corta = "asdhjgasdhagsdhjasgdhjsdgasjhdgasjhdgajshdgasjhdgashjdgashjd"

    for palabra in lista:

        if len(corta) > len(palabra):
            corta = palabra

    return corta