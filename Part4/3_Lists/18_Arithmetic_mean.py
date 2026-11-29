# Write your solution here
# You can test your function by calling it within the following block

def mean (lista:list):

    total = 0

    for valor in lista:
        total = total + valor

    return total / len(lista)

if __name__ == "__main__":
    my_list = [3, 6, -4]
    result = mean(my_list)
    print(result)