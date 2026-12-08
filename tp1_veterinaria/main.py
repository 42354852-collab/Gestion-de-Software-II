from veterinaria import Veterinaria


def leer_disponibilidad():
    respuesta = input("¿Está disponible? (s/n): ").strip().lower()
    if respuesta == "s":
        return True
    elif respuesta == "n":
        return False
    else:
        raise ValueError("Debe ingresar 's' para Sí o 'n' para No.")


def menu_clientes_mascotas(vet):
    while True:
        print("\n--- CLIENTES Y MASCOTAS ---")
        print("1. Registrar cliente")
        print("2. Modificar cliente")
        print("3. Eliminar cliente")
        print("4. Registrar mascota a un cliente")
        print("5. Modificar mascota")
        print("6. Eliminar mascota")
        print("7. Listar clientes y sus mascotas")
        print("0. Volver al menú principal")
        opcion = input("Elegí una opción: ").strip()

        try:
            if opcion == "1":
                nombre = input("Nombre del cliente: ")
                telefono = input("Teléfono: ")
                direccion = input("Dirección: ")
                cliente = vet.registrar_cliente(nombre, telefono, direccion)
                print(f"Cliente registrado con éxito (ID: {cliente.get_id()}).")

            elif opcion == "2":
                id_cliente = int(input("ID del cliente a modificar: "))
                nombre = input("Nuevo nombre: ")
                telefono = input("Nuevo teléfono: ")
                direccion = input("Nueva dirección: ")
                vet.modificar_cliente(id_cliente, nombre, telefono, direccion)
                print("Cliente modificado con éxito.")

            elif opcion == "3":
                id_cliente = int(input("ID del cliente a eliminar: "))
                vet.eliminar_cliente(id_cliente)
                print("Cliente eliminado con éxito.")

            elif opcion == "4":
                id_cliente = int(input("ID del cliente dueño: "))
                nombre = input("Nombre de la mascota: ")
                especie = input("Especie (ej. Perro, Gato): ")
                raza = input("Raza: ")
                edad = int(input("Edad (años): "))
                mascota = vet.registrar_mascota(id_cliente, nombre, especie, raza, edad)
                print(f"Mascota registrada con éxito (ID: {mascota.get_id()}).")

            elif opcion == "5":
                id_cliente = int(input("ID del cliente dueño: "))
                id_mascota = int(input("ID de la mascota a modificar: "))
                nombre = input("Nuevo nombre: ")
                especie = input("Nueva especie: ")
                raza = input("Nueva raza: ")
                edad = int(input("Nueva edad (años): "))
                vet.modificar_mascota(id_cliente, id_mascota, nombre, especie, raza, edad)
                print("Mascota modificada con éxito.")

            elif opcion == "6":
                id_cliente = int(input("ID del cliente dueño: "))
                id_mascota = int(input("ID de la mascota a eliminar: "))
                vet.eliminar_mascota(id_cliente, id_mascota)
                print("Mascota eliminada con éxito.")

            elif opcion == "7":
                vet.mostrar_clientes()

            elif opcion == "0":
                break
            else:
                print("Opción no válida.")

        except ValueError as error:
            print("Error:", error)


def menu_veterinarios(vet):
    while True:
        print("\n--- VETERINARIOS ---")
        print("1. Registrar veterinario")
        print("2. Modificar veterinario")
        print("3. Eliminar veterinario")
        print("4. Listar veterinarios")
        print("0. Volver al menú principal")
        opcion = input("Elegí una opción: ").strip()

        try:
            if opcion == "1":
                nombre = input("Nombre del veterinario: ")
                telefono = input("Teléfono: ")
                especialidad = input("Especialidad: ")
                disponible = leer_disponibilidad()
                nuevo = vet.registrar_veterinario(nombre, telefono, especialidad, disponible)
                print(f"Veterinario registrado con éxito (ID: {nuevo.get_id()}).")

            elif opcion == "2":
                id_vet = int(input("ID del veterinario a modificar: "))
                nombre = input("Nuevo nombre: ")
                telefono = input("Nuevo teléfono: ")
                especialidad = input("Nueva especialidad: ")
                disponible = leer_disponibilidad()
                vet.modificar_veterinario(id_vet, nombre, telefono, especialidad, disponible)
                print("Veterinario modificado con éxito.")

            elif opcion == "3":
                id_vet = int(input("ID del veterinario a eliminar: "))
                vet.eliminar_veterinario(id_vet)
                print("Veterinario eliminado con éxito.")

            elif opcion == "4":
                vet.mostrar_veterinarios()

            elif opcion == "0":
                break
            else:
                print("Opción no válida.")

        except ValueError as error:
            print("Error:", error)


def menu_turnos(vet):
    while True:
        print("\n--- TURNOS ---")
        print("1. Registrar turno")
        print("2. Listar turnos por veterinario")
        print("3. Listar turnos por mascota")
        print("0. Volver al menú principal")
        opcion = input("Elegí una opción: ").strip()

        try:
            if opcion == "1":
                id_cliente = int(input("ID del cliente: "))
                id_mascota = int(input("ID de la mascota: "))
                id_vet = int(input("ID del veterinario: "))
                fecha = input("Fecha (ej. 15/12/2026): ")
                hora = input("Hora (ej. 10:30): ")
                turno = vet.registrar_turno(id_cliente, id_mascota, id_vet, fecha, hora)
                print(f"Turno registrado con éxito (ID: {turno.get_id()}).")

            elif opcion == "2":
                id_vet = int(input("ID del veterinario: "))
                vet.mostrar_turnos_por_veterinario(id_vet)

            elif opcion == "3":
                id_mascota = int(input("ID de la mascota: "))
                vet.mostrar_turnos_por_mascota(id_mascota)

            elif opcion == "0":
                break
            else:
                print("Opción no válida.")

        except ValueError as error:
            print("Error:", error)


def menu_productos_ventas(vet):
    while True:
        print("\n--- PRODUCTOS Y VENTAS ---")
        print("1. Registrar Alimento")
        print("2. Registrar Medicamento")
        print("3. Registrar Accesorio")
        print("4. Listar productos")
        print("5. Registrar venta a cliente")
        print("6. Listar ventas con totales por cliente")
        print("0. Volver al menú principal")
        opcion = input("Elegí una opción: ").strip()

        try:
            if opcion == "1":
                nombre = input("Nombre del alimento: ")
                precio = float(input("Precio: "))
                stock = int(input("Stock inicial: "))
                peso = float(input("Peso (kg): "))
                prod = vet.registrar_alimento(nombre, precio, stock, peso)
                print(f"Alimento registrado con éxito (ID: {prod.get_id()}).")

            elif opcion == "2":
                nombre = input("Nombre del medicamento: ")
                precio = float(input("Precio: "))
                stock = int(input("Stock inicial: "))
                dosis = input("Dosis recomendada: ")
                prod = vet.registrar_medicamento(nombre, precio, stock, dosis)
                print(f"Medicamento registrado con éxito (ID: {prod.get_id()}).")

            elif opcion == "3":
                nombre = input("Nombre del accesorio: ")
                precio = float(input("Precio: "))
                stock = int(input("Stock inicial: "))
                material = input("Material: ")
                prod = vet.registrar_accesorio(nombre, precio, stock, material)
                print(f"Accesorio registrado con éxito (ID: {prod.get_id()}).")

            elif opcion == "4":
                vet.mostrar_productos()

            elif opcion == "5":
                id_cliente = int(input("ID del cliente: "))
                id_producto = int(input("ID del producto: "))
                cantidad = int(input("Cantidad a comprar: "))
                venta = vet.registrar_venta(id_cliente, id_producto, cantidad)
                print(f"Venta registrada con éxito. Total: ${venta.get_total():.2f}")

            elif opcion == "6":
                vet.mostrar_ventas_por_cliente()

            elif opcion == "0":
                break
            else:
                print("Opción no válida.")

        except ValueError as error:
            print("Error:", error)


def main():
    vet = Veterinaria()

    while True:
        print("\n=== SISTEMA DE GESTIÓN DE VETERINARIA ===")
        print("1. Clientes y Mascotas (CRUD)")
        print("2. Veterinarios (CRUD)")
        print("3. Turnos")
        print("4. Productos y Ventas")
        print("0. Salir")
        opcion = input("Elegí una opción: ").strip()

        if opcion == "1":
            menu_clientes_mascotas(vet)
        elif opcion == "2":
            menu_veterinarios(vet)
        elif opcion == "3":
            menu_turnos(vet)
        elif opcion == "4":
            menu_productos_ventas(vet)
        elif opcion == "0":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intentá de nuevo.")


if __name__ == "__main__":
    main()