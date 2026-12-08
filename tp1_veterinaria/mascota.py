class Mascota:
    def __init__(self, id_mascota, nombre, especie, raza, edad):
        self.__id_mascota = id_mascota
        self.__nombre = ""
        self.__especie = ""
        self.__raza = ""
        self.__edad = 0

        self.set_nombre(nombre)
        self.set_especie(especie)
        self.set_raza(raza)
        self.set_edad(edad)

    # --- GETTERS (para leer los atributos privados) ---
    def get_id(self):
        return self.__id_mascota

    def get_nombre(self):
        return self.__nombre

    def get_especie(self):
        return self.__especie

    def get_raza(self):
        return self.__raza

    def get_edad(self):
        return self.__edad

    # --- SETTERS (para validar y modificar los atributos privados) ---
    def set_nombre(self, nombre):
        if not nombre.strip():
            raise ValueError("El nombre de la mascota no puede estar vacío.")
        self.__nombre = nombre.strip()

    def set_especie(self, especie):
        if not especie.strip():
            raise ValueError("La especie no puede estar vacía.")
        self.__especie = especie.strip()

    def set_raza(self, raza):
        if not raza.strip():
            raise ValueError("La raza no puede estar vacía.")
        self.__raza = raza.strip()

    def set_edad(self, edad):
        if edad < 0:
            raise ValueError("La edad de la mascota no puede ser negativa.")
        self.__edad = edad

    def __str__(self):
        return (
            f"[ID Mascota: {self.__id_mascota}] {self.__nombre} "
            f"({self.__especie} - {self.__raza}, {self.__edad} años)"
        )