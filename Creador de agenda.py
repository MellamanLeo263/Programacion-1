import json
import os

ARCHIVO = "agenda.json"


#Lo que se hace esta funcion es cargar la agenda.json para poder ver que datos contiene
#y ademas regresa sus valores
def cargar_agenda():
    if os.path.exists(ARCHIVO):
        try:
            with open(ARCHIVO, "r", encoding="utf-8") as archivo:
                return json.load(archivo)
        except (json.JSONDecodeError, OSError):
            print("No se pudo cargar la agenda.")
            return {}

    return {}


#Esta funcion se encarga de almacenar los datos que se guardan en la agenda
def guardar_agenda(agenda):
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(agenda, archivo, indent=4, ensure_ascii=False)


#Funcion encargada de agregar y almacenar los eventos dentro de la agenda
def agregar_evento(agenda):
    print("\n--- AGREGAR EVENTO ---")
    
    nombre = input("Nombre del evento: ")
    fecha = input("Fecha (DD/MM/AAAA): ")
    hora = input("Hora (HH:MM): ")
    lugar = input("Lugar: ")
    descripcion = input("Descripcion: ")

    evento = {
        "nombre": nombre,
        "hora": hora,
        "lugar": lugar,
        "descripcion": descripcion
    }
    
    #Se agregan a la lista pirncipal de eventos

    if fecha not in agenda:
        agenda[fecha] = []

    agenda[fecha].append(evento)

    print("\nEvento agregado correctamente.")


#Esta funcion se encarga de ver los eventos que estan almacenados en la agenda
def consultar_eventos(agenda):
    print("\n--- CONSULTAR EVENTOS ---")

    fecha = input("Ingrese la fecha (DD/MM/AAAA): ")

    if fecha in agenda:
        print("\nEventos del dia:", fecha)

        for i, evento in enumerate(agenda[fecha], 1):
            print(f"\nEvento {i}")
            print("Nombre", evento["nombre"])
            print("Hora:", evento["hora"])
            print("Lugar:", evento["lugar"])
            print("Descripcion:", evento["descripcion"])

    else:
        print("\nNo hay eventos registrados para esa fecha.")


#Mostramos la agenda con todos los datos que ya contiene y que estan completamente en su base de datos
#de esta manera nos da una vision de todo lo registrado en .json
def mostrar_agenda(agenda):
    print("\n--- AGENDA COMPLETA ---")

    if not agenda:
        print("La agenda esta vacia.")
        return

    for fecha, eventos in agenda.items():

        print("\nFecha:", fecha)

        for i, evento in enumerate(eventos, 1):
            print(f"\nEvento {i}")
            print("Nombre:", evento["nombre"])
            print("Hora:", evento["hora"])
            print("Lugar:", evento["lugar"])
            print("Descripcion:", evento["descripcion"])


#Esta funcion sirve para eliminar un evento determinado en .json y si queremos despejar algo de la agenda
def eliminar_evento(agenda):
    print("\n--- ELIMINAR EVENTO ---")

    fecha = input("Ingrese la fecha (DD/MM/AAAA): ")

    if fecha not in agenda:
        print("No existen eventos en esa fecha.")
        return

    for i, evento in enumerate(agenda[fecha], 1):
        print(f"\n{i}. {evento['hora']} - {evento['descripcion']}")

    try:
        opcion = int(input("\nNumero del evento que desea eliminar: "))

        if 1 <= opcion <= len(agenda[fecha]):
            eliminado = agenda[fecha].pop(opcion - 1)

            print("\nEvento eliminado:", eliminado["descripcion"])

            if not agenda[fecha]:
                del agenda[fecha]

        else:
            print("Numero de evento no valido.")

    except ValueError:
        print("Debe ingresar un numero.")


#Esta funcion sirve principalmente para eliminar eventos de fechas determinadas pero sin afectar a los demas eventos que podrian
#estar relacionados con esta
def liberar_fecha(agenda):
    print("\n--- LIBERAR FECHA ---")

    fecha = input("Ingrese la fecha que desea liberar: ")

    if fecha in agenda:
        del agenda[fecha]
        print("\nFecha liberada correctamente.")

    else:
        print("\nLa fecha no existe en la agenda.")


#Eliminar todos los datos que estan registrados en la agenda
def vaciar_agenda(agenda):
    print("\n--- VACIAR AGENDA ---")

    confirmar = input("¿Desea eliminar todos los eventos? (s/n): ")

    if confirmar.lower() == "s":
        agenda.clear()
        print("\nAgenda vaciada correctamente.")

    else:
        print("\nOperacion cancelada.")


#Froma principal del programa y su menu de seleccion inicial, donde inicia cada una de las funciones creadas con anterioriedad
def main():

    agenda = cargar_agenda()

    print("     ★ Agenda de eventos ★"      )

    while True:

        print("\n------------- MENU ----------------")
        print("1. Salir")
        print("2. Agregar evento")
        print("3. Consultar eventos de una fecha")
        print("4. Mostrar agenda completa")
        print("5. Eliminar evento")
        print("6. Liberar fecha")
        print("7. Vaciar agenda")
        print("------------------------------------")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            guardar_agenda(agenda)
            print("\nAgenda guardada. Hasta pronto.")
            break

        elif opcion == "2":
            agregar_evento(agenda)
            guardar_agenda(agenda)

        elif opcion == "3":
            consultar_eventos(agenda)

        elif opcion == "4":
            mostrar_agenda(agenda)

        elif opcion == "5":
            eliminar_evento(agenda)
            guardar_agenda(agenda)

        elif opcion == "6":
            liberar_fecha(agenda)
            guardar_agenda(agenda)

        elif opcion == "7":
            vaciar_agenda(agenda)
            guardar_agenda(agenda)

        else:
            print("\nOpcion no valida.")


# EJECUTAR PROGRAMA
main()
