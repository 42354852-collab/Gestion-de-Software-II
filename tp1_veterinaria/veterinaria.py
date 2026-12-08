from mascota import Mascota
from personas import Cliente, Veterinario
from productos import Alimento, Medicamento, Accesorio
from operaciones import Turno, Venta


class Veterinaria:
    def __init__(self):
        # Diccionarios: {id: objeto} para buscar, modificar y borrar rápido
        self.clientes = {}
        self.veterinarios = {}
        self.productos = {}

        # Listas: historial ordenado de operaciones
        self.turnos = []
        self.ventas = []

        # Contadores para generar IDs únicos automáticamente
        self.siguiente_id_cliente = 1
        self.siguiente_id_mascota = 1
        self.siguiente_id_veterinario = 1
        self.siguiente_id_producto = 1
        self.siguiente_id_turno = 1
        self.siguiente_id_venta = 1

    # --- CRUD DE CLIENTES ---
    def obtener_cliente(self, id_cliente):
        if id_cliente not in self.clientes:
            raise ValueError(f"No existe un cliente con ID {id_cliente}.")
        return self.clientes[id_cliente]

    def registrar_cliente(self, nombre, telefono, direccion):
        nuevo = Cliente(self.siguiente_id_cliente, nombre, telefono, direccion)
        self.clientes[self.siguiente_id_cliente] = nuevo
        self.siguiente_id_cliente += 1
        return nuevo

    def modificar_cliente(self, id_cliente, nombre, telefono, direccion):
        cliente = self.obtener_cliente(id_cliente)
        cliente.set_nombre(nombre)
        cliente.set_telefono(telefono)
        cliente.set_direccion(direccion)

    def eliminar_cliente(self, id_cliente):
        self.obtener_cliente(id_cliente)
        del self.clientes[id_cliente]

    def mostrar_clientes(self):
        if len(self.clientes) == 0:
            print("No hay clientes registrados.")
        else:
            for cliente in self.clientes.values():
                print(cliente)
                for mascota in cliente.get_mascotas():
                    print("   ->", mascota)

    # --- CRUD DE MASCOTAS ---
    def registrar_mascota(self, id_cliente, nombre, especie, raza, edad):
        cliente = self.obtener_cliente(id_cliente)
        nueva = Mascota(self.siguiente_id_mascota, nombre, especie, raza, edad)
        cliente.agregar_mascota(nueva)
        self.siguiente_id_mascota += 1
        return nueva

    def modificar_mascota(self, id_cliente, id_mascota, nombre, especie, raza, edad):
        cliente = self.obtener_cliente(id_cliente)
        mascota = cliente.buscar_mascota(id_mascota)
        if mascota is None:
            raise ValueError(f"El cliente {id_cliente} no tiene una mascota con ID {id_mascota}.")
        mascota.set_nombre(nombre)
        mascota.set_especie(especie)
        mascota.set_raza(raza)
        mascota.set_edad(edad)

    def eliminar_mascota(self, id_cliente, id_mascota):
        cliente = self.obtener_cliente(id_cliente)
        cliente.eliminar_mascota(id_mascota)

    # --- CRUD DE VETERINARIOS ---
    def obtener_veterinario(self, id_veterinario):
        if id_veterinario not in self.veterinarios:
            raise ValueError(f"No existe un veterinario con ID {id_veterinario}.")
        return self.veterinarios[id_veterinario]

    def registrar_veterinario(self, nombre, telefono, especialidad, disponible=True):
        nuevo = Veterinario(
            self.siguiente_id_veterinario, nombre, telefono, especialidad, disponible
        )
        self.veterinarios[self.siguiente_id_veterinario] = nuevo
        self.siguiente_id_veterinario += 1
        return nuevo

    def modificar_veterinario(self, id_veterinario, nombre, telefono, especialidad, disponible):
        vet = self.obtener_veterinario(id_veterinario)
        vet.set_nombre(nombre)
        vet.set_telefono(telefono)
        vet.set_especialidad(especialidad)
        vet.set_disponible(disponible)

    def eliminar_veterinario(self, id_veterinario):
        self.obtener_veterinario(id_veterinario)
        del self.veterinarios[id_veterinario]

    def mostrar_veterinarios(self):
        if len(self.veterinarios) == 0:
            print("No hay veterinarios registrados.")
        else:
            for vet in self.veterinarios.values():
                print(vet)

    # --- TURNOS ---
    def registrar_turno(self, id_cliente, id_mascota, id_veterinario, fecha, hora):
        cliente = self.obtener_cliente(id_cliente)
        mascota = cliente.buscar_mascota(id_mascota)
        if mascota is None:
            raise ValueError(f"El cliente {id_cliente} no tiene una mascota con ID {id_mascota}.")
        veterinario = self.obtener_veterinario(id_veterinario)

        nuevo_turno = Turno(
            self.siguiente_id_turno, cliente, mascota, veterinario, fecha, hora
        )
        self.turnos.append(nuevo_turno)
        self.siguiente_id_turno += 1
        return nuevo_turno

    def mostrar_turnos_por_veterinario(self, id_veterinario):
        vet = self.obtener_veterinario(id_veterinario)
        encontrados = []
        for turno in self.turnos:
            if turno.get_veterinario().get_id() == id_veterinario:
                encontrados.append(turno)

        print(f"\nTurnos del veterinario {vet.get_nombre()}:")
        if len(encontrados) == 0:
            print("No tiene turnos asignados.")
        else:
            for turno in encontrados:
                print(turno)

    def mostrar_turnos_por_mascota(self, id_mascota):
        encontrados = []
        for turno in self.turnos:
            if turno.get_mascota().get_id() == id_mascota:
                encontrados.append(turno)

        print(f"\nTurnos de la mascota ID {id_mascota}:")
        if len(encontrados) == 0:
            print("No hay turnos registrados para esa mascota.")
        else:
            for turno in encontrados:
                print(turno)

    # --- PRODUCTOS Y VENTAS ---
    def obtener_producto(self, id_producto):
        if id_producto not in self.productos:
            raise ValueError(f"No existe un producto con ID {id_producto}.")
        return self.productos[id_producto]

    def registrar_alimento(self, nombre, precio, stock, peso_kg):
        nuevo = Alimento(self.siguiente_id_producto, nombre, precio, stock, peso_kg)
        self.productos[self.siguiente_id_producto] = nuevo
        self.siguiente_id_producto += 1
        return nuevo

    def registrar_medicamento(self, nombre, precio, stock, dosis):
        nuevo = Medicamento(self.siguiente_id_producto, nombre, precio, stock, dosis)
        self.productos[self.siguiente_id_producto] = nuevo
        self.siguiente_id_producto += 1
        return nuevo

    def registrar_accesorio(self, nombre, precio, stock, material):
        nuevo = Accesorio(self.siguiente_id_producto, nombre, precio, stock, material)
        self.productos[self.siguiente_id_producto] = nuevo
        self.siguiente_id_producto += 1
        return nuevo

    def mostrar_productos(self):
        if len(self.productos) == 0:
            print("No hay productos registrados.")
        else:
            for producto in self.productos.values():
                print(producto)

    def registrar_venta(self, id_cliente, id_producto, cantidad):
        cliente = self.obtener_cliente(id_cliente)
        producto = self.obtener_producto(id_producto)
        nueva_venta = Venta(self.siguiente_id_venta, cliente, producto, cantidad)
        self.ventas.append(nueva_venta)
        self.siguiente_id_venta += 1
        return nueva_venta

    def mostrar_ventas_por_cliente(self):
        if len(self.ventas) == 0:
            print("No hay ventas registradas.")
            return

        for cliente in self.clientes.values():
            ventas_cliente = []
            total_cliente = 0.0
            for venta in self.ventas:
                if venta.get_cliente().get_id() == cliente.get_id():
                    ventas_cliente.append(venta)
                    total_cliente += venta.get_total()

            if len(ventas_cliente) > 0:
                print(f"\nCliente: {cliente.get_nombre()} (ID: {cliente.get_id()})")
                for venta in ventas_cliente:
                    print("  ", venta)
                print(f"   Total acumulado del cliente: ${total_cliente:.2f}")