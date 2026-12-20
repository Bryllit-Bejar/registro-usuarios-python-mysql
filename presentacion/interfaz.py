import customtkinter as ctk
from tkinter import messagebox

from presentacion.inicio_sesion import mostrar_inicio_sesion

from presentacion.panel_administrador import (
    mostrar_panel_administrador
)

from presentacion.panel_usuario import (
    mostrar_panel_usuario
)

from presentacion.registro_usuario import mostrar_registro


def mostrar_interfaz():

    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    ventana = ctk.CTk()

    ventana.title("Sistema de Registro de Usuarios")

    # MAXIMIZAR VENTANA PRINCIPAL
    ventana.update_idletasks()

    ventana.after(
        100,
        lambda: ventana.state("zoomed")
    )

    ventana.configure(fg_color="#F1F5F9")

    # CONTENEDOR PRINCIPAL
    contenido = ctk.CTkFrame(
        ventana,
        fg_color="#F1F5F9",
        corner_radius=0
    )

    contenido.pack(
        fill="both",
        expand=True
    )

    # =====================================
    # CERRAR SESIÓN
    # =====================================

    def cerrar_sesion():

        confirmar = messagebox.askyesno(
            "Cerrar sesión",
            "¿Deseas cerrar tu sesión?"
        )

        if confirmar:

            mostrar_login()

    # =====================================
    # INGRESAR AL SISTEMA
    # =====================================

    def ingresar(usuario):

        rol = str(usuario[4]).strip().lower()

        if rol == "admin":

            mostrar_panel_administrador(
                contenido,
                usuario,
                cerrar_sesion
            )

        elif rol == "usuario":

            mostrar_panel_usuario(
                contenido,
                usuario,
                cerrar_sesion
            )

        else:

            messagebox.showerror(
                "Error",
                "El rol de usuario no es válido."
            )

            mostrar_login()

    # =====================================
    # REGISTRO
    # =====================================

    def abrir_registro():

        mostrar_registro(
            contenido,
            mostrar_login
        )

    # =====================================
    # INICIO DE SESIÓN
    # =====================================

    def mostrar_login():

        mostrar_inicio_sesion(
            contenido,
            ingresar,
            abrir_registro
        )

    # MOSTRAR LOGIN AL ABRIR
    mostrar_login()

    ventana.mainloop()