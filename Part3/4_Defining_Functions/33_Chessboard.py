def chessboard(number):

    last_number = 1

    for i in range(number):
        for j in range(number):

            if last_number == 1:
                print("1",end="")
                last_number = 0
            elif last_number ==0:
                print("0",end="")
                last_number = 1
        print()

        if number % 2 == 0:
            if last_number == 0:
                last_number = 1
            elif last_number == 1:
                last_number = 0


if __name__ == "__main__":
    chessboard(3)