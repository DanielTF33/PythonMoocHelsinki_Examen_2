# Write your solution here
# You can test your function by calling it within the following block

def range_of_list(lista:list):
    minimo = min(lista)
    maximo = max(lista)

    return (maximo - minimo)


if __name__ == "__main__":
    my_list = [3, 6, -4]
    result = range_of_list(my_list)
    print(result)