def line(num, string):

    if string == "":
        print("*"*num)
    else:
        print(string[0]*num)

if __name__ == '__main__':
    line(7, "%")
    line(10, "LOL")
    line(3, "")