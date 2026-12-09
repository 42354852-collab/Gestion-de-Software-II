# Sistema de Gestión de Facultad (TP 1 - B)

Sistema de consola desarrollado en Python aplicando Programación Orientada a Objetos, módulos y manejo de excepciones.

## Qué hace
- Registra estudiantes (nombre, apellido, matrícula y carrera) con identificador único automático.
- Registra cursos (nombre, código, profesor a cargo y capacidad máxima).
- Permite inscribir estudiantes solo si hay cupo disponible y darlos de baja actualizando la cantidad de inscriptos.
- Permite consultar el estado de los cursos (inscriptos y cupos libres) y de los estudiantes con sus cursos.
- Valida datos vacíos, matrículas/códigos duplicados, capacidades inválidas y falta de cupo mediante `ValueError`.

## Estructura de archivos
- `estudiante.py`: Clase `Estudiante`.
- `curso.py`: Clase `Curso`.
- `facultad.py`: Clase `Facultad`.
- `main.py`: Menú principal por consola.

## Cómo se ejecuta
Desde la carpeta raíz del repositorio, abrir una terminal y ejecutar:
1. `cd tp1_facultad`
2. `python main.py`