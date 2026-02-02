import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from datetime import datetime
from tkinter import ttk



# =====================================================
# FUNCIÓN PARA CENTRAR VENTANAS
# =====================================================
def centrar_ventana(ventana, ancho, alto):
    ventana.update_idletasks() #Asegura de que la ventana sabe cuanto mide la pantalla y ella misma (si quito esa línea a veces de error)
    x = (ventana.winfo_screenwidth() // 2) - (ancho // 2) # Obtenemos el ancho real de la pantalla
    y = (ventana.winfo_screenheight() // 2) - (alto // 2) # vertical
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}") # Define el tamaño fijo de la ventana ancho x alto
    # Con esto conseguimos que la pantalla siempre este centrada sin importar la resolución


# =====================================================
# FUNCIÓN PARA OBTENER ID SECUENCIAL AUTOMÁTICO
# =====================================================
def obtener_siguiente_id(nombre_archivo):
    """
    Devuelve el siguiente ID secuencial leyendo el archivo.
    Si el archivo no existe o está vacío, devuelve 1.
    """

    try:
        archivo = open(nombre_archivo, "r", encoding="utf-8")

        ids = [] #Nos guardamos todos los ids que hay.

        #leemos el archivo línea por línea.
        for linea in archivo:
            if linea.strip() != "":
                partes = linea.split(";") # Dividimos en partes
                id_actual = int(partes[0])
                ids.append(id_actual) # Guardamos el id

        archivo.close() #Cerramos el archivo

        if len(ids) == 0:
            return 1
        else:
            return max(ids) + 1

    except FileNotFoundError:
        return 1
# =====================================================
# CLASE MATERIAL
# =====================================================
class Material:
    def __init__(self, id_material, nombre, precio, stock):
        self.id_material = int(id_material)
        self.nombre = nombre
        self.precio = float(precio)
        self.stock = int(stock)

    def a_texto(self):
        return f"{self.id_material};{self.nombre};{self.precio};{self.stock}"


# =====================================================
# FUNCIONES DE ARCHIVO
# =====================================================
def guardar_material_archivo(material):
    with open("material.txt", "a", encoding="utf-8") as archivo:
        archivo.write(material.a_texto() + "\n")


def leer_materiales_archivo():
    materiales = [] # Guardamos los materiales del archivo en la lista de materiales
    try:
        with open("material.txt", "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(";") # Los datos se cogen separados y sin saltos de línea.
                materiales.append(Material(*datos)) # Lo añadimos a nuestra lista.
    except FileNotFoundError:
        pass
    return materiales


def eliminar_material_archivo(id_material):
    materiales = leer_materiales_archivo() # Cargamos los materiales en el archivo
    # Como lo abrimos como W lo que hacemos es borrar el contenido anterior, de esta manera tenemos un nuevo archivo donde vamos a volvar el nuevo contenido.
    with open("material.txt", "w", encoding="utf-8") as archivo:
        for m in materiales:
            # Escribo aquellos que no son el que quiero eliminar.
            if m.id_material != id_material:
                archivo.write(m.a_texto() + "\n")


# =====================================================
# VENTANA MATERIAL
# =====================================================
def ventana_material(raiz): # Función que se encarga de crear la ventana de gestión de material.
    #Creamos una ventana secundaria, topLevel = ventana hija de raiz.
    ventana = tk.Toplevel(raiz) # raiz es la ventana principal(menú).

    ventana.title("Gestión de Material") # titulo de la ventana.
    centrar_ventana(ventana, 700, 450)
    # Impedimos modificaciones de ancho y del alto para el usuario
    ventana.resizable(False, False)

    # Fondo
    # Abrimos una imagen desde el disco y la redimesionamos al tamaño de la pantalla.
    img = Image.open("Patrón dental suave y profesional.png").resize((700, 450))
    fondo = ImageTk.PhotoImage(img) # Convertimos la imagen en un formato Tkinter puede usar.
    ventana.fondo = fondo # Si no ponemos esta línea la imagen desaparece (ANDA QUE NO DIO RUIDO ESTO)

    # Definimos la "Base" gráfica. aqui podemos poner imagenes,texto,formas,botones...
    canvas = tk.Canvas(ventana, width=700, height=450, highlightthickness=0)
    canvas.pack(fill="both", expand=True) # Hacemos que canvas ocupe toda la pantalla.
    canvas.create_image(0, 0, image=fondo, anchor="nw") #Dibuja la imagen de fondo

    #Marco es el Frame = el contenerdor de los campos, que lo tenemos con fondo rosado.
    marco = tk.Frame(ventana, bg="#f8eaea")
    marco.place(relx=0.5, rely=0.5, anchor="center") # Colocamos el marco en el centro

    # ---------- CAMPO ID (SOLO LECTURA) ----------
    tk.Label(marco, text="ID", bg="#f8eaea").grid(row=0, column=0, pady=5)
    entrada_id = tk.Entry(marco, state="readonly")
    entrada_id.grid(row=0, column=1)

    # Cargar ID automático
    entrada_id.config(state="normal")
    entrada_id.insert(0, obtener_siguiente_id("material.txt"))
    entrada_id.config(state="readonly")

    # ---------- CAMPOS RESTANTES ----------
    etiquetas = ["Nombre", "Precio", "Stock"]
    entradas = []
    # for que nos permite recorrer una lista y, al mismo tiempo, saber en que pos estamos. i es la posición y text es valor de la lista.
    for i, texto in enumerate(etiquetas, start=1):
        tk.Label(marco, text=texto, bg="#f8eaea").grid(row=i, column=0, pady=5) #Creamos una etiqueta por fila.
        e = tk.Entry(marco) # Con su campo de texto correspondiente
        e.grid(row=i, column=1) #Colocamos el campo al lado del label
        entradas.append(e) # Guardamos el campo en la lista.

    """
    Es lo mismo que el bucle de arriba pero este es más sencillo, quiero usar el enumerate para probarlo.
    fila = 1

    for texto in etiquetas:
        tk.Label(marco, text=texto).grid(row=fila, column=0)
        tk.Entry(marco).grid(row=fila, column=1)
        fila += 1
        
    """



    lista = tk.Listbox(marco, width=45) # Creamos una lista vertical.
    lista.grid(row=0, column=2, rowspan=7, padx=20) #Se coloca a la derecha.

    def mostrar():
        # limpiamos el listbox para que no hayan repetidos
        lista.delete(0, tk.END)
        # Recorre todos los materiales guardardos en el archivo.
        for m in leer_materiales_archivo():
            # Muestra cada material en la lista
            lista.insert(tk.END, f"{m.id_material} | {m.nombre} | {m.precio}€ | {m.stock}")


    def agregar():
        # Validación de campos
        if any(e.get().strip() == "" for e in entradas):
            messagebox.showerror("Error", "Debes rellenar todos los campos", parent=ventana)
            return

        material = Material(
            entrada_id.get(),
            entradas[0].get(),
            entradas[1].get(),
            entradas[2].get()
        )

        guardar_material_archivo(material)
        mostrar()

        # Generar nuevo ID automáticamente
        entrada_id.config(state="normal")
        entrada_id.delete(0, tk.END)
        entrada_id.insert(0, obtener_siguiente_id("material.txt"))
        entrada_id.config(state="readonly")

        for e in entradas:
            e.delete(0, tk.END)

    def eliminar():
        if not lista.curselection():
            return
        id_material = int(lista.get(lista.curselection()).split("|")[0])
        eliminar_material_archivo(id_material)
        mostrar()

    def cerrar():
        ventana.destroy()
        raiz.deiconify()

    # Botones
    tk.Button(marco, text="Agregar", width=15, command=agregar).grid(row=5, column=0)
    tk.Button(marco, text="Mostrar", width=15, command=mostrar).grid(row=5, column=1)
    tk.Button(marco, text="Eliminar", width=15, command=eliminar).grid(row=6, column=1)
    tk.Button(marco, text="Cerrar", width=15, command=cerrar).grid(row=6, column=0)


# =====================================================
# COMIENZO DE CLIENTE
# =====================================================
class Cliente:
    def __init__(self, id_cliente, nombre, apellidos, telefono, email):
        self.id_cliente = int(id_cliente)
        self.nombre = nombre
        self.apellidos = apellidos
        self.telefono = telefono
        self.email = email

    def a_texto(self):
        return f"{self.id_cliente};{self.nombre};{self.apellidos};{self.telefono};{self.email}"


# =====================================================
# FUNCIONES DE CLIENTE
# =====================================================
def guardar_cliente_archivo(cliente):
    with open("clientes.txt", "a", encoding="utf-8") as archivo:
        archivo.write(cliente.a_texto() + "\n")


def leer_clientes_archivo():
    clientes = []
    try:
        with open("clientes.txt", "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(";")
                clientes.append(Cliente(*datos))
    except FileNotFoundError:
        pass
    return clientes


def eliminar_cliente_archivo(id_cliente):
    clientes = leer_clientes_archivo()
    with open("clientes.txt", "w", encoding="utf-8") as archivo:
        for c in clientes:
            if c.id_cliente != id_cliente:
                archivo.write(c.a_texto() + "\n")



# =====================================================
# FUNCIONES VENTANA CLINETE GRAFICA
# =====================================================
def ventana_clientes(raiz):
    ventana = tk.Toplevel(raiz)
    ventana.title("Gestión de Clientes")
    centrar_ventana(ventana, 750, 450)
    ventana.resizable(False, False)

    # Fondo
    img = Image.open("Patrón dental suave y profesional.png").resize((750, 450))
    fondo = ImageTk.PhotoImage(img)
    ventana.fondo = fondo

    canvas = tk.Canvas(ventana, width=750, height=450, highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    canvas.create_image(0, 0, image=fondo, anchor="nw")

    marco = tk.Frame(ventana, bg="#f8eaea")
    marco.place(relx=0.5, rely=0.5, anchor="center")

    # ---------- ID AUTOMÁTICO ----------
    tk.Label(marco, text="ID", bg="#f8eaea").grid(row=0, column=0)
    entrada_id = tk.Entry(marco, state="readonly")
    entrada_id.grid(row=0, column=1)

    entrada_id.config(state="normal")
    entrada_id.insert(0, obtener_siguiente_id("clientes.txt"))
    entrada_id.config(state="readonly")

    etiquetas = ["Nombre", "Apellidos", "Teléfono", "Email"]
    entradas = []

    fila = 1
    for texto in etiquetas:
        tk.Label(marco, text=texto, bg="#f8eaea").grid(row=fila, column=0)
        e = tk.Entry(marco, width=25)
        e.grid(row=fila, column=1)
        entradas.append(e)
        fila += 1

    lista = tk.Listbox(marco, width=45)
    lista.grid(row=0, column=2, rowspan=7, padx=20)

    # Funciones
    def mostrar():
        lista.delete(0, tk.END)
        for c in leer_clientes_archivo():
            lista.insert(
                tk.END,
                f"{c.id_cliente} | {c.nombre} {c.apellidos} | {c.telefono} | {c.email}"
            )

    def agregar():
        for e in entradas:
            if e.get().strip() == "":
                messagebox.showerror("Error", "Debes rellenar todos los campos", parent=ventana)
                return

        cliente = Cliente(
            entrada_id.get(),
            entradas[0].get(),
            entradas[1].get(),
            entradas[2].get(),
            entradas[3].get()
        )

        guardar_cliente_archivo(cliente)
        entrada_id.config(state="normal")
        entrada_id.delete(0, tk.END)
        entrada_id.insert(0, obtener_siguiente_id("clientes.txt"))
        entrada_id.config(state="readonly")
        mostrar()

        for e in entradas:
            e.delete(0, tk.END)

    def eliminar():
        if not lista.curselection():
            return
        texto = lista.get(lista.curselection())
        id_cliente = int(texto.split("|")[0])
        eliminar_cliente_archivo(id_cliente)
        mostrar()

    def cerrar():
        ventana.destroy()
        raiz.deiconify()

    # Botones
    tk.Button(marco, text="Agregar", width=15, command=agregar).grid(row=5, column=0)
    tk.Button(marco, text="Mostrar", width=15, command=mostrar).grid(row=5, column=1)
    tk.Button(marco, text="Eliminar", width=15, command=eliminar).grid(row=6, column=1)
    tk.Button(marco, text="Cerrar", width=15, command=cerrar).grid(row=6, column=0)


# =====================================================
# COMIENZO DE DENTISTA
# =====================================================
class Dentista:
    def __init__(self, id_dentista, nombre, apellidos, especialidad, activo):
        # Identificador único del dentista
        self.id_dentista = int(id_dentista)

        # Nombre del dentista
        self.nombre = nombre

        # Apellidos del dentista
        self.apellidos = apellidos

        # Especialidad (general, ortodoncia, etc.)
        self.especialidad = especialidad

        # Indica si el dentista está activo (True / False)
        self.activo = activo

    def a_texto(self):
        # Convierte el dentista a texto para guardarlo en el archivo
        return f"{self.id_dentista};{self.nombre};{self.apellidos};{self.especialidad};{self.activo}"

# =====================================================
# FUNCIONES DE DENTISTA
# =====================================================
def guardar_dentista_archivo(dentista):
    # Guarda un dentista en el archivo dentistas.txt
    with open("dentistas.txt", "a", encoding="utf-8") as archivo:
        archivo.write(dentista.a_texto() + "\n")


def leer_dentistas_archivo():
    # Lee todos los dentistas del archivo y los devuelve en una lista
    dentistas = []
    try:
        with open("dentistas.txt", "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(";")

                # Convertimos el texto "True/False" a booleano
                activo = datos[4] == "True"

                dentistas.append(
                    Dentista(datos[0], datos[1], datos[2], datos[3], activo)
                )
    except FileNotFoundError:
        pass

    return dentistas


def eliminar_dentista_archivo(id_dentista):
    # Elimina un dentista usando su ID
    dentistas = leer_dentistas_archivo()
    with open("dentistas.txt", "w", encoding="utf-8") as archivo:
        for d in dentistas:
            if d.id_dentista != id_dentista:
                archivo.write(d.a_texto() + "\n")
# =====================================================
# FUNCIONES VENTANA DENTISTA
# =====================================================
def ventana_dentistas(raiz):
    # Crea una ventana secundaria (Toplevel) sobre el menú principal
    ventana = tk.Toplevel(raiz)
    ventana.title("Gestión de Dentistas")
    centrar_ventana(ventana, 750, 450)
    ventana.resizable(False, False)

    # ---------- FONDO ----------
    # Carga la imagen de fondo y la coloca en un Canvas
    img = Image.open("Patrón dental suave y profesional.png").resize((750, 450))
    fondo = ImageTk.PhotoImage(img)
    ventana.fondo = fondo  # IMPORTANTE: guardar referencia para que no desaparezca

    canvas = tk.Canvas(ventana, width=750, height=450, highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    canvas.create_image(0, 0, image=fondo, anchor="nw")

    # ---------- CONTENEDOR ----------
    # Frame central donde estarán los campos y botones
    marco = tk.Frame(ventana, bg="#f8eaea", bd=0)
    marco.place(relx=0.5, rely=0.5, anchor="center")

    # ---------- ID AUTOMÁTICO ----------
    # El ID NO se escribe a mano, se genera solo leyendo el archivo
    tk.Label(marco, text="ID", bg="#f8eaea").grid(row=0, column=0, padx=10, pady=5)

    entrada_id = tk.Entry(marco, state="readonly")
    entrada_id.grid(row=0, column=1)

    # Se calcula el siguiente ID disponible y se muestra
    entrada_id.config(state="normal")
    entrada_id.insert(0, obtener_siguiente_id("dentistas.txt"))
    entrada_id.config(state="readonly")

    # ---------- CAMPOS DE TEXTO ----------
    # Campo Nombre
    tk.Label(marco, text="Nombre", bg="#f8eaea").grid(row=1, column=0, padx=10, pady=5)
    entrada_nombre = tk.Entry(marco)
    entrada_nombre.grid(row=1, column=1)

    # Campo Apellidos
    tk.Label(marco, text="Apellidos", bg="#f8eaea").grid(row=2, column=0, padx=10, pady=5)
    entrada_apellidos = tk.Entry(marco)
    entrada_apellidos.grid(row=2, column=1)

    # ---------- COMBOBOX DE ESPECIALIDAD ----------
    # Lista cerrada de especialidades posibles
    tk.Label(marco, text="Especialidad", bg="#f8eaea").grid(row=3, column=0, padx=10, pady=5)

    especialidades = [
        "General",
        "Ortodoncia",
        "Endodoncia",
        "Cirugía",
        "Implantes"
    ]

    combo_especialidad = ttk.Combobox(
        marco,
        values=especialidades,
        state="readonly"
    )
    combo_especialidad.grid(row=3, column=1)
    combo_especialidad.current(0)  # Selecciona la primera por defecto

    # ---------- CHECKBOX ACTIVO ----------
    # Indica si el dentista está activo o no
    activo_var = tk.BooleanVar()
    activo_var.set(True)  # Por defecto activo

    check_activo = tk.Checkbutton(
        marco,
        text="Dentista activo",
        variable=activo_var,
        bg="#f8eaea"
    )
    check_activo.grid(row=4, column=1, sticky="w")

    # ---------- LISTA ----------
    # Muestra los dentistas guardados
    lista = tk.Listbox(marco, width=45)
    lista.grid(row=0, column=2, rowspan=7, padx=20)

    # ---------- FUNCIONES ----------
    def mostrar():
        # Limpia la lista y vuelve a cargar todos los dentistas
        lista.delete(0, tk.END)
        for d in leer_dentistas_archivo():
            estado = "Activo" if d.activo else "Inactivo"
            lista.insert(
                tk.END,
                f"{d.id_dentista} | {d.nombre} {d.apellidos} | {d.especialidad} | {estado}"
            )

    def agregar():
        # Comprueba que los campos obligatorios estén rellenos
        if entrada_nombre.get().strip() == "" or entrada_apellidos.get().strip() == "":
            messagebox.showerror("Error", "Debes rellenar todos los campos", parent=ventana)
            return

        # Crea el objeto Dentista con ID automático
        dentista = Dentista(
            entrada_id.get(),
            entrada_nombre.get(),
            entrada_apellidos.get(),
            combo_especialidad.get(),
            activo_var.get()
        )

        # Guarda el dentista en el archivo
        guardar_dentista_archivo(dentista)
        mostrar()

        # Genera el siguiente ID automáticamente
        entrada_id.config(state="normal")
        entrada_id.delete(0, tk.END)
        entrada_id.insert(0, obtener_siguiente_id("dentistas.txt"))
        entrada_id.config(state="readonly")

        # Limpia los campos
        entrada_nombre.delete(0, tk.END)
        entrada_apellidos.delete(0, tk.END)
        combo_especialidad.current(0)
        activo_var.set(True)

    def eliminar():
        # Elimina el dentista seleccionado en la lista
        if not lista.curselection():
            return

        texto = lista.get(lista.curselection())
        id_dentista = int(texto.split("|")[0])
        eliminar_dentista_archivo(id_dentista)
        mostrar()

    def cerrar():
        # Cierra la ventana y vuelve al menú principal
        ventana.destroy()
        raiz.deiconify()

    # ---------- BOTONES ----------
    tk.Button(marco, text="Agregar", width=15, command=agregar).grid(row=5, column=0)
    tk.Button(marco, text="Mostrar", width=15, command=mostrar).grid(row=5, column=1)
    tk.Button(marco, text="Eliminar", width=15, command=eliminar).grid(row=6, column=1)
    tk.Button(marco, text="Cerrar", width=15, command=cerrar).grid(row=6, column=0)


# =====================================================
# COMIENZO DE CITAS
# =====================================================
class Cita:
    def __init__(self, id_cita, id_cliente, id_dentista, fecha, hora, motivo, estado):
        # Identificador único de la cita
        self.id_cita = int(id_cita)

        # ID del cliente que tiene la cita
        self.id_cliente = int(id_cliente)

        # ID del dentista que atiende la cita
        self.id_dentista = int(id_dentista)

        # Fecha de la cita (dd/mm/yyyy)
        self.fecha = fecha

        # Hora de la cita (hh:mm)
        self.hora = hora

        # Motivo de la cita
        self.motivo = motivo

        # Estado de la cita (Pendiente, Realizada, Cancelada)
        self.estado = estado

    def a_texto(self):
        # Convierte la cita a texto para guardarla en el archivo
        return f"{self.id_cita};{self.id_cliente};{self.id_dentista};{self.fecha};{self.hora};{self.motivo};{self.estado}"


# =====================================================
# FUNCIONES DE CITAS
# =====================================================

def guardar_cita_archivo(cita):
    # Guarda una cita en el archivo citas.txt
    with open("citas.txt", "a", encoding="utf-8") as archivo:
        archivo.write(cita.a_texto() + "\n")


def leer_citas_archivo():
    # Lee todas las citas del archivo
    citas = []
    try:
        with open("citas.txt", "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(";")
                citas.append(Cita(*datos))
    except FileNotFoundError:
        pass
    return citas


def eliminar_cita_archivo(id_cita):
    # Elimina una cita usando su ID
    citas = leer_citas_archivo()
    with open("citas.txt", "w", encoding="utf-8") as archivo:
        for c in citas:
            if c.id_cita != id_cita:
                archivo.write(c.a_texto() + "\n")

# =====================================================
# FUNCIONES VENTANA CITAS GRAFICA
# =====================================================
def ventana_citas(raiz):
    # Crea la ventana secundaria de citas
    ventana = tk.Toplevel(raiz)
    ventana.title("Gestión de Citas")
    centrar_ventana(ventana, 800, 500)
    ventana.resizable(False, False)

    # ---------- FONDO ----------
    img = Image.open("Patrón dental suave y profesional.png").resize((800, 500))
    fondo = ImageTk.PhotoImage(img)
    ventana.fondo = fondo  # Mantener referencia

    canvas = tk.Canvas(ventana, width=800, height=500, highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    canvas.create_image(0, 0, image=fondo, anchor="nw")

    # ---------- CONTENEDOR ----------
    marco = tk.Frame(ventana, bg="#f8eaea", bd=0)
    marco.place(relx=0.5, rely=0.5, anchor="center")

    # ---------- ID CITA (AUTOMÁTICO) ----------
    tk.Label(marco, text="ID Cita", bg="#f8eaea").grid(row=0, column=0, padx=10, pady=5)

    entrada_id = tk.Entry(marco, state="readonly")
    entrada_id.grid(row=0, column=1)

    # Se genera el siguiente ID leyendo el archivo citas.txt
    entrada_id.config(state="normal")
    entrada_id.insert(0, obtener_siguiente_id("citas.txt"))
    entrada_id.config(state="readonly")

    # ---------- CLIENTE ----------
    tk.Label(marco, text="Cliente", bg="#f8eaea").grid(row=1, column=0, padx=10, pady=5)

    clientes = leer_clientes_archivo()
    combo_clientes = ttk.Combobox(
        marco,
        values=[f"{c.id_cliente} - {c.nombre} {c.apellidos}" for c in clientes],
        state="readonly"
    )
    combo_clientes.grid(row=1, column=1)

    # ---------- DENTISTA ----------
    tk.Label(marco, text="Dentista", bg="#f8eaea").grid(row=2, column=0, padx=10, pady=5)

    dentistas = leer_dentistas_archivo()
    combo_dentistas = ttk.Combobox(
        marco,
        values=[f"{d.id_dentista} - {d.nombre} {d.apellidos}" for d in dentistas],
        state="readonly"
    )
    combo_dentistas.grid(row=2, column=1)

    # ---------- FECHA ----------
    tk.Label(marco, text="Fecha (dd/mm/yyyy)", bg="#f8eaea").grid(row=3, column=0, padx=10, pady=5)
    entrada_fecha = tk.Entry(marco)
    entrada_fecha.grid(row=3, column=1)

    # ---------- HORA ----------
    tk.Label(marco, text="Hora (hh:mm)", bg="#f8eaea").grid(row=4, column=0, padx=10, pady=5)
    entrada_hora = tk.Entry(marco)
    entrada_hora.grid(row=4, column=1)

    # ---------- MOTIVO ----------
    tk.Label(marco, text="Motivo", bg="#f8eaea").grid(row=5, column=0, padx=10, pady=5)
    entrada_motivo = tk.Entry(marco)
    entrada_motivo.grid(row=5, column=1)

    # ---------- ESTADO ----------
    tk.Label(marco, text="Estado", bg="#f8eaea").grid(row=6, column=0, padx=10, pady=5)

    combo_estado = ttk.Combobox(
        marco,
        values=["Pendiente", "Realizada", "Cancelada"],
        state="readonly"
    )
    combo_estado.grid(row=6, column=1)
    combo_estado.current(0)

    # ---------- LISTA DE CITAS ----------
    lista = tk.Listbox(marco, width=60)
    lista.grid(row=0, column=2, rowspan=9, padx=20)

    # ---------- FUNCIONES ----------
    def mostrar():
        # Muestra todas las citas guardadas
        lista.delete(0, tk.END)
        for c in leer_citas_archivo():
            lista.insert(
                tk.END,
                f"{c.id_cita} | Cliente {c.id_cliente} | Dentista {c.id_dentista} | {c.fecha} {c.hora} | {c.estado}"
            )

    def agregar():
        # Comprueba que no haya campos vacíos
        if (
            not combo_clientes.get() or
            not combo_dentistas.get() or
            entrada_fecha.get().strip() == "" or
            entrada_hora.get().strip() == "" or
            entrada_motivo.get().strip() == ""
        ):
            messagebox.showerror("Error", "Debes rellenar todos los campos", parent=ventana)
            return

        # Comprueba que la fecha y hora tengan formato correcto
        try:
            fecha_hora_cita = datetime.strptime(
                f"{entrada_fecha.get()} {entrada_hora.get()}",
                "%d/%m/%Y %H:%M"
            )
        except ValueError:
            messagebox.showerror("Error", "Formato de fecha u hora incorrecto", parent=ventana)
            return

        # No se permiten citas en el pasado
        if fecha_hora_cita < datetime.now():
            messagebox.showerror("Error", "No se permiten citas en el pasado", parent=ventana)
            return

        # Obtener los IDs del cliente y dentista seleccionados
        id_cliente = combo_clientes.get().split("-")[0].strip()
        id_dentista = combo_dentistas.get().split("-")[0].strip()

        # Crear la cita con ID automático
        cita = Cita(
            entrada_id.get(),
            id_cliente,
            id_dentista,
            entrada_fecha.get(),
            entrada_hora.get(),
            entrada_motivo.get(),
            combo_estado.get()
        )

        # Guardar y actualizar lista
        guardar_cita_archivo(cita)
        mostrar()

        # Generar nuevo ID automático
        entrada_id.config(state="normal")
        entrada_id.delete(0, tk.END)
        entrada_id.insert(0, obtener_siguiente_id("citas.txt"))
        entrada_id.config(state="readonly")

        # Limpiar campos
        entrada_fecha.delete(0, tk.END)
        entrada_hora.delete(0, tk.END)
        entrada_motivo.delete(0, tk.END)
        combo_estado.current(0)

    def eliminar():
        # Elimina la cita seleccionada
        if not lista.curselection():
            return
        texto = lista.get(lista.curselection())
        id_cita = int(texto.split("|")[0])
        eliminar_cita_archivo(id_cita)
        mostrar()

    def actualizar_estado():
        # Comprueba que haya una cita seleccionada en la lista
        if not lista.curselection():
            messagebox.showerror("Error", "Selecciona una cita", parent=ventana)
            return

        # Obtiene el texto completo de la cita seleccionada
        texto = lista.get(lista.curselection()[0])

        # Extrae el ID de la cita (parte antes del primer |)
        # strip() elimina espacios para evitar errores
        id_cita = int(texto.split("|")[0].strip())

        # Lee todas las citas del archivo
        citas = leer_citas_archivo()

        # Reescribe el archivo actualizando solo la cita seleccionada
        with open("citas.txt", "w", encoding="utf-8") as archivo:
            for c in citas:
                if c.id_cita == id_cita:
                    # Cambia el estado por el seleccionado en el combobox
                    c.estado = combo_estado.get()
                archivo.write(c.a_texto() + "\n")

        # Refresca la lista visual
        mostrar()

    def cargar_estado(event):
        # Si no hay nada seleccionado, no hacemos nada
        if not lista.curselection():
            return

        # Obtenemos la línea seleccionada de la lista
        texto = lista.get(lista.curselection()[0])

        # El estado es el último campo después del |
        estado = texto.split("|")[-1].strip()
        combo_estado.set(estado)

    # Cuando el usuario selecciona una cita de la lista,
    # se carga automáticamente su estado en el combobox
    lista.bind("<<ListboxSelect>>", cargar_estado)

    def cerrar():
        ventana.destroy()
        raiz.deiconify()

    # ---------- BOTONES ----------
    tk.Button(marco, text="Agregar", width=15, command=agregar).grid(row=7, column=0)
    tk.Button(marco, text="Mostrar", width=15, command=mostrar).grid(row=7, column=1)
    tk.Button(marco, text="Eliminar", width=15, command=eliminar).grid(row=8, column=1)
    tk.Button(marco, text="Cambiar estado", width=15, command=actualizar_estado).grid(row=9, column=1)
    tk.Button(marco, text="Cerrar", width=15, command=cerrar).grid(row=8, column=0)




# =====================================================
# COMIENZO DE FACTURAS
# =====================================================
class Factura:
    def __init__(self, id_factura, id_cita, id_cliente, fecha, concepto, importe, pagada):
        self.id_factura = int(id_factura)
        self.id_cita = int(id_cita)
        self.id_cliente = int(id_cliente)
        self.fecha = fecha
        self.concepto = concepto
        self.importe = float(importe)
        self.pagada = pagada  # True / False

    def a_texto(self):
        return f"{self.id_factura};{self.id_cita};{self.id_cliente};{self.fecha};{self.concepto};{self.importe};{self.pagada}"


# =====================================================
# FUNCIONES DE ARCHIVO FACTURAS
# =====================================================
def guardar_factura_archivo(factura):
    with open("facturas.txt", "a", encoding="utf-8") as archivo:
        archivo.write(factura.a_texto() + "\n")


def leer_facturas_archivo():
    facturas = []
    try:
        with open("facturas.txt", "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(";")
                facturas.append(Factura(*datos))
    except FileNotFoundError:
        pass
    return facturas


def eliminar_factura_archivo(id_factura):
    facturas = leer_facturas_archivo()
    with open("facturas.txt", "w", encoding="utf-8") as archivo:
        for f in facturas:
            if f.id_factura != id_factura:
                archivo.write(f.a_texto() + "\n")


def obtener_citas_facturables():
    """
    Devuelve las citas que pueden facturarse:
    - Pendiente
    - Realizada
    (excluye Cancelada)
    """
    citas_validas = []
    for c in leer_citas_archivo():
        if c.estado != "Cancelada":
            citas_validas.append(c)
    return citas_validas

# =====================================================
# VENTANA FACTURAS
# =====================================================
def ventana_facturas(raiz):
    ventana = tk.Toplevel(raiz)
    ventana.title("Gestión de Facturas")
    centrar_ventana(ventana, 800, 500)
    ventana.resizable(False, False)

    # Fondo
    img = Image.open("Patrón dental suave y profesional.png").resize((800, 500))
    fondo = ImageTk.PhotoImage(img)
    ventana.fondo = fondo

    canvas = tk.Canvas(ventana, width=800, height=500, highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    canvas.create_image(0, 0, image=fondo, anchor="nw")

    marco = tk.Frame(ventana, bg="#f8eaea")
    marco.place(relx=0.5, rely=0.5, anchor="center")

    # ---------- ID FACTURA (AUTOMÁTICO) ----------
    tk.Label(marco, text="ID Factura", bg="#f8eaea").grid(row=0, column=0, pady=5)
    entrada_id = tk.Entry(marco, state="readonly")
    entrada_id.grid(row=0, column=1)

    entrada_id.config(state="normal")
    entrada_id.insert(0, obtener_siguiente_id("facturas.txt"))
    entrada_id.config(state="readonly")

    # ---------- CITA (SOLO REALIZADAS) ----------
    tk.Label(marco, text="Cita", bg="#f8eaea").grid(row=1, column=0, pady=5)

    citas_realizadas = obtener_citas_facturables()
    combo_citas = ttk.Combobox(
        marco,
        values=[f"{c.id_cita} - Cliente {c.id_cliente}" for c in citas_realizadas],
        state="readonly",
        width=30
    )
    combo_citas.grid(row=1, column=1)

    # ---------- CONCEPTO ----------
    tk.Label(marco, text="Concepto", bg="#f8eaea").grid(row=2, column=0, pady=5)
    entrada_concepto = tk.Entry(marco, width=30)
    entrada_concepto.grid(row=2, column=1)

    # ---------- IMPORTE ----------
    tk.Label(marco, text="Importe (€)", bg="#f8eaea").grid(row=3, column=0, pady=5)
    entrada_importe = tk.Entry(marco)
    entrada_importe.grid(row=3, column=1)

    # ---------- PAGADA ----------
    pagada_var = tk.BooleanVar()
    check_pagada = tk.Checkbutton(
        marco,
        text="Factura pagada",
        variable=pagada_var,
        bg="#f8eaea"
    )
    check_pagada.grid(row=4, column=1, sticky="w")

    # ---------- LISTA ----------
    lista = tk.Listbox(marco, width=60)
    lista.grid(row=0, column=2, rowspan=8, padx=20)

    # ---------- FUNCIONES ----------
    def mostrar():
        lista.delete(0, tk.END)
        for f in leer_facturas_archivo():
            estado = "Pagada" if f.pagada else "Pendiente"
            lista.insert(
                tk.END,
                f"{f.id_factura} | Cita {f.id_cita} | Cliente {f.id_cliente} | {f.importe} € | {estado}"
            )

    def agregar():
        if combo_citas.get() == "" or entrada_concepto.get().strip() == "" or entrada_importe.get().strip() == "":
            messagebox.showerror("Error", "Debes rellenar todos los campos", parent=ventana)
            return

        id_cita = int(combo_citas.get().split("-")[0])

        # Buscar cliente asociado a la cita
        id_cliente = None
        for c in leer_citas_archivo():
            if c.id_cita == id_cita:
                id_cliente = c.id_cliente

        factura = Factura(
            entrada_id.get(),
            id_cita,
            id_cliente,
            datetime.now().strftime("%d/%m/%Y"),
            entrada_concepto.get(),
            entrada_importe.get(),
            pagada_var.get()
        )

        guardar_factura_archivo(factura)
        mostrar()

        # Nuevo ID automático
        entrada_id.config(state="normal")
        entrada_id.delete(0, tk.END)
        entrada_id.insert(0, obtener_siguiente_id("facturas.txt"))
        entrada_id.config(state="readonly")

        entrada_concepto.delete(0, tk.END)
        entrada_importe.delete(0, tk.END)
        pagada_var.set(False)

    def eliminar():
        if not lista.curselection():
            return
        id_factura = int(lista.get(lista.curselection()).split("|")[0])
        eliminar_factura_archivo(id_factura)
        mostrar()

    def cerrar():
        ventana.destroy()
        raiz.deiconify()

    # ---------- BOTONES ----------
    tk.Button(marco, text="Agregar", width=15, command=agregar).grid(row=6, column=0)
    tk.Button(marco, text="Mostrar", width=15, command=mostrar).grid(row=6, column=1)
    tk.Button(marco, text="Eliminar", width=15, command=eliminar).grid(row=7, column=1)
    tk.Button(marco, text="Cerrar", width=15, command=cerrar).grid(row=7, column=0)





# =====================================================
# MENÚ PRINCIPAL
# =====================================================

def menu_principal():
    raiz = tk.Tk()
    raiz.title("Clínica Dental")
    centrar_ventana(raiz, 600, 480)
    raiz.resizable(False, False)

    img = Image.open("Clínica dental moderna y profesional.png").resize((600, 480))
    fondo = ImageTk.PhotoImage(img)
    raiz.fondo = fondo

    canvas = tk.Canvas(raiz, width=600, height=400, highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    canvas.create_image(0, 0, image=fondo, anchor="nw")

    canvas.create_text(
        300, 120,
        text="Clínica Dental",
        font=("Segoe UI", 28, "bold"),
        fill="#003366"
    )

    texto_reloj = canvas.create_text(
        300, 160,
        text="",
        font=("Segoe UI", 11),
        fill="#003366"
    )

    # ---------- BOTÓN REDONDO ----------
    def boton(x, y, texto, comando):
        r = canvas.create_oval(x-90, y-22, x+90, y+22, outline="#003366", width=2)
        t = canvas.create_text(x, y, text=texto,
                               font=("Segoe UI", 12, "bold"), fill="#003366")
        canvas.tag_bind(r, "<Button-1>", lambda e: comando())
        canvas.tag_bind(t, "<Button-1>", lambda e: comando())

    # ---------- ABRIR MATERIAL ----------
    def abrir_material():
        raiz.withdraw()
        ventana_material(raiz)

    # ---------- ABRIR CLIENTES  ----------
    def abrir_clientes():
        raiz.withdraw()
        ventana_clientes(raiz)
    # ---------- ABRIR DENTISTA  ----------
    def abrir_profesional():
        raiz.withdraw()
        ventana_dentistas(raiz)
    # ---------- ABRIR CITAS  ----------
    def abrir_citas():
        raiz.withdraw()
        ventana_citas(raiz)

    # ---------- ABRIR FACTURAS ----------
    def abrir_facturas():
        raiz.withdraw()  # Oculta el menú principal
        ventana_facturas(raiz)  # Abre la ventana de Facturas


    # ---------- BOTONES ----------
    boton(300, 200, "Material", abrir_material)
    boton(300, 240, "Clientes", abrir_clientes)
    boton(300, 280, "Profesional", abrir_profesional)
    boton(300, 320, "Citas", abrir_citas)
    boton(300, 360, "Facturas", abrir_facturas)  # ⬅️ NUEVO
    boton(300, 400, "Salir", raiz.quit)

    # se actualiza cada segundo
    def actualizar_reloj():
        ahora = datetime.now()
        fecha_hora = ahora.strftime("%d/%m/%Y - %H:%M:%S")
        canvas.itemconfig(texto_reloj, text=fecha_hora)
        raiz.after(1000, actualizar_reloj)

    actualizar_reloj()

    raiz.mainloop()



menu_principal()
