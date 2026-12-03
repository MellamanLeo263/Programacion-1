#Autores: Leonardo Mariscal Villalobos y Leonardo Zepeda Aboytes
#Fecha: 26/11/2026
#Nombre_del_archivo: Ultimate_TIC_TAC_TOE

#Librerias

import tkinter as tk


#Funcion principal para correr el juego, que tiene dentro de si misma mas funciones, pero la encargada de todo es esto, es como un mini programa dentro del programa
#la funcion es llamada en el boton de iniciar que esta al iniciar la ventana principal, puesta como en un comando

def ultimate_tic_tac_toe(ventana):

 
    tableros = [["" for _ in range(9)] for _ in range(9)]
    ganadores = ["" for _ in range(9)]

    turno = "X"
    tablero_actual = -1
    botones = []

    combinaciones = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    # funciones del juego (logica), principalmente colocamos funciones dentro de una funcion para facilitar mas las cosas

    def comprobar_victoria(tablero, jugador):

        for combinacion in combinaciones:
            if all(tablero[i] == jugador for i in combinacion):
                return True

        return False

    def tablero_disponible(numero):

        return (
            ganadores[numero] == ""
            and "" in tableros[numero]
        )

    def bloquear_juego():

        for fila in botones:
            for boton in fila:
                boton.config(state="disabled")

    def actualizar():

        for i in range(9):
            for j in range(9):

                boton = botones[i][j]

                if ganadores[i] != "":
                    boton.config(
                        text=ganadores[i] if ganadores[i] != "E" else "=",
                        state="disabled"
                    )

                else:
                    boton.config(text=tableros[i][j])

                    if tableros[i][j] != "":
                        boton.config(state="disabled")

                    elif tablero_actual != -1 and i != tablero_actual:
                        boton.config(state="disabled")

                    else:
                        boton.config(state="normal")

        informacion.config(
            text=f"Turno: {turno} | Tablero: "
            + (str(tablero_actual + 1) if tablero_actual != -1 else "Libre")
        )

    def jugar(tablero, casilla):

        nonlocal turno, tablero_actual

        if not tablero_disponible(tablero):
            return

        if tablero_actual != -1 and tablero != tablero_actual:
            return

        if tableros[tablero][casilla] != "":
            return

        tableros[tablero][casilla] = turno

        if comprobar_victoria(tableros[tablero], turno):
            ganadores[tablero] = turno

        elif "" not in tableros[tablero]:
            ganadores[tablero] = "E"

        # VICTORIA GENERAL
        tablero_general = [
            x if x in ("X", "O") else ""
            for x in ganadores
        ]

        if comprobar_victoria(tablero_general, turno):

            actualizar()
            informacion.config(text=f"¡GANA {turno}!")
            bloquear_juego()
            return

        # EMPATE GENERAL
        if all(
            ganadores[i] != "" for i in range(9)
        ):

            actualizar()
            informacion.config(text="¡EMPATE!")
            bloquear_juego()
            return

        if tablero_disponible(casilla):
            tablero_actual = casilla
        else:
            tablero_actual = -1

        # CAMBIAR TURNO
        turno = "O" if turno == "X" else "X"

        actualizar()

    #funcion para reiniciar los datos
    def reiniciar():

        nonlocal turno, tablero_actual

        for i in range(9):
            for j in range(9):
                tableros[i][j] = ""

            ganadores[i] = ""

        turno = "X"
        tablero_actual = -1

        actualizar()

    # interfaz del juego y forma visual

    informacion = tk.Label(
        ventana,
        text="Turno: X",
        font=("Arial", 18, "bold")
    )
    informacion.pack(pady=10)

    contenedor = tk.Frame(ventana)
    contenedor.pack(pady=10)

    # CREAR TABLEROS

    for i in range(9):

        fila = []

        marco = tk.Frame(
            contenedor,
            padx=3,
            pady=3,
            bg="black"
        )

        marco.grid(
            row=i // 3,
            column=i % 3,
            padx=4,
            pady=4
        )

        for j in range(9):

            boton = tk.Button(
                marco,
                text="",
                font=("Arial", 18, "bold"),
                width=3,
                height=1,
                command=lambda a=i, b=j: jugar(a, b)
            )

            boton.grid(
                row=j // 3,
                column=j % 3,
                padx=1,
                pady=1
            )

            fila.append(boton)

        botones.append(fila)

    tk.Button(
        ventana,
        text="Reiniciar",
        command=reiniciar
    ).pack(pady=10)

    actualizar()


fondo = "#bdbdbd"

ventana = tk.Tk()
ventana.resizable(False, False)
ventana.geometry("800x600")
ventana.config(bg=fondo)
ventana.title("ULTIMATE TIC TAC TOE")

titulo = tk.Label(ventana, text="ULTIMATE", fg="black", bg=fondo)
titulo.place(x=200, y=300)

TIC = tk.Label(ventana, text="TIC", fg="#ff007b", bg=fondo)
TIC.place(x=260, y=300)

TAC = tk.Label(ventana, text="TAC", fg="#ffee00", bg=fondo)
TAC.place(x=280, y=300)

TOE = tk.Label(ventana, text="TOE", fg="#0000ff", bg=fondo)
TOE.place(x=305, y=300)

boton_magico = tk.Button(ventana, text="Iniciar", command=lambda: ultimate_tic_tac_toe(ventana))
boton_magico.place(x=240, y=365)

ventana.mainloop()