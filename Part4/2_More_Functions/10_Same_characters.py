def same_chars(string, num1, num2):

    if num1 < 0 or num2 < 0:
        return False

    if num1 >= len(string) or num2 >= len(string):
        return False

    if string[num1] == string[num2]:
        return True

    elif string[num1] != string[num2]:
        return False