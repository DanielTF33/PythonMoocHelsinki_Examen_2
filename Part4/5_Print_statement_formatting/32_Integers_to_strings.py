# Write your solution here

def formatted(lista:list):

    lista_formateada = []

    for numero in lista:
        valor = f"{numero:.2f}"
        lista_formateada.append(valor)

    return lista_formateada
