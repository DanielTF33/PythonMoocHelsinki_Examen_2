string = input("Please type in a string: ")

espacio = 20 - len(string)

if len(string) == 20:
    print(string)

else:
    print(f"{'*'*espacio}{string}")