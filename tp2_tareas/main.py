import tkinter as tk
from tkinter import ttk, messagebox
from gestor_tareas import GestorTareas


class AppTareas:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Tareas - TP 2")
        self.root.geometry("460x380")

        # Objeto que guarda las listas y las reglas (lógica separada)
        self.gestor = GestorTareas()

        # --- PARTE SUPERIOR: Campo de texto y botón Agregar ---
        frame_superior = tk.Frame(self.root)
        frame_superior.pack(fill=tk.X, padx=10, pady=10)

        self.entrada_tarea = tk.Entry(frame_superior)
        self.entrada_tarea.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))

        boton_agregar = tk.Button(
            frame_superior, text="Agregar", command=self.agregar_tarea
        )
        boton_agregar.pack(side=tk.RIGHT)

        # --- PARTE CENTRAL: Ventana con tres pestañas ---
        self.pestanas = ttk.Notebook(self.root)
        self.pestanas.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        # Pestaña 1: Por hacer
        frame_por_hacer = tk.Frame(self.pestanas)
        self.pestanas.add(frame_por_hacer, text="Por hacer")
        self.lista_por_hacer = tk.Listbox(frame_por_hacer)
        self.lista_por_hacer.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Pestaña 2: En progreso
        frame_en_progreso = tk.Frame(self.pestanas)
        self.pestanas.add(frame_en_progreso, text="En progreso")
        self.lista_en_progreso = tk.Listbox(frame_en_progreso)
        self.lista_en_progreso.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Pestaña 3: Completadas
        frame_completadas = tk.Frame(self.pestanas)
        self.pestanas.add(frame_completadas, text="Completadas")
        self.lista_completadas = tk.Listbox(frame_completadas)
        self.lista_completadas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # --- MENÚS CONTEXTUALES (CLIC DERECHO) ---
        self.menu_por_hacer = tk.Menu(self.root, tearoff=0)
        self.menu_por_hacer.add_command(
            label="Mover a En progreso", command=self.mover_a_en_progreso
        )
        self.menu_por_hacer.add_command(
            label="Eliminar", command=self.eliminar_por_hacer
        )

        self.menu_en_progreso = tk.Menu(self.root, tearoff=0)
        self.menu_en_progreso.add_command(
            label="Mover a Completadas", command=self.mover_a_completadas
        )
        self.menu_en_progreso.add_command(
            label="Eliminar", command=self.eliminar_en_progreso
        )

        self.menu_completadas = tk.Menu(self.root, tearoff=0)
        self.menu_completadas.add_command(
            label="Eliminar", command=self.eliminar_completadas
        )

        # Vincular el clic derecho (<Button-3>) de cada lista con su menú
        self.lista_por_hacer.bind("<Button-3>", self.mostrar_menu_por_hacer)
        self.lista_en_progreso.bind("<Button-3>", self.mostrar_menu_en_progreso)
        self.lista_completadas.bind("<Button-3>", self.mostrar_menu_completadas)

    # --- FUNCIONES AUXILIARES ---
    def obtener_indice_seleccionado(self, listbox):
        seleccion = listbox.curselection()
        if len(seleccion) == 0:
            return -1
        return seleccion[0]

    def actualizar_listas(self):
        # Borra lo que muestran las 3 cajas visuales y las vuelve a llenar
        self.lista_por_hacer.delete(0, tk.END)
        for tarea in self.gestor.por_hacer:
            self.lista_por_hacer.insert(tk.END, tarea)

        self.lista_en_progreso.delete(0, tk.END)
        for tarea in self.gestor.en_progreso:
            self.lista_en_progreso.insert(tk.END, tarea)

        self.lista_completadas.delete(0, tk.END)
        for tarea in self.gestor.completadas:
            self.lista_completadas.insert(tk.END, tarea)

    # --- MOSTRAR MENÚS EN LA POSICIÓN DEL MOUSE ---
    def mostrar_menu_por_hacer(self, evento):
        self.menu_por_hacer.tk_popup(evento.x_root, evento.y_root)

    def mostrar_menu_en_progreso(self, evento):
        self.menu_en_progreso.tk_popup(evento.x_root, evento.y_root)

    def mostrar_menu_completadas(self, evento):
        self.menu_completadas.tk_popup(evento.x_root, evento.y_root)

    # --- ACCIONES CON MANEJO DE EXCEPCIONES ---
    def agregar_tarea(self):
        texto = self.entrada_tarea.get()
        try:
            self.gestor.agregar_tarea(texto)
            self.entrada_tarea.delete(0, tk.END)
            self.actualizar_listas()
        except ValueError as error:
            messagebox.showwarning("Advertencia", str(error))

    def mover_a_en_progreso(self):
        indice = self.obtener_indice_seleccionado(self.lista_por_hacer)
        try:
            self.gestor.mover_a_en_progreso(indice)
            self.actualizar_listas()
        except ValueError as error:
            messagebox.showwarning("Advertencia", str(error))

    def mover_a_completadas(self):
        indice = self.obtener_indice_seleccionado(self.lista_en_progreso)
        try:
            self.gestor.mover_a_completadas(indice)
            self.actualizar_listas()
        except ValueError as error:
            messagebox.showwarning("Advertencia", str(error))

    def eliminar_por_hacer(self):
        indice = self.obtener_indice_seleccionado(self.lista_por_hacer)
        try:
            self.gestor.eliminar_tarea("por_hacer", indice)
            self.actualizar_listas()
        except ValueError as error:
            messagebox.showwarning("Advertencia", str(error))

    def eliminar_en_progreso(self):
        indice = self.obtener_indice_seleccionado(self.lista_en_progreso)
        try:
            self.gestor.eliminar_tarea("en_progreso", indice)
            self.actualizar_listas()
        except ValueError as error:
            messagebox.showwarning("Advertencia", str(error))

    def eliminar_completadas(self):
        indice = self.obtener_indice_seleccionado(self.lista_completadas)
        try:
            self.gestor.eliminar_tarea("completadas", indice)
            self.actualizar_listas()
        except ValueError as error:
            messagebox.showwarning("Advertencia", str(error))


def main():
    root = tk.Tk()
    AppTareas(root)
    root.mainloop()


if __name__ == "__main__":
    main()