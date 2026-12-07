class Estudiante:
    def __init__(self, id_estudiante, nombre, apellido, matricula, carrera):
        if (
            not nombre.strip()
            or not apellido.strip()
            or not matricula.strip()
            or not carrera.strip()
        ):
            raise ValueError("Ningún dato del estudiante puede estar vacío.")

        self.id_estudiante = id_estudiante
        self.nombre = nombre.strip()
        self.apellido = apellido.strip()
        self.matricula = matricula.strip()
        self.carrera = carrera.strip()
        self.cursos_inscriptos = []

    def inscribirse(self, curso):
        curso.inscribir_estudiante(self)
        self.cursos_inscriptos.append(curso)

    def darse_de_baja(self, curso):
        if curso not in self.cursos_inscriptos:
            raise ValueError(
                f"El estudiante {self.nombre} {self.apellido} no está inscripto en '{curso.nombre}'."
            )
        curso.dar_de_baja_estudiante(self)
        self.cursos_inscriptos.remove(curso)

    def __str__(self):
        if len(self.cursos_inscriptos) == 0:
            cursos_texto = "Ninguno"
        else:
            nombres = []
            for curso in self.cursos_inscriptos:
                nombres.append(curso.nombre)
            cursos_texto = ", ".join(nombres)
        return (
            f"[ID: {self.id_estudiante}] {self.nombre} {self.apellido} "
            f"(Matrícula: {self.matricula} | Carrera: {self.carrera}) "
            f"| Cursos: {cursos_texto}"
        )