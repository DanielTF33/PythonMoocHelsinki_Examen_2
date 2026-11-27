number = int(input("Please type in a number: "))

i = 1
total = number

while i < total:

    print(i)
    print(total)
    i+=1
    total-=1

if i == total:
    print(i)