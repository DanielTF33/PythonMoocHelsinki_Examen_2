# Write your solution here

def list_sum(a:list, b:list):

    nueva_lista = []
    suma = 0

    for i in range(len(a)):

        suma = a[i] + b[i]
        nueva_lista.append(suma)

        suma = 0

    return nueva_lista
