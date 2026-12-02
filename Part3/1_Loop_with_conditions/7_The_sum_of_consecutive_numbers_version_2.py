limit = int(input("Limit: "))

total = 0
contador = 1
linea = ""

while limit > total:

    total = total + contador

    if total >= limit:
        linea = linea + f"{contador} = "
    else:
        linea = linea + f"{contador} + "

    contador += 1

print(f"The consecutive sum: {linea}{total}")
