respuesta = ""

while respuesta.lower() != "visual studio code":

    respuesta = input("Editor:")

    if respuesta.lower() == "word" or respuesta.lower() == "notepad":
        print("awful")

    elif respuesta.lower() != "visual studio code":
        print("not good")

print("an excellent choice!")