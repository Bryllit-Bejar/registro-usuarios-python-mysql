import customtkinter as ctk
from tkinter import ttk, messagebox

from datos.usuario_dao import (
    listar_usuarios,
    actualizar_usuario,
    eliminar_usuario
)

from negocio.usuario_negocio import registrar


def mostrar_panel_administrador(contenido, usuario, cerrar_sesion):

    AZUL = "#2563EB"
    AZUL_OSCURO = "#172554"
    FONDO = "#F1F5F9"
    BLANCO = "#FFFFFF"
    MORADO = "#7C3AED"
    VERDE = "#059669"
    ROJO = "#DC2626"
    TEXTO = "#1E293B"

    # CENTRAR VENTANAS

    def centrar_ventana(ventana, ancho, alto):

        ventana.update_idletasks()

        pantalla_ancho = ventana.winfo_screenwidth()
        pantalla_alto = ventana.winfo_screenheight()

        x = (pantalla_ancho - ancho) // 2
        y = (pantalla_alto - alto) // 2

        ventana.geometry(
            f"{ancho}x{alto}+{x}+{y}"
        )

    # LIMPIAR CONTENIDO

    for elemento in contenido.winfo_children():
        elemento.destroy()

    # CONTENEDOR
    principal = ctk.CTkFrame(
        contenido,
        fg_color=FONDO,
        corner_radius=0
    )

    principal.pack(fill="both", expand=True)

    # MENÚ LATERAL
    menu = ctk.CTkFrame(
        principal,
        width=220,
        fg_color=AZUL_OSCURO,
        corner_radius=0
    )

    menu.pack(side="left", fill="y")
    menu.pack_propagate(False)

    ctk.CTkLabel(
        menu,
        text="PANEL\nADMINISTRADOR",
        font=("Arial", 22, "bold"),
        text_color=BLANCO
    ).pack(pady=(35, 45))

    # CONTENIDO
    area = ctk.CTkFrame(
        principal,
        fg_color=FONDO,
        corner_radius=0
    )

    area.pack(side="right", fill="both", expand=True)

    # LIMPIAR ÁREA
    def limpiar():

        for elemento in area.winfo_children():
            elemento.destroy()

    # BOTONES DEL MENÚ
    def boton_menu(texto, funcion):

        ctk.CTkButton(
            menu,
            text=texto,
            height=45,
            corner_radius=10,
            fg_color=AZUL_OSCURO,
            hover_color=AZUL,
            anchor="w",
            font=("Arial", 14, "bold"),
            command=funcion
        ).pack(fill="x", padx=15, pady=7)

    # =====================================
    # INICIO ADMINISTRADOR
    # =====================================

    def mostrar_inicio():

        limpiar()

        ctk.CTkLabel(
            area,
            text="Panel principal",
            font=("Arial", 30, "bold"),
            text_color=TEXTO
        ).pack(anchor="w", padx=35, pady=(30, 5))

        ctk.CTkLabel(
            area,
            text="Bienvenido, " + usuario[1],
            font=("Arial", 15),
            text_color="#64748B"
        ).pack(anchor="w", padx=35, pady=(0, 25))

        usuarios = listar_usuarios()
        cantidad = len(usuarios)

        tarjetas = ctk.CTkFrame(
            area,
            fg_color="transparent"
        )

        tarjetas.pack(fill="x", padx=25, pady=10)

        datos = [
            ("USUARIOS REGISTRADOS", str(cantidad), AZUL),
            ("SISTEMA", "ACTIVO", MORADO),
            ("BASE DE DATOS", "MySQL", VERDE)
        ]

        for titulo, valor, color in datos:

            tarjeta = ctk.CTkFrame(
                tarjetas,
                fg_color=BLANCO,
                corner_radius=15
            )

            tarjeta.pack(
                side="left",
                expand=True,
                fill="both",
                padx=8,
                pady=8
            )

            ctk.CTkLabel(
                tarjeta,
                text=titulo,
                font=("Arial", 12, "bold"),
                text_color="#64748B"
            ).pack(pady=(20, 8))

            ctk.CTkLabel(
                tarjeta,
                text=valor,
                font=("Arial", 25, "bold"),
                text_color=color
            ).pack(pady=(0, 20))

        bienvenida = ctk.CTkFrame(
            area,
            fg_color=BLANCO,
            corner_radius=15
        )

        bienvenida.pack(fill="x", padx=33, pady=25)

        ctk.CTkLabel(
            bienvenida,
            text="Administración de usuarios",
            font=("Arial", 21, "bold"),
            text_color=TEXTO
        ).pack(anchor="w", padx=25, pady=(25, 10))

        ctk.CTkLabel(
            bienvenida,
            text="Desde este panel puedes registrar, consultar, editar y eliminar usuarios.",
            font=("Arial", 14),
            text_color="#64748B",
            wraplength=650
        ).pack(anchor="w", padx=25, pady=(0, 25))

        ctk.CTkButton(
            bienvenida,
            text="Gestionar usuarios",
            fg_color=AZUL,
            command=mostrar_usuarios
        ).pack(anchor="w", padx=25, pady=(0, 25))

    # REGISTRAR USUARIO

    def mostrar_registro():

        limpiar()

        tarjeta = ctk.CTkFrame(
            area,
            fg_color=BLANCO,
            corner_radius=18
        )

        tarjeta.pack(
            padx=60,
            pady=35,
            fill="both",
            expand=True
        )

        ctk.CTkLabel(
            tarjeta,
            text="Registrar usuario",
            font=("Arial", 27, "bold"),
            text_color=TEXTO
        ).pack(pady=(35, 10))

        nombre = ctk.CTkEntry(
            tarjeta,
            width=400,
            height=40,
            placeholder_text="Nombre completo"
        )

        nombre.pack(pady=8)

        correo = ctk.CTkEntry(
            tarjeta,
            width=400,
            height=40,
            placeholder_text="Correo electrónico"
        )

        correo.pack(pady=8)

        contrasena = ctk.CTkEntry(
            tarjeta,
            width=400,
            height=40,
            placeholder_text="Contraseña",
            show="*"
        )

        contrasena.pack(pady=8)

        mostrar = ctk.BooleanVar(value=False)

        def cambiar_visibilidad():

            if mostrar.get():
                contrasena.configure(show="")
            else:
                contrasena.configure(show="*")

        ctk.CTkCheckBox(
            tarjeta,
            text="Mostrar contraseña",
            variable=mostrar,
            command=cambiar_visibilidad
        ).pack(pady=8)

        def guardar():

            resultado = registrar(
                nombre.get(),
                correo.get(),
                contrasena.get()
            )

            if resultado:

                messagebox.showinfo(
                    "Correcto",
                    "Usuario registrado correctamente."
                )

                mostrar_usuarios()

            else:

                messagebox.showerror(
                    "Error",
                    "No se pudo registrar. Comprueba los datos."
                )

        ctk.CTkButton(
            tarjeta,
            text="REGISTRAR USUARIO",
            width=400,
            height=42,
            fg_color=AZUL,
            command=guardar
        ).pack(pady=20)

    # LISTAR USUARIOS

    def mostrar_usuarios():

        limpiar()

        ctk.CTkLabel(
            area,
            text="Gestión de usuarios",
            font=("Arial", 28, "bold"),
            text_color=TEXTO
        ).pack(anchor="w", padx=30, pady=(25, 5))

        buscador = ctk.CTkEntry(
            area,
            width=400,
            height=40,
            placeholder_text="Buscar por nombre o correo..."
        )

        buscador.pack(anchor="w", padx=30, pady=15)

        marco_tabla = ctk.CTkFrame(
            area,
            fg_color=BLANCO,
            corner_radius=15
        )

        marco_tabla.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        estilo = ttk.Style()
        estilo.theme_use("clam")

        estilo.configure(
            "Treeview",
            background=BLANCO,
            foreground=TEXTO,
            rowheight=35,
            fieldbackground=BLANCO,
            font=("Arial", 10)
        )

        estilo.configure(
            "Treeview.Heading",
            background=AZUL,
            foreground="white",
            font=("Arial", 10, "bold"),
            padding=10
        )

        columnas = ("ID", "Nombre", "Correo", "Rol", "Fecha")

        tabla = ttk.Treeview(
            marco_tabla,
            columns=columnas,
            show="headings"
        )

        for columna in columnas:

            tabla.heading(columna, text=columna)

            tabla.column(
                columna,
                anchor="center",
                width=125
            )

        tabla.pack(fill="both", expand=True, padx=15, pady=15)

        usuarios = listar_usuarios()

        def cargar_tabla(lista):

            for elemento in tabla.get_children():
                tabla.delete(elemento)

            for dato in lista:
                tabla.insert("", "end", values=dato)

        cargar_tabla(usuarios)

        def buscar():

            texto = buscador.get().lower().strip()

            resultados = []

            for dato in usuarios:

                nombre = str(dato[1]).lower()
                correo = str(dato[2]).lower()

                if texto in nombre or texto in correo:
                    resultados.append(dato)

            cargar_tabla(resultados)

        buscador.bind(
            "<KeyRelease>",
            lambda evento: buscar()
        )

        botones = ctk.CTkFrame(
            area,
            fg_color="transparent"
        )

        botones.pack(fill="x", padx=25, pady=15)

        # EDITAR

        def editar():

            seleccionado = tabla.selection()

            if not seleccionado:

                messagebox.showwarning(
                    "Aviso",
                    "Selecciona un usuario."
                )

                return

            datos = tabla.item(
                seleccionado[0],
                "values"
            )

            ventana_editar = ctk.CTkToplevel(contenido)

            ventana_editar.title("Editar usuario")

            centrar_ventana(
                ventana_editar,
                450,
                350
            )

            ventana_editar.resizable(False, False)

            ventana_editar.transient(
                contenido.winfo_toplevel()
            )

            ventana_editar.grab_set()

            ctk.CTkLabel(
                ventana_editar,
                text="Editar información",
                font=("Arial", 22, "bold")
            ).pack(pady=20)

            nuevo_nombre = ctk.CTkEntry(
                ventana_editar,
                width=300,
                placeholder_text="Nombre"
            )

            nuevo_nombre.pack(pady=8)
            nuevo_nombre.insert(0, datos[1])

            nuevo_correo = ctk.CTkEntry(
                ventana_editar,
                width=300,
                placeholder_text="Correo"
            )

            nuevo_correo.pack(pady=8)
            nuevo_correo.insert(0, datos[2])

            def guardar_cambios():

                nombre_nuevo = nuevo_nombre.get().strip()
                correo_nuevo = nuevo_correo.get().strip()

                if (
                    not nombre_nuevo
                    or "@" not in correo_nuevo
                    or "." not in correo_nuevo
                ):

                    messagebox.showerror(
                        "Error",
                        "Ingresa un nombre y correo válidos."
                    )

                    return

                resultado = actualizar_usuario(
                    int(datos[0]),
                    nombre_nuevo,
                    correo_nuevo
                )

                if resultado:

                    messagebox.showinfo(
                        "Correcto",
                        "Usuario actualizado."
                    )

                    ventana_editar.destroy()
                    mostrar_usuarios()

                else:

                    messagebox.showerror(
                        "Error",
                        "No se pudo actualizar el usuario."
                    )

            ctk.CTkButton(
                ventana_editar,
                text="Guardar cambios",
                fg_color=AZUL,
                command=guardar_cambios
            ).pack(pady=20)

        # ELIMINAR

        def eliminar():

            seleccionado = tabla.selection()

            if not seleccionado:

                messagebox.showwarning(
                    "Aviso",
                    "Selecciona un usuario."
                )

                return

            datos = tabla.item(
                seleccionado[0],
                "values"
            )

            confirmar = messagebox.askyesno(
                "Eliminar usuario",
                "¿Deseas eliminar a " + datos[1] + "?"
            )

            if confirmar:

                resultado = eliminar_usuario(int(datos[0]))

                if resultado:

                    messagebox.showinfo(
                        "Correcto",
                        "Usuario eliminado."
                    )

                    mostrar_usuarios()

                else:

                    messagebox.showerror(
                        "Error",
                        "No se pudo eliminar."
                    )

        ctk.CTkButton(
            botones,
            text="Editar usuario",
            fg_color=MORADO,
            command=editar
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            botones,
            text="Eliminar usuario",
            fg_color=ROJO,
            command=eliminar
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            botones,
            text="Actualizar lista",
            fg_color=VERDE,
            command=mostrar_usuarios
        ).pack(side="left", padx=5)

    # MENÚ

    boton_menu("⌂  Inicio", mostrar_inicio)
    boton_menu("＋  Registrar usuario", mostrar_registro)
    boton_menu("☷  Gestión de usuarios", mostrar_usuarios)

    # CERRAR SESIÓN

    ctk.CTkButton(
        menu,
        text="Cerrar sesión",
        fg_color="#991B1B",
        hover_color="#DC2626",
        height=42,
        command=cerrar_sesion
    ).pack(side="bottom", fill="x", padx=15, pady=25)

    mostrar_inicio()