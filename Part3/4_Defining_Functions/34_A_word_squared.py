def squared(string, num):

    contador = 0

    for i in range(num):
        for j in range(num):

            print(f"{string[contador]}", end="")

            contador += 1

            if contador > len(string)-1:
                contador = 0
        print("")



if __name__ == '__main__':
    squared("aybabtu", 5)