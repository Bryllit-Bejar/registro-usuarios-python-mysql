import customtkinter as ctk
from tkinter import messagebox

from negocio.usuario_negocio import (
    modificar_perfil,
    cambiar_contrasena
)

from datos.usuario_dao import buscar_usuario_por_id


def mostrar_panel_usuario(contenido, usuario, cerrar_sesion):

    usuario = list(usuario)

    FONDO = "#F1F5F9"
    AZUL = "#2563EB"
    OSCURO = "#172554"
    BLANCO = "#FFFFFF"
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

    # MENÚ

    menu = ctk.CTkFrame(
        principal,
        width=220,
        fg_color=OSCURO,
        corner_radius=0
    )

    menu.pack(side="left", fill="y")
    menu.pack_propagate(False)

    ctk.CTkLabel(
        menu,
        text="MI CUENTA",
        font=("Arial", 23, "bold"),
        text_color=BLANCO
    ).pack(pady=(40, 45))

    # ÁREA

    area = ctk.CTkFrame(
        principal,
        fg_color=FONDO,
        corner_radius=0
    )

    area.pack(side="right", fill="both", expand=True)

    def limpiar():

        for elemento in area.winfo_children():
            elemento.destroy()

    # INICIO

    def mostrar_inicio():

        limpiar()

        ctk.CTkLabel(
            area,
            text="Mi panel",
            font=("Arial", 29, "bold"),
            text_color=TEXTO
        ).pack(anchor="w", padx=35, pady=(35, 10))

        ctk.CTkLabel(
            area,
            text="¡Bienvenido, " + usuario[1] + "!",
            font=("Arial", 17),
            text_color="#64748B"
        ).pack(anchor="w", padx=35)

        tarjeta = ctk.CTkFrame(
            area,
            fg_color=BLANCO,
            corner_radius=15
        )

        tarjeta.pack(fill="x", padx=35, pady=30)

        ctk.CTkLabel(
            tarjeta,
            text="Bienvenido a tu cuenta",
            font=("Arial", 22, "bold"),
            text_color=TEXTO
        ).pack(anchor="w", padx=25, pady=(25, 10))

        ctk.CTkLabel(
            tarjeta,
            text="Desde aquí puedes consultar y actualizar tu información personal.",
            font=("Arial", 14),
            text_color="#64748B"
        ).pack(anchor="w", padx=25, pady=(0, 25))

        ctk.CTkButton(
            tarjeta,
            text="Ver mi perfil",
            fg_color=AZUL,
            command=mostrar_perfil
        ).pack(anchor="w", padx=25, pady=(0, 25))

    # MI PERFIL

    def mostrar_perfil():

        limpiar()

        datos_usuario = buscar_usuario_por_id(usuario[0])

        if datos_usuario is None:

            messagebox.showerror(
                "Error",
                "No se pudo consultar tu información."
            )

            return

        usuario[:] = datos_usuario

        ctk.CTkLabel(
            area,
            text="Mi perfil",
            font=("Arial", 28, "bold"),
            text_color=TEXTO
        ).pack(anchor="w", padx=30, pady=30)

        tarjeta = ctk.CTkFrame(
            area,
            fg_color=BLANCO,
            corner_radius=15
        )

        tarjeta.pack(fill="x", padx=30, pady=10)

        datos = [
            ("Nombre completo", usuario[1]),
            ("Correo electrónico", usuario[2]),
            ("Tipo de cuenta", usuario[4]),
            ("Fecha de registro", str(usuario[5]))
        ]

        for titulo, valor in datos:

            ctk.CTkLabel(
                tarjeta,
                text=titulo,
                font=("Arial", 12, "bold"),
                text_color="#64748B"
            ).pack(anchor="w", padx=25, pady=(15, 3))

            ctk.CTkLabel(
                tarjeta,
                text=str(valor),
                font=("Arial", 15),
                text_color=TEXTO
            ).pack(anchor="w", padx=25)

        ctk.CTkButton(
            area,
            text="Editar mi información",
            fg_color=AZUL,
            command=editar_perfil
        ).pack(anchor="w", padx=35, pady=15)

    # EDITAR PERFIL

    def editar_perfil():

        datos_usuario = buscar_usuario_por_id(usuario[0])

        if datos_usuario is None:
            messagebox.showerror("Error", "Usuario no encontrado.")
            return

        ventana_editar = ctk.CTkToplevel(contenido)

        ventana_editar.title("Editar mi perfil")

        centrar_ventana(
            ventana_editar,
            450,
            350
        )

        ventana_editar.resizable(False, False)
        ventana_editar.transient(contenido.winfo_toplevel())
        ventana_editar.grab_set()

        ctk.CTkLabel(
            ventana_editar,
            text="Editar mi información",
            font=("Arial", 21, "bold")
        ).pack(pady=20)

        nombre = ctk.CTkEntry(
            ventana_editar,
            width=300,
            placeholder_text="Nombre"
        )

        nombre.pack(pady=8)
        nombre.insert(0, datos_usuario[1])

        correo = ctk.CTkEntry(
            ventana_editar,
            width=300,
            placeholder_text="Correo"
        )

        correo.pack(pady=8)
        correo.insert(0, datos_usuario[2])

        def guardar():

            resultado = modificar_perfil(
                usuario[0],
                nombre.get(),
                correo.get()
            )

            if resultado:

                messagebox.showinfo(
                    "Correcto",
                    "Tu información fue actualizada."
                )

                ventana_editar.destroy()
                mostrar_perfil()

            else:

                messagebox.showerror(
                    "Error",
                    "No se pudo actualizar la información."
                )

        ctk.CTkButton(
            ventana_editar,
            text="Guardar cambios",
            command=guardar
        ).pack(pady=20)

    # CAMBIAR CONTRASEÑA

    def mostrar_cambiar_contrasena():

        limpiar()

        ctk.CTkLabel(
            area,
            text="Cambiar contraseña",
            font=("Arial", 28, "bold"),
            text_color=TEXTO
        ).pack(anchor="w", padx=30, pady=30)

        tarjeta = ctk.CTkFrame(
            area,
            fg_color=BLANCO,
            corner_radius=15
        )

        tarjeta.pack(padx=35, pady=10, fill="x")

        # CONTRASEÑA ACTUAL

        ctk.CTkLabel(
            tarjeta,
            text="Contraseña actual"
        ).pack(pady=(20, 5))

        actual = ctk.CTkEntry(
            tarjeta,
            width=350,
            height=40,
            placeholder_text="Ingrese su contraseña actual",
            show="*"
        )

        actual.pack(pady=5)

        # NUEVA CONTRASEÑA

        ctk.CTkLabel(
            tarjeta,
            text="Nueva contraseña"
        ).pack(pady=(10, 5))

        nueva = ctk.CTkEntry(
            tarjeta,
            width=350,
            height=40,
            placeholder_text="Mínimo 8 caracteres",
            show="*"
        )

        nueva.pack(pady=5)

        # CONFIRMAR CONTRASEÑA

        ctk.CTkLabel(
            tarjeta,
            text="Confirmar nueva contraseña"
        ).pack(pady=(10, 5))

        confirmar = ctk.CTkEntry(
            tarjeta,
            width=350,
            height=40,
            placeholder_text="Repita la nueva contraseña",
            show="*"
        )

        confirmar.pack(pady=5)

        # MOSTRAR CONTRASEÑAS

        mostrar = ctk.BooleanVar(value=False)

        def cambiar_visibilidad():

            if mostrar.get():

                actual.configure(show="")
                nueva.configure(show="")
                confirmar.configure(show="")

            else:

                actual.configure(show="*")
                nueva.configure(show="*")
                confirmar.configure(show="*")

        ctk.CTkCheckBox(
            tarjeta,
            text="Mostrar contraseñas",
            variable=mostrar,
            command=cambiar_visibilidad
        ).pack(pady=10)

        # GUARDAR CONTRASEÑA

        def guardar_contrasena():

            contrasena_actual = actual.get()
            contrasena_nueva = nueva.get()
            contrasena_confirmar = confirmar.get()

            print("Iniciando cambio de contraseña...")

            if not contrasena_actual or not contrasena_nueva or not contrasena_confirmar:

                messagebox.showwarning(
                    "Aviso",
                    "Completa todos los campos."
                )

                return

            if contrasena_nueva != contrasena_confirmar:

                messagebox.showerror(
                    "Error",
                    "Las contraseñas nuevas no coinciden."
                )

                return

            if len(contrasena_nueva) < 8:

                messagebox.showwarning(
                    "Aviso",
                    "La contraseña debe tener mínimo 8 caracteres."
                )

                return

            try:

                resultado = cambiar_contrasena(
                    usuario[0],
                    contrasena_actual,
                    contrasena_nueva
                )

                print("Resultado:", resultado)

                if resultado:

                    messagebox.showinfo(
                        "Correcto",
                        "Contraseña actualizada correctamente."
                    )

                    actual.delete(0, "end")
                    nueva.delete(0, "end")
                    confirmar.delete(0, "end")

                else:

                    messagebox.showerror(
                        "Error",
                        "No se pudo cambiar la contraseña. Verifica la contraseña actual."
                    )

            except Exception as error:

                print("Error al cambiar contraseña:", error)

                messagebox.showerror(
                    "Error",
                    "Ocurrió un problema: " + str(error)
                )

        # BOTÓN

        ctk.CTkButton(
            tarjeta,
            text="GUARDAR NUEVA CONTRASEÑA",
            width=350,
            height=45,
            fg_color=AZUL,
            hover_color="#1D4ED8",
            command=guardar_contrasena
        ).pack(pady=25)

    # BOTONES DEL MENÚ

    def boton_menu(texto, funcion):

        ctk.CTkButton(
            menu,
            text=texto,
            height=43,
            fg_color=OSCURO,
            hover_color=AZUL,
            anchor="w",
            command=funcion
        ).pack(fill="x", padx=12, pady=5)

    boton_menu("⌂  Inicio", mostrar_inicio)

    boton_menu("♙  Mi perfil", mostrar_perfil)

    boton_menu(
        "⚙  Cambiar contraseña",
        mostrar_cambiar_contrasena
    )

    ctk.CTkButton(
        menu,
        text="Cerrar sesión",
        height=42,
        fg_color="#991B1B",
        hover_color="#DC2626",
        command=cerrar_sesion
    ).pack(side="bottom", fill="x", padx=12, pady=25)

    mostrar_inicio()