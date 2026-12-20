import customtkinter as ctk
from tkinter import messagebox

from negocio.autenticacion import iniciar_sesion


def mostrar_inicio_sesion(contenido, ingresar, registrar):

    for elemento in contenido.winfo_children():
        elemento.destroy()

    tarjeta = ctk.CTkFrame(
        contenido,
        width=450,
        fg_color="white",
        corner_radius=20
    )

    tarjeta.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    ctk.CTkLabel(
        tarjeta,
        text="SISTEMA DE USUARIOS",
        font=("Arial", 25, "bold"),
        text_color="#172554"
    ).pack(pady=(35, 10))

    ctk.CTkLabel(
        tarjeta,
        text="Inicia sesión para continuar",
        text_color="#64748B"
    ).pack(pady=(0, 25))

    # CORREO
    ctk.CTkLabel(
        tarjeta,
        text="Correo electrónico",
        text_color="#1E293B"
    ).pack(anchor="w", padx=50)

    correo = ctk.CTkEntry(
        tarjeta,
        width=350,
        height=42,
        placeholder_text="Ingrese su correo"
    )

    correo.pack(pady=8)

    # CONTRASEÑA
    ctk.CTkLabel(
        tarjeta,
        text="Contraseña",
        text_color="#1E293B"
    ).pack(anchor="w", padx=50)

    contrasena = ctk.CTkEntry(
        tarjeta,
        width=350,
        height=42,
        show="*",
        placeholder_text="Ingrese su contraseña"
    )

    contrasena.pack(pady=8)

    # MOSTRAR CONTRASEÑA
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
        command=cambiar_visibilidad,
        text_color="#64748B"
    ).pack(anchor="w", padx=50, pady=5)

    # VALIDAR ACCESO
    def validar_acceso():

        usuario = iniciar_sesion(
            correo.get().strip(),
            contrasena.get()
        )

        if usuario:

            ingresar(usuario)

        else:

            messagebox.showerror(
                "Error",
                "Correo o contraseña incorrectos."
            )

    ctk.CTkButton(
        tarjeta,
        text="INICIAR SESIÓN",
        width=350,
        height=42,
        fg_color="#2563EB",
        hover_color="#1D4ED8",
        command=validar_acceso
    ).pack(pady=(20, 10))

    # REGISTRO
    ctk.CTkButton(
        tarjeta,
        text="Crear una cuenta",
        width=350,
        fg_color="transparent",
        text_color="#2563EB",
        hover_color="#DBEAFE",
        command=registrar
    ).pack(pady=(5, 30))