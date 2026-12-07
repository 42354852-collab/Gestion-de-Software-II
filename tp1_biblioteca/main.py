from biblioteca import Biblioteca


def mostrar_menu():
    print("\n--- SISTEMA DE GESTIÓN DE BIBLIOTECA ---")
    print("1. Registrar libro")
    print("2. Registrar miembro")
    print("3. Prestar libro")
    print("4. Devolver libro")
    print("5. Consultar estado de todos los libros")
    print("6. Consultar estado de todos los miembros")
    print("0. Salir")


def main():
    biblioteca = Biblioteca()

    while True:
        mostrar_menu()
        opcion = input("Elegí una opción: ").strip()

        try:
            if opcion == "1":
                titulo = input("Título del libro: ")
                autor = input("Autor: ")
                isbn = input("ISBN: ")
                biblioteca.registrar_libro(titulo, autor, isbn)
                print("Libro registrado con éxito.")

            elif opcion == "2":
                nombre = input("Nombre del miembro: ")
                dni = input("DNI: ")
                biblioteca.registrar_miembro(nombre, dni)
                print("Miembro registrado con éxito.")

            elif opcion == "3":
                isbn = input("ISBN del libro a prestar: ")
                dni = input("DNI del miembro: ")
                biblioteca.prestar_libro(isbn, dni)
                print("Préstamo registrado con éxito.")

            elif opcion == "4":
                isbn = input("ISBN del libro a devolver: ")
                dni = input("DNI del miembro: ")
                biblioteca.devolver_libro(isbn, dni)
                print("Devolución registrada con éxito.")

            elif opcion == "5":
                print("\n--- ESTADO DE LOS LIBROS ---")
                biblioteca.mostrar_libros()

            elif opcion == "6":
                print("\n--- ESTADO DE LOS MIEMBROS ---")
                biblioteca.mostrar_miembros()

            elif opcion == "0":
                print("Saliendo del sistema...")
                break

            else:
                print("Opción no válida. Intentá de nuevo.")

        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()