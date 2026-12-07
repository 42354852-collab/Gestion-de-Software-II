from libro import Libro
from miembro import Miembro


class Biblioteca:
    def __init__(self):
        self.libros = []
        self.miembros = []

    def buscar_libro(self, isbn):
        isbn_limpio = isbn.strip()
        for libro in self.libros:
            if libro.isbn == isbn_limpio:
                return libro
        return None

    def buscar_miembro(self, dni):
        dni_limpio = dni.strip()
        for miembro in self.miembros:
            if miembro.dni == dni_limpio:
                return miembro
        return None

    def registrar_libro(self, titulo, autor, isbn):
        if self.buscar_libro(isbn) is not None:
            raise ValueError(f"Ya existe un libro registrado con el ISBN '{isbn.strip()}'.")
        nuevo_libro = Libro(titulo, autor, isbn)
        self.libros.append(nuevo_libro)
        return nuevo_libro

    def registrar_miembro(self, nombre, dni):
        if self.buscar_miembro(dni) is not None:
            raise ValueError(f"Ya existe un miembro registrado con el DNI '{dni.strip()}'.")
        nuevo_miembro = Miembro(nombre, dni)
        self.miembros.append(nuevo_miembro)
        return nuevo_miembro

    def prestar_libro(self, isbn, dni):
        libro = self.buscar_libro(isbn)
        if libro is None:
            raise ValueError(f"No se encontró un libro con el ISBN '{isbn.strip()}'.")

        miembro = self.buscar_miembro(dni)
        if miembro is None:
            raise ValueError(f"No se encontró un miembro con el DNI '{dni.strip()}'.")

        miembro.tomar_prestado(libro)

    def devolver_libro(self, isbn, dni):
        libro = self.buscar_libro(isbn)
        if libro is None:
            raise ValueError(f"No se encontró un libro con el ISBN '{isbn.strip()}'.")

        miembro = self.buscar_miembro(dni)
        if miembro is None:
            raise ValueError(f"No se encontró un miembro con el DNI '{dni.strip()}'.")

        miembro.devolver_libro(libro)

    def mostrar_libros(self):
        if len(self.libros) == 0:
            print("No hay libros registrados en la biblioteca.")
        else:
            for libro in self.libros:
                print(libro)

    def mostrar_miembros(self):
        if len(self.miembros) == 0:
            print("No hay miembros registrados en la biblioteca.")
        else:
            for miembro in self.miembros:
                print(miembro)