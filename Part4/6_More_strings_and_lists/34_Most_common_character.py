# Write your solution here

def most_common_character(string:str):

    maximo = 0
    caracter_mas = ""

    for caracter in string:

        aparece = string.count(caracter)

        if aparece > maximo:
            maximo = aparece
            caracter_mas = caracter

    return caracter_mas


first_string = "abcdbde"
print(most_common_character(first_string))

second_string = "exemplaryelementary"
print(most_common_character(second_string))


#def most_common_character(string:string):

#    maximo = 0
#    mas_comun = ""

#    for caracter in string:

#        apariciones = string.count(caracter)

#        if apariciones > maximo:
#            maximo = apariciones
#            mas_comun = caracter

#    return mas_comun

