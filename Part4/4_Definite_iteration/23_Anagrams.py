# Write your solution here

def anagrams(string:str, string2:str):

    for i in range(len(string)-1):
        if string[i] in string2:
            esta = True
        else:
            esta = False

        if not esta:
            return False

    return True