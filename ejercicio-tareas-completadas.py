print("     MI LISTA DE TAREAS    ")

pendientes = ['Lavar la ropa', 'Estudiar python']


completadas = []

while True:
    print("MENÚ PRINCIPAL")
    print("1- Agregar tarea")
    print("2- Ver tareas pendientes")
    print("3- Completar tarea")
    print("4- Ver tareas completadas")
    print("5- Eliminar tarea ")
    print("6- Salir")

    opcion = int(input("Selecciona una opción: "))
    if opcion == 1:
        descripción = input("Descripción de la tarea: ")
        if descripción != "":
            pendientes.append(descripción)
            print(" Tarea agregada.")
        else:
            print(" Error: la descripción no puede estar vacía")

    elif opcion == 2:
        if len(pendientes) == 0:
            print("No hay tareas pendientes.")
        else:
            print(" Pendientes: ")
            for i in range(len(pendientes)):
                print(i + 1, "-", pendientes[i])
    elif opcion == 3:
        tareaACompletar = int(input("Seleccione el numero de la tarea a completar :"))
        taraeCompletada = pendientes[tareaACompletar - 1]
        completadas.append(taraeCompletada)
        del pendientes[tareaACompletar - 1]
    elif opcion == 4:
        if len(completadas) == 0:
            print("No hay tareas completadas.")
        else:
            print(" Completadas: ")
            for i in range(len(completadas)):
                print(i + 1, "-", completadas[i])
                
    elif opcion == 5:
        tareaAEliminar = int(input("Seleccione el numero de la tarea a eliminar :")) - 1
        for i in range(len(pendientes)):
                print(i + 1, "-", pendientes[i])
        
        pendientes.remove(pendientes[tareaAEliminar])