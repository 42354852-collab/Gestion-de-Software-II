# Sistema de Gestión de Veterinaria (TP 1 - C)

Sistema integrador de consola desarrollado en Python aplicando todos los conceptos de POO de la materia.

## Qué hace
- Alta, modificación y baja (CRUD) de clientes, mascotas y veterinarios.
- Gestión de turnos (cliente, mascota, veterinario, fecha y hora) con listado filtrado por veterinario o por mascota.
- Gestión de productos (alimentos, medicamentos y accesorios), registro de ventas con control de stock y listado de ventas con totales acumulados por cliente.

## Conceptos aplicados
- **Encapsulamiento:** atributos privados (`__`) con métodos *getters* y *setters*.
- **Herencia y Polimorfismo:** `Persona` -> `Cliente` y `Veterinario`; `Producto` -> `Alimento`, `Medicamento` y `Accesorio`.
- **Composición:** `Cliente` contiene sus objetos `Mascota`; `Turno` y `Venta` asocian los objetos correspondientes.
- **Estructuras y Excepciones:** uso de listas, diccionarios y validaciones con `ValueError` (ej. edad negativa, stock insuficiente, veterinario no disponible).

## Estructura de archivos
- `mascota.py`: Clase `Mascota`.
- `personas.py`: Clases `Persona`, `Cliente` y `Veterinario`.
- `productos.py`: Clases `Producto`, `Alimento`, `Medicamento` y `Accesorio`.
- `operaciones.py`: Clases `Turno` y `Venta`.
- `veterinaria.py`: Clase `Veterinaria` (coordinación general y CRUD).
- `main.py`: Menú principal y submenús por consola.

## Cómo se ejecuta
Desde la carpeta raíz del repositorio, abrir una terminal y ejecutar:
1. `cd tp1_veterinaria`
2. `python main.py`