import tkinter as tk

# estilos de padding para los widgets
padding_label = {
    "padx": 10,
    "pady": 10,
    "sticky": "we",
}  # padding y orientación de etiquetas y entradas
padding_frame = {
    "padx": 20,
    "pady": 20,
    "fill": "both",
    "expand": True,
}  # padding de los frames

# ventana principal
main = tk.Tk()
main.title("PCSOFT Tecnología")
main.geometry("900x600")

# contenedor principal
contenedor_principal = tk.Frame(main)
contenedor_principal.pack(**padding_frame)

# barra de menu
main.option_add("*tearOff", tk.FALSE)
menubar = tk.Menu(main)
main.config(menu=menubar)

# agregar aqui las opciones de la barra de menu con sus respectivas funciones
menu_opciones = {
    "Soporte": {
        "Agregar Caso": lambda: agregar_caso(),
        "Ver Casos": lambda: ver_casos(),
    },
    "Clientes": {
        "Agregar Cliente": lambda: agregar_cliente(),
        "Ver Clientes": lambda: ver_clientes(),
    },
    "Servidores": {
        "Agregar Servidor": lambda: agregar_servidor(),
        "Ver Servidores": lambda: ver_servidores(),
    },
    "Servidores en Venta": {
        "Agregar Servidor en Venta": lambda: agregar_servidor_venta(),
        "Ver Servidores en Venta": lambda: ver_servidores_venta(),
    },
}

for menu_nombre, opciones in menu_opciones.items():
    menu = tk.Menu(menubar)
    menubar.add_cascade(label=menu_nombre, menu=menu)
    for opcion_nombre, comando in opciones.items():
        menu.add_command(label=opcion_nombre, command=comando)


# funcion para limpiar la ventana principal
def limpiar_ventana():
    for widget in contenedor_principal.winfo_children():
        widget.destroy()


# funcion para agregar campos dinamicamente a un frame
def agregar_campos(frame, campos, datos):
    for indice, campo in enumerate(campos):
        nombre_campo = campo["nombre_campo"]
        label = tk.Label(frame, text=nombre_campo + ":")
        match campo["tipo"]:
            case "entry":
                entry = tk.Entry(frame)
            case "text":
                entry = tk.Text(frame, height=5, width=30)
            case "combobox":
                entry = tk.ttk.Combobox(frame, values=campo["valores"])
        label.grid(row=indice, column=0, **padding_label)
        entry.grid(row=indice, column=1, **padding_label)
        datos[nombre_campo] = entry
    frame.grid_columnconfigure(1, weight=1)


############################################### ventanas de cada opcion del menu ####################################################


# ventana agregar cliente
def agregar_cliente():
    limpiar_ventana()
    main.title("Agregar Cliente")
    agregar_cliente = tk.Frame(contenedor_principal)
    agregar_cliente.pack(**padding_frame)

    campos = [
        {"nombre_campo": "Nombre", "tipo": "entry"},
        {"nombre_campo": "RUC/DNI", "tipo": "entry"},
        {"nombre_campo": "Teléfono", "tipo": "entry"},
        {"nombre_campo": "Correo", "tipo": "entry"},
        {"nombre_campo": "Dirección", "tipo": "entry"},
    ]

    datos = {}  # diccionario para almacenar los datos ingresados por el usuario

    agregar_campos(agregar_cliente, campos, datos)


# ventana agregar servidor
def agregar_servidor_venta():
    limpiar_ventana()
    main.title("Agregar Servidor")
    agregar_servidor_venta = tk.Frame(contenedor_principal)
    agregar_servidor_venta.pack(**padding_frame)

    campos = [
        {"nombre_campo": "Nombre", "tipo": "entry"},
        {"nombre_campo": "Formato", "tipo": "entry"},
        {"nombre_campo": "Procesador", "tipo": "entry"},
        {"nombre_campo": "Memoria", "tipo": "entry"},
        {"nombre_campo": "Red", "tipo": "entry"},
        {"nombre_campo": "Almacenamiento", "tipo": "entry"},
        {"nombre_campo": "Controladora", "tipo": "entry"},
        {"nombre_campo": "Fuente de poder", "tipo": "entry"},
        {"nombre_campo": "Administración", "tipo": "entry"},
        {"nombre_campo": "Garantía", "tipo": "entry"},
    ]

    datos = {}  # diccionario para almacenar los datos ingresados por el usuario

    agregar_campos(agregar_servidor_venta, campos, datos)

    btn_guardar = tk.Button(
        agregar_servidor_venta,
        text="Guardar",
        command=lambda: [
            print(f"{campo}: {entry.get()}") for campo, entry in datos.items()
        ],
    )
    btn_guardar.grid(row=len(campos), column=0, columnspan=2, **padding_label)


# ventana agregar caso de soporte
def agregar_caso():
    limpiar_ventana()
    main.title("Agregar Caso de Soporte")
    agregar_caso = tk.Frame(contenedor_principal)
    agregar_caso.pack(**padding_frame)

    campos = [  # agregar aqui los campos que se necesiten para agregar un caso de soporte
        {"nombre_campo": "Cliente", "tipo": "entry"},
        {"nombre_campo": "Descripción del Problema", "tipo": "text"},
        {"nombre_campo": "Fecha de Reporte", "tipo": "entry"},
        {"nombre_campo": "Estado", "tipo": "entry"},
        {"nombre_campo": "Fecha de cierre", "tipo": "entry"},
    ]

    datos = {}  # diccionario para almacenar los datos ingresados por el usuario

    agregar_campos(agregar_caso, campos, datos)

    """
    btn_guardar = tk.Button(
        agregar_caso,
        text="Guardar",
        command=lambda: [
            print(f"{campo}: {entry.get()}") for campo, entry in datos.items()
        ],
    )
    btn_guardar.grid(row=len(campos), column=0, columnspan=2, **padding_label)
    """


main.mainloop()
