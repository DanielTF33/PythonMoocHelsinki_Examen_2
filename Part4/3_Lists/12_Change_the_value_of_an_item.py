
lista = [1, 2, 3, 4, 5]

index = 33

while index != -1:

    index = int(input("Index: "))

    if index == -1:
        break

    value = int(input("New value: "))

    lista[index] = value
    print(lista)