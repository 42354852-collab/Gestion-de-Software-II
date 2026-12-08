class Producto:
    def __init__(self, id_producto, nombre, precio, stock):
        self.__id_producto = id_producto
        self.__nombre = ""
        self.__precio = 0.0
        self.__stock = 0

        self.set_nombre(nombre)
        self.set_precio(precio)
        self.set_stock(stock)

    # --- GETTERS ---
    def get_id(self):
        return self.__id_producto

    def get_nombre(self):
        return self.__nombre

    def get_precio(self):
        return self.__precio

    def get_stock(self):
        return self.__stock

    # --- SETTERS CON VALIDACIONES ---
    def set_nombre(self, nombre):
        if not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        self.__nombre = nombre.strip()

    def set_precio(self, precio):
        if precio <= 0:
            raise ValueError("El precio del producto debe ser mayor a 0.")
        self.__precio = precio

    def set_stock(self, stock):
        if stock < 0:
            raise ValueError("El stock no puede ser negativo.")
        self.__stock = stock

    def descontar_stock(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad a vender debe ser mayor a 0.")
        if cantidad > self.__stock:
            raise ValueError(
                f"Stock insuficiente para '{self.__nombre}'. Disponible: {self.__stock}."
            )
        self.__stock -= cantidad

    # --- MÉTODOS PARA POLIMORFISMO ---
    def obtener_categoria(self):
        return "Producto"

    def obtener_detalle(self):
        return "Sin detalle adicional"

    def __str__(self):
        return (
            f"[{self.obtener_categoria()} ID: {self.__id_producto}] {self.__nombre} "
            f"| Precio: ${self.__precio:.2f} | Stock: {self.__stock} "
            f"| {self.obtener_detalle()}"
        )


class Alimento(Producto):
    def __init__(self, id_producto, nombre, precio, stock, peso_kg):
        super().__init__(id_producto, nombre, precio, stock)
        self.__peso_kg = 0.0
        self.set_peso_kg(peso_kg)

    def get_peso_kg(self):
        return self.__peso_kg

    def set_peso_kg(self, peso_kg):
        if peso_kg <= 0:
            raise ValueError("El peso en kilos debe ser mayor a 0.")
        self.__peso_kg = peso_kg

    def obtener_categoria(self):
        return "Alimento"

    def obtener_detalle(self):
        return f"Peso: {self.__peso_kg} kg"


class Medicamento(Producto):
    def __init__(self, id_producto, nombre, precio, stock, dosis):
        super().__init__(id_producto, nombre, precio, stock)
        self.__dosis = ""
        self.set_dosis(dosis)

    def get_dosis(self):
        return self.__dosis

    def set_dosis(self, dosis):
        if not dosis.strip():
            raise ValueError("La dosis del medicamento no puede estar vacía.")
        self.__dosis = dosis.strip()

    def obtener_categoria(self):
        return "Medicamento"

    def obtener_detalle(self):
        return f"Dosis: {self.__dosis}"


class Accesorio(Producto):
    def __init__(self, id_producto, nombre, precio, stock, material):
        super().__init__(id_producto, nombre, precio, stock)
        self.__material = ""
        self.set_material(material)

    def get_material(self):
        return self.__material

    def set_material(self, material):
        if not material.strip():
            raise ValueError("El material del accesorio no puede estar vacío.")
        self.__material = material.strip()

    def obtener_categoria(self):
        return "Accesorio"

    def obtener_detalle(self):
        return f"Material: {self.__material}"