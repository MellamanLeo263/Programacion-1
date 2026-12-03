import numpy as np
import tkinter as tk

fondo = "#cccccc"

vida = 3

numeros = []

lista = np.random.randint(1, 100, size=10)

def localizar():
    global numeros, vida
    
    numero = entrada.get()
    
    numero = int(numero)
    
    numeros.append(numero)
    
    conteo_numeros_elegidos.config(text=numeros)
    
    if numero in lista:
        ganaste()
        reinicio()
    else:
        vida -= 1
        vidas.config(text=f"Te quedan: {vida} intentos restantes")
        detener()

def ganaste():
    global mensaje
    mensaje = tk.Label(ventana, text="ganaste", font=("Arial", 18), bg=fondo, fg="red")
    mensaje.place(x=155, y=160)
    boton.config(state="disabled")
    
def detener():
    global mensaje
    if vida == 0:
        mensaje = tk.Label(ventana, text="perdiste", font=("Arial", 18), bg=fondo, fg="red")
        mensaje.place(x=155, y=160)
        boton.config(state="disabled")
        reinicio()
    else:
        None
    
def limpiar():
    global vida, numeros
    opcion.destroy()
    vida = 3
    numeros.clear()
    mensaje.destroy()
    vidas.config(text=f"Te quedan: {vida} intentos restantes")
    conteo_numeros_elegidos.config(text=numeros)
    entrada.delete(0, tk.END)
    boton.config(state="normal")
    
def reinicio():
    global opcion
    opcion = tk.Button(ventana, text="reiniciar", font=("Arial", 8), command= limpiar)
    opcion.place(x=175, y=210)
    



#ventana principal


ventana = tk.Tk()
ventana.geometry("800x600")
ventana.title("Adivina el numero")
ventana.resizable(False, False)
ventana.config(bg=fondo)


#Creacion de widgets principales

titulo = tk.Label(ventana, text="Adivina el numero", bg=fondo, fg="blue", font=("Arial", 25))

entrada = tk.Entry(ventana)

boton = tk.Button(ventana, text="Adivinar", bg=fondo, bd=1, command= localizar)

vidas = tk.Label(ventana, text=f"Te quedan: {vida} intentos restantes", bg=fondo)

conteo_numeros_elegidos = tk.Label(ventana, text=numeros, bg=fondo, fg="red")

pista = tk.Label(ventana, text=None, bg=fondo, fg="#ff00ae")



#Colocacion de los widgets

titulo.pack(pady=25)
entrada.pack(pady=50)
conteo_numeros_elegidos.pack(pady=5)
boton.pack(pady=10)
pista.pack(pady=30)
vidas.place(x=0, y=0)


ventana.mainloop()

