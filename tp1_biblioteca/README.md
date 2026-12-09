# Sistema de Gestión de Biblioteca (TP 1 - A)

Sistema de consola desarrollado en Python aplicando Programación Orientada a Objetos, módulos y manejo de excepciones.

## Qué hace
- Registra libros (título, autor, ISBN) con estado disponible o prestado.
- Registra miembros (nombre, DNI) y lleva el control de sus libros prestados.
- Permite prestar libros solo si están disponibles y devolver libros prestados.
- Muestra el estado de todos los libros (y a quién están prestados) y de todos los miembros.
- Valida datos vacíos, ISBN/DNI duplicados y operaciones inválidas mediante `ValueError`.

## Estructura de archivos
- `libro.py`: Clase `Libro`.
- `miembro.py`: Clase `Miembro`.
- `biblioteca.py`: Clase `Biblioteca` (gestión de colecciones y operaciones).
- `main.py`: Menú principal por consola.

## Cómo se ejecuta
Desde la carpeta raíz del repositorio, abrir una terminal y ejecutar:
1. `cd tp1_biblioteca`
2. `python main.py`