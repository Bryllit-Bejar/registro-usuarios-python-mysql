import customtkinter as ctk
from tkinter import messagebox

from negocio.usuario_negocio import registrar


def mostrar_registro(contenido, volver):

    for elemento in contenido.winfo_children():
        elemento.destroy()

    tarjeta = ctk.CTkFrame(
        contenido,
        fg_color="white",
        corner_radius=18
    )

    tarjeta.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    ctk.CTkLabel(
        tarjeta,
        text="Crear una cuenta",
        font=("Arial", 25, "bold"),
        text_color="#172554"
    ).pack(pady=(30, 10))

    ctk.CTkLabel(
        tarjeta,
        text="Complete los siguientes datos",
        text_color="#64748B"
    ).pack(pady=(0, 20))

    # NOMBRE
    nombre = ctk.CTkEntry(
        tarjeta,
        width=350,
        height=40,
        placeholder_text="Nombre completo"
    )

    nombre.pack(pady=8)

    # CORREO
    correo = ctk.CTkEntry(
        tarjeta,
        width=350,
        height=40,
        placeholder_text="Correo electrónico"
    )

    correo.pack(pady=8)

    # CONTRASEÑA
    contrasena = ctk.CTkEntry(
        tarjeta,
        width=350,
        height=40,
        show="*",
        placeholder_text="Mínimo 8 caracteres"
    )

    contrasena.pack(pady=8)

    # GUARDAR
    def guardar():

        resultado = registrar(
            nombre.get(),
            correo.get(),
            contrasena.get()
        )

        if resultado:

            messagebox.showinfo(
                "Registro exitoso",
                "Usuario registrado correctamente."
            )

            volver()

        else:

            messagebox.showerror(
                "Error",
                "No se pudo registrar. Revisa los datos."
            )

    ctk.CTkButton(
        tarjeta,
        text="REGISTRAR USUARIO",
        width=350,
        height=42,
        fg_color="#2563EB",
        command=guardar
    ).pack(pady=20)

    ctk.CTkButton(
        tarjeta,
        text="Volver",
        fg_color="transparent",
        text_color="#2563EB",
        command=volver
    ).pack(pady=(0, 25))