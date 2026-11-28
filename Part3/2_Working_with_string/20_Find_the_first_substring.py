string = input("Please type in a word: ")
character = input("Please type in a character: ")

indice = string.find(character)

if indice+3 > len(string):
    print()

elif indice != -1:
    print(string[indice:indice+3])