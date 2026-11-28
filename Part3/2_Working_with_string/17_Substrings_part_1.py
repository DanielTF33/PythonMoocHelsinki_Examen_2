string = input("Please type in a string:")

palabra = ""
contador_me_encanta = 0

while contador_me_encanta < len(string):

    palabra = palabra + string[contador_me_encanta]
    print(palabra)

    contador_me_encanta += 1