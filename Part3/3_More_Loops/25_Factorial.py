
total = 1

while True:

    numero = int(input("Please type in a number: "))

    if numero <= 0:
        print("Thanks and bye!")
        break

    for i in range(1, numero+1):
        total = total * i

    print(f"The factorial of the number {numero} is {total}")

    total = 1