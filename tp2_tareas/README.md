# Gestor de Tareas con Menú Contextual (TP 2 - Tkinter)

Aplicación de escritorio desarrollada en Python con Tkinter, estructurada con Programación Orientada a Objetos, módulos y manejo de excepciones.

## Qué hace
- Presenta una ventana con tres pestañas: **Por hacer**, **En progreso** y **Completadas**.
- Permite agregar nuevas tareas a **Por hacer** desde un campo de texto y el botón **Agregar**.
- Incluye menú contextual (clic derecho) en cada lista:
  - En *Por hacer*: mover a *En progreso* o eliminar.
  - En *En progreso*: mover a *Completadas* o eliminar.
  - En *Completadas*: eliminar.
- Muestra cuadros de advertencia (`messagebox`) si se intenta agregar una tarea vacía o mover/eliminar sin seleccionar ninguna tarea.
- Actualiza las listas en pantalla automáticamente luego de cada acción.

## Estructura de archivos
- `gestor_tareas.py`: Clase `GestorTareas` (lógica de listas y validaciones con `ValueError`).
- `main.py`: Clase `AppTareas` (interfaz gráfica en Tkinter y captura de excepciones).

## Cómo se ejecuta
Desde la carpeta raíz del repositorio, abrir una terminal y ejecutar:
1. `cd tp2_tareas`
2. `python main.py`