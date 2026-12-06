class Libro:
    def __init__(self, titulo: str, autor: str, isbn: str):
        if not titulo.strip() or not autor.strip() or not isbn.strip():
            raise ValueError("El título, el autor y el ISBN no pueden estar vacíos.")

        self.titulo = titulo.strip()
        self.autor = autor.strip()
        self.isbn = isbn.strip()
        self.disponible = True
        self.prestado_a = None

    def prestar(self, miembro):
        if not self.disponible:
            raise ValueError(f"El libro '{self.titulo}' ya está prestado.")
        self.disponible = False
        self.prestado_a = miembro

    def devolver(self):
        if self.disponible:
            raise ValueError(f"El libro '{self.titulo}' ya estaba disponible.")
        self.disponible = True
        self.prestado_a = None

    def __str__(self):
        if self.disponible:
            estado = "Disponible"
        else:
            estado = f"Prestado a {self.prestado_a.nombre} (DNI: {self.prestado_a.dni})"
        return f"[{self.isbn}] '{self.titulo}' - {self.autor} | Estado: {estado}"