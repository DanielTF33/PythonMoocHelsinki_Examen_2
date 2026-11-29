# Write your solution here
# Note, that at this time the main program should not be written inside
# if __name__ == "__main__":
# block!

def palindromes (string:str):

    invertido = string[::-1]
    contador = len(string)-1

    if string == invertido:
        return True
    else:
        return False


bien = False

while not bien:

    string = input("Please type in a palindrome:")

    if palindromes(string):
        print(f"{string} is a palindrome!")
        bien = True
    else:
        print("that wasn't a palindrome")# Write your solution here
# Note, that at this time the main program should not be written inside
# if __name__ == "__main__":
# block!

def palindromes (string:str):

    invertido = string[::-1]
    contador = len(string)-1

    if string == invertido:
        return True
    else:
        return False


bien = False

while not bien:

    string = input("Please type in a palindrome:")

    if palindromes(string):
        print(f"{string} is a palindrome!")
        bien = True
    else:
        print("that wasn't a palindrome")