class Turno:
    def __init__(self, id_turno, cliente, mascota, veterinario, fecha, hora):
        if not fecha.strip() or not hora.strip():
            raise ValueError("La fecha y la hora del turno no pueden estar vacías.")
        if not veterinario.get_disponible():
            raise ValueError(
                f"El veterinario {veterinario.get_nombre()} no está disponible actualmente."
            )
        if cliente.buscar_mascota(mascota.get_id()) is None:
            raise ValueError(
                f"La mascota '{mascota.get_nombre()}' no pertenece al cliente {cliente.get_nombre()}."
            )

        self.__id_turno = id_turno
        self.__cliente = cliente
        self.__mascota = mascota
        self.__veterinario = veterinario
        self.__fecha = fecha.strip()
        self.__hora = hora.strip()

    def get_id(self):
        return self.__id_turno

    def get_cliente(self):
        return self.__cliente

    def get_mascota(self):
        return self.__mascota

    def get_veterinario(self):
        return self.__veterinario

    def get_fecha(self):
        return self.__fecha

    def get_hora(self):
        return self.__hora

    def __str__(self):
        return (
            f"[Turno ID: {self.__id_turno}] {self.__fecha} {self.__hora} "
            f"| Cliente: {self.__cliente.get_nombre()} "
            f"| Mascota: {self.__mascota.get_nombre()} ({self.__mascota.get_especie()}) "
            f"| Veterinario: {self.__veterinario.get_nombre()} ({self.__veterinario.get_especialidad()})"
        )


class Venta:
    def __init__(self, id_venta, cliente, producto, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad a comprar debe ser mayor a 0.")

        producto.descontar_stock(cantidad)

        self.__id_venta = id_venta
        self.__cliente = cliente
        self.__producto = producto
        self.__cantidad = cantidad
        self.__total = producto.get_precio() * cantidad

    def get_id(self):
        return self.__id_venta

    def get_cliente(self):
        return self.__cliente

    def get_producto(self):
        return self.__producto

    def get_cantidad(self):
        return self.__cantidad

    def get_total(self):
        return self.__total

    def __str__(self):
        return (
            f"[Venta ID: {self.__id_venta}] Cliente: {self.__cliente.get_nombre()} "
            f"| Producto: {self.__producto.get_nombre()} ({self.__producto.obtener_categoria()}) "
            f"| Cantidad: {self.__cantidad} | Total: ${self.__total:.2f}"
        )