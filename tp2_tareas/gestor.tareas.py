class GestorTareas:
    def __init__(self):
        self.por_hacer = []
        self.en_progreso = []
        self.completadas = []

    def agregar_tarea(self, texto):
        if not texto.strip():
            raise ValueError("La tarea no puede estar vacía.")
        self.por_hacer.append(texto.strip())

    def mover_a_en_progreso(self, indice):
        if indice < 0 or indice >= len(self.por_hacer):
            raise ValueError("Debe seleccionar una tarea de 'Por hacer'.")
        tarea = self.por_hacer.pop(indice)
        self.en_progreso.append(tarea)

    def mover_a_completadas(self, indice):
        if indice < 0 or indice >= len(self.en_progreso):
            raise ValueError("Debe seleccionar una tarea de 'En progreso'.")
        tarea = self.en_progreso.pop(indice)
        self.completadas.append(tarea)

    def eliminar_tarea(self, nombre_lista, indice):
        if nombre_lista == "por_hacer":
            lista = self.por_hacer
        elif nombre_lista == "en_progreso":
            lista = self.en_progreso
        elif nombre_lista == "completadas":
            lista = self.completadas
        else:
            raise ValueError("Lista no válida.")

        if indice < 0 or indice >= len(lista):
            raise ValueError("Debe seleccionar una tarea para eliminar.")
        lista.pop(indice)