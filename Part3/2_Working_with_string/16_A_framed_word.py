word = input("Word: ")

espacio = (28 - len(word))//2

if len(word) % 2 == 0:
    print("*"*30)
    print('*'+" "*espacio+word+" "*espacio+'*')
    print("*"*30)

else:

    print("*"*30)
    print('*'+" "*espacio+word+" "*(espacio+1)+'*')
    print("*"*30)
