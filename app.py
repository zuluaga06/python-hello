
import csv

# Lista donde se almacenan las tareas
todos = []


# 1. Añadir una tarea
def add_one_task(title):
    todos.append(title)


# 2. Mostrar todas las tareas
def print_list():
    if not todos:
        print("No hay tareas pendientes.")
    else:
        for index, task in enumerate(todos, start=1):
            print(f"{index}. {task}")


# 3. Eliminar una tarea
def delete_task(number_to_delete):
    if 1 <= number_to_delete <= len(todos):
        todos.pop(number_to_delete - 1)
        print("Tarea eliminada correctamente.")
    else:
        print("Número de tarea no válido.")


# 4. Guardar tareas en CSV
def save_todos():
    with open("todos.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        for task in todos:
            writer.writerow([task])

    print("Tareas guardadas correctamente.")


# 5. Cargar tareas desde CSV
def load_todos():
    try:
        with open("todos.csv", "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            todos.clear()

            for row in reader:
                if row:
                    todos.append(row[0])

        print("Tareas cargadas correctamente.")

    except FileNotFoundError:
        print("Todavía no existe el archivo todos.csv.")


# 6. Menú principal
def main():
    # Cargar las tareas guardadas al iniciar
    load_todos()

    while True:
        print("\n===== LISTA DE TAREAS =====")
        print("1. Añadir tarea")
        print("2. Mostrar tareas")
        print("3. Eliminar tarea")
        print("4. Guardar tareas")
        print("5. Cargar tareas")
        print("6. Salir")

        option = input("\nSelecciona una opción: ")

        if option == "1":
            title = input("Escribe el título de la tarea: ")

            if title.strip():
                add_one_task(title.strip())
                print("Tarea añadida correctamente.")
            else:
                print("El título no puede estar vacío.")

        elif option == "2":
            print("\nTareas pendientes:")
            print_list()

        elif option == "3":
            print_list()

            if todos:
                try:
                    number = int(input("Número de tarea que deseas eliminar: "))
                    delete_task(number)
                except ValueError:
                    print("Debes introducir un número válido.")

        elif option == "4":
            save_todos()

        elif option == "5":
            load_todos()

        elif option == "6":
            save_todos()
            print("¡Hasta pronto!")
            break

        else:
            print("Opción no válida. Inténtalo de nuevo.")


# Ejecutar el programa
if __name__ == "__main__":
    main()
