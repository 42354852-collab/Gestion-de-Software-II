from facultad import Facultad


def mostrar_menu():
    print("\n--- SISTEMA DE GESTIÓN DE FACULTAD ---")
    print("1. Registrar estudiante")
    print("2. Registrar curso")
    print("3. Inscribir estudiante a un curso")
    print("4. Dar de baja estudiante de un curso")
    print("5. Consultar estado de todos los cursos")
    print("6. Consultar estado de todos los estudiantes")
    print("0. Salir")


def main():
    facultad = Facultad()

    while True:
        mostrar_menu()
        opcion = input("Elegí una opción: ").strip()

        try:
            if opcion == "1":
                nombre = input("Nombre: ")
                apellido = input("Apellido: ")
                matricula = input("Número de matrícula: ")
                carrera = input("Carrera: ")
                facultad.registrar_estudiante(nombre, apellido, matricula, carrera)
                print("Estudiante registrado con éxito.")

            elif opcion == "2":
                nombre = input("Nombre del curso: ")
                codigo = input("Código del curso: ")
                profesor = input("Profesor a cargo: ")
                capacidad_texto = input("Capacidad máxima: ").strip()
                capacidad = int(capacidad_texto)
                facultad.registrar_curso(nombre, codigo, profesor, capacidad)
                print("Curso registrado con éxito.")

            elif opcion == "3":
                matricula = input("Matrícula del estudiante: ")
                codigo = input("Código del curso: ")
                facultad.inscribir_estudiante(matricula, codigo)
                print("Inscripción realizada con éxito.")

            elif opcion == "4":
                matricula = input("Matrícula del estudiante: ")
                codigo = input("Código del curso: ")
                facultad.dar_de_baja_estudiante(matricula, codigo)
                print("Baja realizada con éxito.")

            elif opcion == "5":
                print("\n--- ESTADO DE LOS CURSOS ---")
                facultad.mostrar_cursos()

            elif opcion == "6":
                print("\n--- ESTADO DE LOS ESTUDIANTES ---")
                facultad.mostrar_estudiantes()

            elif opcion == "0":
                print("Saliendo del sistema...")
                break

            else:
                print("Opción no válida. Intentá de nuevo.")

        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()