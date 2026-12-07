class Miembro:
    def __init__(self, nombre, dni):
        if not nombre.strip() or not dni.strip():
            raise ValueError("El nombre y el DNI no pueden estar vacíos.")

        self.nombre = nombre.strip()
        self.dni = dni.strip()
        self.libros_prestados = []

    def tomar_prestado(self, libro):
        libro.prestar(self)
        self.libros_prestados.append(libro)

    def devolver_libro(self, libro):
        if libro not in self.libros_prestados:
            raise ValueError(f"El miembro {self.nombre} no tiene prestado el libro '{libro.titulo}'.")
        libro.devolver()
        self.libros_prestados.remove(libro)

    def __str__(self):
        if len(self.libros_prestados) == 0:
            libros_texto = "Ninguno"
        else:
            titulos = []
            for libro in self.libros_prestados:
                titulos.append(libro.titulo)
            libros_texto = ", ".join(titulos)
        return f"Miembro: {self.nombre} (DNI: {self.dni}) | Libros prestados: {libros_texto}"