# Write your solution here

def most_common_character(string:string):

    maximo = 0
    mas_comun = ""

    for caracter in string:

        apariciones = string.count(caracter)

        if apariciones > maximo:
            maximo = apariciones
            mas_comun = caracter

    return mas_comun

