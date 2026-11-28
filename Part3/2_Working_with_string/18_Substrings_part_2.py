string = input("Please type in a string:")

palabra = ""
contador_me_encanta = 1

while contador_me_encanta <= len(string):

    print(string[-contador_me_encanta:])

    contador_me_encanta += 1