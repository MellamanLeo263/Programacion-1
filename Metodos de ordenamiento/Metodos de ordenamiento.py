import random
import time
import os

#Funcion que sirve para despejar la pantalla entre graficas, para que no se interponga en forma bug
def limpiar():
    os.system("cls")
    

#Esta funcion sirve para agarrar un valor valido entre 10 y 30, de lo contrario valueError marcara el error añadiendo un
#print que diga Ingrese un numero valido
def solicitar_n():
    while True:
        try:
            n = int(input("Cantidad de elementos (10 a 30): "))
            if 10 <= n <= 30:
                return n
            print("Debe ingresar un numero entre 10 y 30.")
        except ValueError:
            print("Ingrese un numero valido.")


#Lo que hace esta funcion es usar random.randint para aleatorizar numeros, los valores no pasan del 15 y no son menores
#a 1, la cantidad de numeros generados es con respecto a n
def generar_arreglo(n):
    return [random.randint(1, 15) for i in range(n)]


#Funcion que nos sirve para poder graficar visualmente los datos en la terminal
#junto a sus parametros, que serian datos, activos=None, y el mensaje con respecto a la opcion que se esta calculando
#Añadimos una opcion de limpiar() con la funcion que habiamos creado antes, para basicamente agachar la terminal y que de
#esa impresion de que estamos como limpiando, ademas posiguiente agregamos un mini visual que nos da la bienvenida hacia la
#opcion que nosotros configuramos, mas adelante declaramos altura_maxima con respecto a 15 por que es el valor mas alto que
#asignamos anteriormente, y lo demas es la forma posicion de la grafica y para separar entre datos

def graficar(datos, activos=None, mensaje=""):
    if activos is None:
        activos = []

    limpiar()

    print("====================================")
    print("       ORDENAMIENTO DE ARREGLOS")
    print("====================================")
    print(mensaje)
    print("------------------------------------")

    altura_maxima = 15

    for nivel in range(altura_maxima, 0, -1):

        for valor in datos:
            if valor >= nivel:
                print("  █  ", end="")
            else:
                print("     ", end="")

        print()

    #Imprimimos los numeros que van debajo de las barras
    print("------------------------------------")

    for valor in datos:
        print(f"{valor:^5}", end="")

    print("\n------------------------------------")
    print("Elementos:", len(datos))



#Metodo burbuja
def burbuja(datos):
    n = len(datos)

    for i in range(n - 1):
        for j in range(n - 1 - i):

            yield datos.copy(), [j, j + 1], "Comparando elementos..."

            if datos[j] > datos[j + 1]:
                datos[j], datos[j + 1] = datos[j + 1], datos[j]

                yield datos.copy(), [j, j + 1], "Intercambiando elementos..."


#Metodo de insercion
def insercion(datos):
    n = len(datos)

    for i in range(1, n):
        actual = datos[i]
        j = i - 1

        while j >= 0:
            yield datos.copy(), [j, j + 1], "Comparando elementos..."

            if datos[j] > actual:
                datos[j + 1] = datos[j]

                yield datos.copy(), [j, j + 1], "Moviendo elemento..."

                j -= 1
            else:
                break

        datos[j + 1] = actual

        yield datos.copy(), [j + 1], "Insertando elemento..."


#Metodo de seleccion
def seleccion(datos):
    n = len(datos)

    for i in range(n - 1):
        minimo = i

        for j in range(i + 1, n):
            yield datos.copy(), [minimo, j], "Buscando el menor elemento..."

            if datos[j] < datos[minimo]:
                minimo = j

        if minimo != i:
            datos[i], datos[minimo] = datos[minimo], datos[i]

            yield datos.copy(), [i, minimo], "Intercambiando minimo..."


#Metodo quicksort
def quicksort(datos, inicio, fin):

    if inicio >= fin:
        return

    pivote = datos[fin]
    i = inicio - 1

    for j in range(inicio, fin):

        yield datos.copy(), [j, fin], "Comparando con el pivote..."

        if datos[j] <= pivote:
            i += 1

            if i != j:
                datos[i], datos[j] = datos[j], datos[i]

                yield datos.copy(), [i, j], "Moviendo elemento..."

    if i + 1 != fin:
        datos[i + 1], datos[fin] = datos[fin], datos[i + 1]

        yield datos.copy(), [i + 1, fin], "Colocando pivote..."

    posicion = i + 1

    yield from quicksort(datos, inicio, posicion - 1)
    yield from quicksort(datos, posicion + 1, fin)


#forma de transicion entre graficas, para mostrar el procedimiento que hace entre tiempos
def ejecutar_animacion(datos, algoritmo):

    original = datos.copy()

    if algoritmo == 1:
        proceso = burbuja(datos)
        nombre = "METODO BURBUJA"

    elif algoritmo == 2:
        proceso = insercion(datos)
        nombre = "METODO INSERCION"

    elif algoritmo == 3:
        proceso = seleccion(datos)
        nombre = "METODO SELECCION"

    elif algoritmo == 4:
        proceso = quicksort(datos, 0, len(datos) - 1)
        nombre = "METODO QUICKSORT"

    graficar(original, mensaje="ARREGLO ORIGINAL")
    input("\nPresione ENTER para comenzar...")

    for estado, activos, mensaje in proceso:
        graficar(
            estado,
            activos,
            nombre + "\n" + mensaje
        )

        time.sleep(0.25)

    graficar(datos, mensaje=nombre + "\nORDENAMIENTO FINALIZADO")

    print("\nArreglo original:", original)
    print("Arreglo ordenado:", datos)

    input("\nPresione ENTER para regresar al menu...")


#Lo primero que se muestra en el programa, asi como el panel de seleccion y poder obtener el arreglo aleatorizado
def main():

    print("====================================")
    print("       ORDENAMIENTO DE ARREGLOS")
    print("====================================")

    n = solicitar_n()
    arreglo = generar_arreglo(n)

    while True:

        limpiar()

        print("====================================")
        print("       MENU DE ORDENAMIENTO")
        print("====================================")
        print("1. Metodo Burbuja")
        print("2. Metodo Insercion")
        print("3. Metodo Seleccion")
        print("4. Metodo Quicksort")
        print("5. Generar nuevo arreglo")
        print("0. Salir")
        print("====================================")

        print("\nArreglo actual:")
        print(arreglo)

        opcion = input("\nSeleccione una opcion: ")

        if opcion == "1":
            ejecutar_animacion(arreglo.copy(), 1)

        elif opcion == "2":
            ejecutar_animacion(arreglo.copy(), 2)

        elif opcion == "3":
            ejecutar_animacion(arreglo.copy(), 3)

        elif opcion == "4":
            ejecutar_animacion(arreglo.copy(), 4)

        elif opcion == "5":
            n = solicitar_n()
            arreglo = generar_arreglo(n)

        elif opcion == "0":
            print("\nPrograma finalizado.")
            break

        else:
            print("\nOpcion no valida.")
            time.sleep(1)


main()
