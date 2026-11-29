# Write your solution here
lista = []
lista_ordenada = []
numero = ""

while numero != 0:

    numero = int(input("New item: "))

    if numero == 0:
        break

    lista.append(numero)
    lista_ordenada.append(numero)
    print(f"The list now: {lista}")

    lista_ordenada.sort()
    print(f"The list in order: {lista_ordenada}")


print("Bye!")

