import hashlib
import hmac

from datos.usuario_dao import buscar_usuario

# VERIFICAR CONTRASEÑA
def verificar_contrasena(contrasena, contrasena_guardada):

    try:
        salt, clave_guardada = contrasena_guardada.split(":")

        clave = hashlib.pbkdf2_hmac(
            "sha256",
            contrasena.encode("utf-8"),
            bytes.fromhex(salt),
            100000
        )

        return hmac.compare_digest(
            clave.hex(),
            clave_guardada
        )

    except (ValueError, TypeError, AttributeError):
        return False

# INICIAR SESIÓN
def iniciar_sesion(correo, contrasena):

    if not correo or not contrasena:
        return None

    correo = correo.strip().lower()

    usuario = buscar_usuario(correo)

    if usuario is None:
        return None

    if verificar_contrasena(contrasena, usuario[3]):

        return usuario

    return None