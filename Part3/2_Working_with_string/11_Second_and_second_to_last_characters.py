string = input("Please type in a string:")

primer = string[1]
ultimo = string[len(string)-2]

if primer == ultimo:
    print(f"The second and the second to last characters are {primer}")
else:
    print("The second and the second to last characters are different")