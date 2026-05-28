# AGENDA DE CONTACTOS
# ===================

# Listas para guardar los datos
# nombres = []
# telefonos = []

# print("=== MI AGENDA ===")

# while True:
#     mostrar menú (5 opciones)
#     pedir opcion
#     
#     if opcion es agregar:
#         pedir nombre
#         pedir telefono
#         agregar a ambas listas con .append()
#         confirmar
#     
#     elif opcion es ver todos:
#         si no hay contactos, avisar
#         sino, recorrer y mostrar cada uno
#     
#     elif opcion es buscar:
#         pedir nombre a buscar
#         recorrer la lista de nombres
#         si lo encuentra, mostrar el telefono
#         si no, avisar que no existe
#     
#     elif opcion es eliminar:
#         pedir nombre a eliminar
#         buscarlo, si existe usar .pop() en ambas listas
#     
#     elif opcion es salir:
#         break


# Recorremos con índice para saber la posición
# encontrado = False

# "for i in range(len(nombres)):
#    if nombres[i] == nombre_buscado:
#       print("telefono: " + telefonos[i])
#       encontrado = True
#       break

# if not encontrado:
#    print("No se encontró")
# AGENDA DE CONTACTOS
# ===================

# Listas para guardar los datos
nombres = ["Ivan", "Maria", "Pedro"]
telefonos = ["123456789", "987654321", "555555555"]

print("=== MI AGENDA ===")

#     mostrar menú (5 opciones)
while True:
    print("\n--- MENÚ DE OPCIONES ---")
    print("1- Agregar contacto")
    print("2- Ver todos los contactos")
    print("3- Buscar contacto")
    print("4- Eliminar contacto")
    print("5- Salir")

#     pedir opcion
    opcion = int(input("Seleccione una opcion: "))   
    #     if opcion es agregar:
#         pedir nombre
#         pedir telefono
#         agregar a ambas listas con .append()
#         confirmar
    if opcion == 1:
        nombre = input("Ingresar nombre: ")
        nombres.append(nombre)
        telefono = input("Ingresar telefono: ")
        telefonos.append(telefono)
        print("Contacto agregado a la agenda.")

#     elif opcion es ver todos:
#         si no hay contactos, avisar
#         sino, recorrer y mostrar cada uno
    elif opcion == 2:
        if nombres == []: 
            print("NO HAY CONTACTOS EN LA AGENDA.")
        else: 
            print("\n LISTA DE CONTACTOS")
        for i in range(len(nombres)): 
            print(f"Nombre: {nombres[i]} - telefono: {telefonos[i]}")
        
    elif opcion == 3:
        nombre_buscado = input("Nombre del contacto que busca: ")
        encontrado = False
        for i in range(len(nombres)): 
            if nombres[i] == nombre_buscado:
                print(f"Nombre: {nombres[i]} - telefono: {telefonos[i]}")
                encontrado = True
        if (encontrado == False): 
            print ("Contacto no encontrado")
