# Write your solution here

number = int(input("Please type in a positive integer: "))

total = number

while total > 0:
    print(-total)
    total-=1

for i in range(1, number+1):
    print(i)