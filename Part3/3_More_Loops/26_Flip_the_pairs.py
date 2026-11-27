number = int(input("Please type in a number: "))

total = 1

while total <= number:

    if total + 1 <= number:
        print(total+1)
        print(total)
    else:
        print(number) # o total vale, esto solo lo hará con los impares en la ultima vuelta del bucle

    total += 2