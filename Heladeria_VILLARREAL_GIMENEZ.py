import tkinter as tk  # Importamos la librería para crear la interfaz gráfica

# ---------------------------
# DATOS (Diccionarios que funcionan como nuestra base de datos)
# ---------------------------
sabores = {  # ID: Nombre del sabor
    1: "Menta Granizada",
    2: "Vainilla",
    3: "Frutilla",
    4: "Dulce de leche",
    5: "Chocolate",
    6: "Limon",
    7: "Crema del cielo",
    8: "Frutos rojos",
    9: "Crema cookie",
    10: "Capuccino granizado",
}

tamaños = {  # ID: (Nombre, cantidad de sabores permitidos, precio)
    1: ("1/4 kg", 2, 5600),
    2: ("1/2 kg", 3, 9000),
    3: ("1 kg", 4, 16000),
}

bochas = {  # ID: (Nombre, cantidad de sabores permitidos, precio)
    1: ("1 bocha", 1, 1200),
    2: ("2 bochas", 2, 2000),
    3: ("3 bochas", 3, 2900),
}

carrito = []  # Lista vacía donde guardaremos las tuplas (texto, precio) de cada pedido


# ---------------------------
# FUNCIONES
# ---------------------------


# Cambia el texto del label de error para avisar al usuario
def mostrar_error(mensaje):
    label_error.config(text=mensaje)


# Suma los precios de todos los productos guardados en la lista 'carrito'
def calcular_total():
    total = 0
    for item, precio in carrito:
        total += precio
    return total


# Refresca la lista visual (listbox) y el precio total en la pantalla
def actualizar_carrito():
    listbox_carrito.delete(0, tk.END)  # Borra todo el contenido actual del listbox
    for item, precio in carrito:
        listbox_carrito.insert(
            tk.END, item
        )  # Agrega cada producto del carrito al listbox
    total = calcular_total()
    label_total.config(text=f"Total: ${total}")  # Actualiza el label del total


# Quita el producto seleccionado en el listbox tanto de la lista como de la pantalla
def eliminar_item():
    seleccion = listbox_carrito.curselection()  # Obtiene el índice de lo seleccionado
    if seleccion:
        index = seleccion[0]
        carrito.pop(index)  # Elimina el elemento de la lista 'carrito'
        actualizar_carrito()  # Refresca la pantalla


# Procesa la selección actual y la guarda como un pedido nuevo
def agregar_al_carrito():
    # Verifica si ya se generaron los checkboxes de sabores
    if "vars_sabores" not in globals():
        mostrar_error("Primero confirma una opción")
        return

    # Revisa qué sabores tienen el checkbox marcado
    seleccionados = []
    for clave, var in vars_sabores:
        if var.get() == 1:
            seleccionados.append(sabores[clave])

    cantidad_sabores = len(seleccionados)

    # Intenta obtener los datos de tamaño o bochas según la opción elegida (Pote o Cono)
    try:
        if opcion.get() == 1:
            tam_nombre, max_sabores, precio = tamaños[tamano_var.get()]
            tipo = "Pote"
        else:
            tam_nombre, max_sabores, precio = bochas[bocha_var.get()]
            tipo = "Cono"
    except:
        mostrar_error("Selecciona un tamaño/bochas")
        return

    # Validaciones de cantidad de sabores
    if cantidad_sabores > max_sabores:
        mostrar_error(f"Máximo {max_sabores} sabores")
        return
    if cantidad_sabores == 0:
        mostrar_error("Elegí al menos un sabor")
        return

    # Formatea el texto que se verá en el carrito y lo guarda
    texto = f"{tipo} {tam_nombre} - {', '.join(seleccionados)} - ${precio}"
    carrito.append((texto, precio))
    actualizar_carrito()
    mostrar_error("")  # Limpia mensajes de error previos


# Crea el texto final con todos los productos y el total acumulado
def finalizar_compra():
    total = calcular_total()
    resumen = "🧾 RESUMEN DE COMPRA\n" + "-" * 30 + "\n"
    for item, precio in carrito:
        resumen += f"• {item}\n"
    resumen += f"\nTOTAL FINAL: ${total}"
    label_resumen.config(text=resumen)


# Borra los widgets de la izquierda para que no se encimen al cambiar entre Pote y Cono
def limpiar_opciones():
    for widget in ventana.winfo_children():
        info = widget.grid_info()
        # Filtra por columna (izquierda) y fila (dinámica) para no borrar el título o el carrito
        if int(info.get("row", 0)) > 6 and int(info.get("column", 0)) < 2:
            if widget != label_resumen:
                widget.destroy()


# Decide si mostrar las opciones de Pote o Cono según el Radiobutton principal
def ver_opcion():
    limpiar_opciones()
    if opcion.get() == 1:
        resultado.config(text="🍨 Pote de helado")
        mostrar_pote()
    elif opcion.get() == 2:
        resultado.config(text="🍧 Cono de helado")
        mostrar_cono()


# Genera los Radiobuttons para elegir el tamaño del Pote
def mostrar_pote():
    global tamano_var
    tamano_var = tk.IntVar(value=1)
    tk.Label(
        ventana, text="Seleccione tamaño:", bg="#FFF5F7", font=("Arial", 11, "bold")
    ).grid(row=7, column=0, columnspan=2)
    fila = 8
    for clave, (nombre, cant, precio) in tamaños.items():
        tk.Radiobutton(
            ventana,
            text=f"{nombre} ({cant} sab) - ${precio}",
            variable=tamano_var,
            value=clave,
            bg="#FFF5F7",
        ).grid(row=fila, column=0, columnspan=2, sticky="w", padx=20)
        fila += 1
    mostrar_sabores(fila)  # Llama a crear los sabores debajo de estos botones


# Genera los Radiobuttons para elegir la cantidad de bochas del Cono
def mostrar_cono():
    global bocha_var
    bocha_var = tk.IntVar(value=1)
    tk.Label(
        ventana, text="Seleccione bochas:", bg="#FFF5F7", font=("Arial", 11, "bold")
    ).grid(row=7, column=0, columnspan=2)
    fila = 8
    for clave, (nombre, cant, precio) in bochas.items():
        tk.Radiobutton(
            ventana,
            text=f"{nombre} ({cant} sab) - ${precio}",
            variable=bocha_var,
            value=clave,
            bg="#FFF5F7",
        ).grid(row=fila, column=0, columnspan=2, sticky="w", padx=20)
        fila += 1
    mostrar_sabores(fila)


# Genera la lista de Checkbuttons para los sabores
def mostrar_sabores(fila_inicio):
    global vars_sabores
    vars_sabores = []
    tk.Label(
        ventana, text="Seleccione sabores:", bg="#FFF5F7", font=("Arial", 11, "bold")
    ).grid(row=fila_inicio, column=0, columnspan=2, pady=5)
    fila = fila_inicio + 1
    for clave, nombre in sabores.items():
        var = tk.IntVar()  # Variable para saber si está marcado o no
        vars_sabores.append((clave, var))
        tk.Checkbutton(
            ventana,
            text=nombre,
            variable=var,
            bg="#FFF5F7",
            fg="#333333",
            selectcolor="#FFD166",
            activebackground="#FFF5F7",
        ).grid(row=fila, column=0, columnspan=2, sticky="w", padx=20)
        fila += 1
    # Botón final para confirmar la elección y mandarla al carrito
    tk.Button(
        ventana,
        text="Añadir Producto",
        command=agregar_al_carrito,
        bg="#17D6A3",
        fg="white",
        font=("Arial", 10, "bold"),
    ).grid(row=fila, column=0, columnspan=2, pady=10)


# ---------------------------
# INTERFAZ PRINCIPAL (Configuración de la ventana y elementos fijos)
# ---------------------------
ventana = tk.Tk()
ventana.geometry("850x850")
ventana.configure(bg="#FFF5F7")
ventana.title("Heladeria Dulce Frio")
ventana.grid_columnconfigure(0, weight=1)  # Hace que las columnas se expandan parejo
ventana.grid_columnconfigure(1, weight=1)

# Título superior que ocupa todo el ancho
tk.Label(
    ventana,
    text="🍦 Heladería Dulce Frío",
    bg="#FF6B8A",
    fg="white",
    font=("Arial", 20, "bold"),
).grid(row=0, column=0, columnspan=3, sticky="ew", pady=(0, 10))

# Sección de pregunta inicial
tk.Label(ventana, text="¿Qué vas a tomar?", bg="#FFF5F7", font=("Arial", 12)).grid(
    row=1, column=0, columnspan=2
)
opcion = tk.IntVar()  # 1 para Pote, 2 para Cono
tk.Radiobutton(
    ventana,
    text="Pote",
    variable=opcion,
    value=1,
    bg="#FFF5F7",
    selectcolor="#FFD166",
    activebackground="#FFF5F7",
).grid(row=2, column=0)
tk.Radiobutton(
    ventana,
    text="Cono",
    variable=opcion,
    value=2,
    bg="#FFF5F7",
    selectcolor="#FFD166",
    activebackground="#FFF5F7",
).grid(row=2, column=1)
tk.Button(ventana, text="Confirmar", command=ver_opcion, bg="#FF6B8A", fg="white").grid(
    row=3, column=0, columnspan=2, pady=5
)

# Labels informativos debajo de la selección
resultado = tk.Label(ventana, bg="#FFF5F7", fg="#FF6B8A", font=("Arial", 14, "bold"))
resultado.grid(row=4, column=0, columnspan=2)
label_error = tk.Label(ventana, text="", fg="red", bg="#FFF5F7")
label_error.grid(row=5, column=0, columnspan=2)

# Sección del Carrito (Fija a la derecha)
tk.Label(
    ventana, text="Carrito 🛒", bg="#FFF5F7", fg="#81C2FF", font=("Arial", 14, "bold")
).grid(row=1, column=2)
listbox_carrito = tk.Listbox(ventana, width=35, height=12)
listbox_carrito.grid(row=2, column=2, rowspan=10, padx=20, sticky="n")

# Botones de acción del carrito (Fijos debajo del Listbox)
tk.Button(
    ventana, text="Eliminar Item", command=eliminar_item, bg="#FA4040", fg="white"
).grid(row=12, column=2, pady=5)
label_total = tk.Label(
    ventana, text="Total: $0", bg="#FFF5F7", font=("Arial", 12, "bold")
)
label_total.grid(row=13, column=2)
tk.Button(
    ventana, text="Finalizar Compra", command=finalizar_compra, bg="#118AB2", fg="white"
).grid(row=14, column=2, pady=5)

# Label donde se imprimirá el ticket final
label_resumen = tk.Label(
    ventana, text="", bg="#FFF5F7", justify="left", font=("Arial", 10), fg="#333"
)
label_resumen.grid(row=23, column=0, columnspan=2, pady=10)

ventana.mainloop()  # Mantiene la ventana abierta y escuchando eventos