number = int(input("Please type in a number: "))

multiplicado = 1

for i in range (1, number+1):
    for j in range(1, number+1):
        print(f"{i} x {j} = {j*i}")
