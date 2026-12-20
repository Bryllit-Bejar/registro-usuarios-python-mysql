import hashlib
import os

from negocio.validaciones import (
    validar_nombre,
    validar_correo,
    validar_contrasena
)

from datos.usuario_dao import (
    registrar_usuario,
    buscar_usuario,
    buscar_usuario_por_id,
    actualizar_usuario,
    actualizar_contrasena
)

from negocio.autenticacion import verificar_contrasena


# ==========================================
# PROTEGER CONTRASEÑA
# ==========================================

def proteger_contrasena(contrasena):

    salt = os.urandom(16)

    clave = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode(),
        salt,
        100000
    )

    return salt.hex() + ":" + clave.hex()


# ==========================================
# REGISTRAR USUARIO
# ==========================================

def registrar(nombre, correo, contrasena):

    nombre = nombre.strip()
    correo = correo.strip()

    if not validar_nombre(nombre):

        print("El nombre es obligatorio.")

        return False

    if not validar_correo(correo):

        print("El correo no es válido.")

        return False

    if not validar_contrasena(contrasena):

        print("La contraseña debe tener mínimo 8 caracteres.")

        return False

    if buscar_usuario(correo):

        print("El correo ya está registrado.")

        return False

    contrasena_segura = proteger_contrasena(
        contrasena
    )

    resultado = registrar_usuario(
        nombre,
        correo,
        contrasena_segura
    )

    return resultado


# ==========================================
# MODIFICAR PERFIL
# ==========================================

def modificar_perfil(id_usuario, nombre, correo):

    nombre = nombre.strip()
    correo = correo.strip()

    if not validar_nombre(nombre):

        print("El nombre es obligatorio.")

        return False

    if not validar_correo(correo):

        print("El correo no es válido.")

        return False

    # COMPROBAR SI EL CORREO YA EXISTE

    usuario_existente = buscar_usuario(correo)

    if usuario_existente is not None:

        if usuario_existente[0] != id_usuario:

            print("El correo ya está registrado.")

            return False

    resultado = actualizar_usuario(
        id_usuario,
        nombre,
        correo
    )

    return resultado


# ==========================================
# CAMBIAR CONTRASEÑA
# ==========================================

def cambiar_contrasena(id_usuario, actual, nueva):

    # VALIDAR NUEVA CONTRASEÑA

    if not validar_contrasena(nueva):

        print("La contraseña debe tener mínimo 8 caracteres.")

        return False

    # BUSCAR USUARIO

    usuario = buscar_usuario_por_id(id_usuario)

    if usuario is None:

        print("Usuario no encontrado.")

        return False

    # COMPROBAR CONTRASEÑA ACTUAL

    if not verificar_contrasena(
        actual,
        usuario[3]
    ):

        print("La contraseña actual es incorrecta.")

        return False

    # PROTEGER NUEVA CONTRASEÑA

    contrasena_segura = proteger_contrasena(
        nueva
    )

    # GUARDAR NUEVA CONTRASEÑA

    resultado = actualizar_contrasena(
        id_usuario,
        contrasena_segura
    )

    return resultado