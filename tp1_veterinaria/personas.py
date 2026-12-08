class Persona:
    def __init__(self, id_persona, nombre, telefono):
        self.__id_persona = id_persona
        self.__nombre = ""
        self.__telefono = ""

        self.set_nombre(nombre)
        self.set_telefono(telefono)

    def get_id(self):
        return self.__id_persona

    def get_nombre(self):
        return self.__nombre

    def get_telefono(self):
        return self.__telefono

    def set_nombre(self, nombre):
        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        self.__nombre = nombre.strip()

    def set_telefono(self, telefono):
        if not telefono.strip():
            raise ValueError("El teléfono no puede estar vacío.")
        self.__telefono = telefono.strip()

    def obtener_rol(self):
        return "Persona"

    def __str__(self):
        return f"[{self.obtener_rol()} ID: {self.__id_persona}] {self.__nombre} | Tel: {self.__telefono}"


class Cliente(Persona):
    def __init__(self, id_cliente, nombre, telefono, direccion):
        super().__init__(id_cliente, nombre, telefono)
        self.__direccion = ""
        self.set_direccion(direccion)
        self.__mascotas = []

    def get_direccion(self):
        return self.__direccion

    def set_direccion(self, direccion):
        if not direccion.strip():
            raise ValueError("La dirección no puede estar vacía.")
        self.__direccion = direccion.strip()

    def get_mascotas(self):
        return self.__mascotas

    def agregar_mascota(self, mascota):
        self.__mascotas.append(mascota)

    def buscar_mascota(self, id_mascota):
        for mascota in self.__mascotas:
            if mascota.get_id() == id_mascota:
                return mascota
        return None

    def eliminar_mascota(self, id_mascota):
        mascota = self.buscar_mascota(id_mascota)
        if mascota is None:
            raise ValueError(f"El cliente no tiene una mascota con ID {id_mascota}.")
        self.__mascotas.remove(mascota)

    def obtener_rol(self):
        return "Cliente"

    def __str__(self):
        base = super().__str__()
        if len(self.__mascotas) == 0:
            mascotas_texto = "Sin mascotas"
        else:
            nombres = []
            for mascota in self.__mascotas:
                nombres.append(f"{mascota.get_nombre()} (ID:{mascota.get_id()})")
            mascotas_texto = ", ".join(nombres)
        return f"{base} | Dir: {self.__direccion} | Mascotas: {mascotas_texto}"


class Veterinario(Persona):
    def __init__(self, id_veterinario, nombre, telefono, especialidad, disponible=True):
        super().__init__(id_veterinario, nombre, telefono)
        self.__especialidad = ""
        self.set_especialidad(especialidad)
        self.__disponible = True
        self.set_disponible(disponible)

    def get_especialidad(self):
        return self.__especialidad

    def set_especialidad(self, especialidad):
        if not especialidad.strip():
            raise ValueError("La especialidad no puede estar vacía.")
        self.__especialidad = especialidad.strip()

    def get_disponible(self):
        return self.__disponible

    def set_disponible(self, disponible):
        if disponible is not True and disponible is not False:
            raise ValueError("La disponibilidad debe ser True o False.")
        self.__disponible = disponible

    def obtener_rol(self):
        return "Veterinario"

    def __str__(self):
        base = super().__str__()
        if self.__disponible:
            estado = "Disponible"
        else:
            estado = "No disponible"
        return f"{base} | Especialidad: {self.__especialidad} | Estado: {estado}"