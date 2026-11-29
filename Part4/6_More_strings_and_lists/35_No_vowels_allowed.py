# Write your solution here

def no_vowels(string):

    nuevo_string = ""

    for caracter in string:

        if caracter != "a" and caracter != "e" and caracter != "i" and caracter != "o" and caracter != "u":
            nuevo_string = nuevo_string + caracter

    return nuevo_string
