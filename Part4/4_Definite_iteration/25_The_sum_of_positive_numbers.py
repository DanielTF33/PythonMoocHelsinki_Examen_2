# Write your solution here

def sum_of_positives(lista:list):

    total = 0

    for valor in lista:
        if valor < 0:
            valor = 0

        total = total + valor

    return total
