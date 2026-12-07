from estudiante import Estudiante
from curso import Curso


class Facultad:
    def __init__(self):
        self.estudiantes = []
        self.cursos = []
        self.siguiente_id = 1

    def buscar_estudiante(self, matricula):
        matricula_limpia = matricula.strip()
        for estudiante in self.estudiantes:
            if estudiante.matricula == matricula_limpia:
                return estudiante
        return None

    def buscar_curso(self, codigo):
        codigo_limpio = codigo.strip()
        for curso in self.cursos:
            if curso.codigo == codigo_limpio:
                return curso
        return None

    def registrar_estudiante(self, nombre, apellido, matricula, carrera):
        if self.buscar_estudiante(matricula) is not None:
            raise ValueError(
                f"Ya existe un estudiante registrado con la matrícula '{matricula.strip()}'."
            )
        nuevo_estudiante = Estudiante(
            self.siguiente_id, nombre, apellido, matricula, carrera
        )
        self.estudiantes.append(nuevo_estudiante)
        self.siguiente_id += 1
        return nuevo_estudiante

    def registrar_curso(self, nombre, codigo, profesor, capacidad_maxima):
        if self.buscar_curso(codigo) is not None:
            raise ValueError(
                f"Ya existe un curso registrado con el código '{codigo.strip()}'."
            )
        nuevo_curso = Curso(nombre, codigo, profesor, capacidad_maxima)
        self.cursos.append(nuevo_curso)
        return nuevo_curso

    def inscribir_estudiante(self, matricula, codigo_curso):
        estudiante = self.buscar_estudiante(matricula)
        if estudiante is None:
            raise ValueError(
                f"No se encontró un estudiante con la matrícula '{matricula.strip()}'."
            )

        curso = self.buscar_curso(codigo_curso)
        if curso is None:
            raise ValueError(
                f"No se encontró un curso con el código '{codigo_curso.strip()}'."
            )

        estudiante.inscribirse(curso)

    def dar_de_baja_estudiante(self, matricula, codigo_curso):
        estudiante = self.buscar_estudiante(matricula)
        if estudiante is None:
            raise ValueError(
                f"No se encontró un estudiante con la matrícula '{matricula.strip()}'."
            )

        curso = self.buscar_curso(codigo_curso)
        if curso is None:
            raise ValueError(
                f"No se encontró un curso con el código '{codigo_curso.strip()}'."
            )

        estudiante.darse_de_baja(curso)

    def mostrar_cursos(self):
        if len(self.cursos) == 0:
            print("No hay cursos registrados en la facultad.")
        else:
            for curso in self.cursos:
                print(curso)

    def mostrar_estudiantes(self):
        if len(self.estudiantes) == 0:
            print("No hay estudiantes registrados en la facultad.")
        else:
            for estudiante in self.estudiantes:
                print(estudiante)