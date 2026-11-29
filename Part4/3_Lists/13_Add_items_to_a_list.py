veces = int(input("How many items: "))

lista = []

for i in range(1, veces+1):

    item = int(input(f"Item {i}:"))
    lista.append(item)

print(lista)