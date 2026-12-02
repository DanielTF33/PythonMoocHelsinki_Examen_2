# Write your solution here

def longest_series_of_neighbours(lista:list):

    racha = 1
    racha_maxima = 1

    for i in range(1, len(lista)):

        valor_anterior = lista[i - 1]
        valor_actual = lista[i]

        # abs(valor_actual - valor_anterior) == 1
        if valor_actual == valor_anterior + 1 or valor_actual == valor_anterior - 1:
            racha+=1
        else:
            racha = 1

        if racha_maxima < racha:
            racha_maxima = racha


    return racha_maxima


if __name__ == "__main__":

    my_list = [1, 2, 5, 7, 6, 5, 6, 3, 4, 1, 0]
    print(longest_series_of_neighbours(my_list))