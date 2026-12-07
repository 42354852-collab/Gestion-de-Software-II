class Curso:
    def __init__(self, nombre, codigo, profesor, capacidad_maxima):
        if not nombre.strip() or not codigo.strip() or not profesor.strip():
            raise ValueError("El nombre, el código y el profesor no pueden estar vacíos.")
        if capacidad_maxima <= 0:
            raise ValueError("La capacidad máxima debe ser mayor a 0.")

        self.nombre = nombre.strip()
        self.codigo = codigo.strip()
        self.profesor = profesor.strip()
        self.capacidad_maxima = capacidad_maxima
        self.estudiantes_inscriptos = []

    def cantidad_inscriptos(self):
        return len(self.estudiantes_inscriptos)

    def cupos_disponibles(self):
        return self.capacidad_maxima - len(self.estudiantes_inscriptos)

    def inscribir_estudiante(self, estudiante):
        if estudiante in self.estudiantes_inscriptos:
            raise ValueError(
                f"El estudiante {estudiante.nombre} {estudiante.apellido} ya está inscripto en '{self.nombre}'."
            )
        if self.cupos_disponibles() <= 0:
            raise ValueError(f"El curso '{self.nombre}' no tiene cupos disponibles.")
        self.estudiantes_inscriptos.append(estudiante)

    def dar_de_baja_estudiante(self, estudiante):
        if estudiante not in self.estudiantes_inscriptos:
            raise ValueError(f"El estudiante {estudiante.nombre} {estudiante.apellido} no figura en '{self.nombre}'.")
        self.estudiantes_inscriptos.remove(estudiante)

    def __str__(self):
        return (
            f"[{self.codigo}] {self.nombre} - Prof.: {self.profesor} "
            f"| Inscriptos: {self.cantidad_inscriptos()}/{self.capacidad_maxima} "
            f"| Cupos disponibles: {self.cupos_disponibles()}"
        )