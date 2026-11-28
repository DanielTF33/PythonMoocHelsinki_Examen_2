## Repaso Examen Python Mooc Helsinki

`Calificación 12,22 de 100,00`

### 5_Power of base n

Para calcular la potencia solo hay que hacer `resultado = resultado * base` asi vas guardando el resultado de la multiplicacion en `resultado` y lo hara las veces que pueda antes de que acabe el bucle.




### 18_Substring_part_2

### Índices Negativos en Cadenas de Texto

Los índices negativos permiten acceder a los caracteres empezando desde el final de la cadena. Tomando como ejemplo la variable `string = "HOLA"`:

| Letra | Índice positivo | Índice negativo |
| :---: | :---: | :---: |
| H | 0 | -4 |
| O | 1 | -3 |
| L | 2 | -2 |
| A | 3 | -1 |

Por tanto:
* `string[-1:]` devuelve `"A"`.
* `string[-2:]` devuelve `"LA"`.
* `string[-3:]` devuelve `"OLA"`.
* `string[-4:]` devuelve `"HOLA"`.

---

### ¿Cómo funciona `string[-contador:]`?

Al utilizar una variable como índice, podemos modificar dinámicamente la parte de la cadena que queremos extraer.

Si `contador` empieza en 1 y aumenta en cada iteración, ocurre lo siguiente:

| Contador | Expresión | Resultado |
| :---: | :--- | :--- |
| 1 | `string[-1:]` | `"A"` |
| 2 | `string[-2:]` | `"LA"` |
| 3 | `string[-3:]` | `"OLA"` |
| 4 | `string[-4:]` | `"HOLA"` |

De esta manera, en cada iteración se extrae un carácter más desde el final de la cadena hacia el principio.


### 23_Multiplication

```
number = int(input("Please type in a number: "))

multiplicado = 1

for i in range (1, number+1):
    for j in range(1, number+1):
        print(f"{i} x {j} = {j*i}")
```

La regla más importante es: cada vez que el bucle exterior da una vuelta, el bucle interior se ejecuta completamente.


### 24_First_letters_of_words

```
frase = input("Please type in a sentence:")

palabras = frase.split(" ")
```

split() devuelve una lista de palabras separadas por el separador que le indiquemos en este caso es un espacio en blanco `" "`.


### 25_Factorial

Este sin mas, cosas importantes si multiplicas la variable que vas a usar para el total hay que inicializarla a 1 si lo haces a 0 el resultado siempre será 0, en cambio si sumas inicializas a 0.


### 26_Flip_the_pairs

```
number = int(input("Please type in a number: "))

total = 1

while total <= number:

    if total + 1 <= number:
        print(total+1)
        print(total)
    else:
        print(number)

    total += 2
```

`total += 2` permite recorrer números saltando de dos en dos. Hay que controlar con un if si quedan suficientes números para formar una pareja y contemplar con else el caso de que quede uno suelto.


### 27_Taking_Turns

i += 1: avanzo desde el principio.

total -= 1: retrocedo desde el final.

while i < total: seguimos mientras los dos números no se hayan cruzado.

if i == total: comprueba si ambos números coinciden.

Utilizar dos variables como contadores, una que aumenta y otra que disminuye, para recorrer una secuencia desde los dos extremos hacia el centro.


### 32_A_square_of_hashes

for repite la impresión de una fila tantas veces como indique num, y el print() fuera del bucle se ejecuta una sola vez al terminar todas las repeticiones.

### 33_Chessboard

```
def chessboard(number):

    last_number = 1

    for i in range(number):
        for j in range(number):

            if last_number == 1:
                print("1",end="")
                last_number = 0
            elif last_number ==0:
                print("0",end="")
                last_number = 1
        print()

        if number % 2 == 0:
            if last_number == 0:
                last_number = 1
            elif last_number == 1:
                last_number = 0


if __name__ == "__main__":
    chessboard(3)
```

`last_number`: variable que recuerda el estado (si toca imprimir un 0 o un 1) y cambia después de cada impresión.

`% 2`: permite comprobar si el número de columnas es par o impar.

Si el número de columnas es par, invertimos también el valor al terminar cada fila para que la siguiente empiece con el número contrario.

Una variable puede utilizarse para recordar un estado y modificar el comportamiento del programa según su valor, en este caso para darle la vuelta y hacer el patron 101 010.