import re

# VALIDAR NOMBRE
def validar_nombre(nombre):

    if not nombre or nombre.strip() == "":
        return False

    if len(nombre.strip()) < 2:
        return False

    return True


# VALIDAR CORREO
def validar_correo(correo):

    patron = r"^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$"

    if not correo:
        return False

    if re.match(patron, correo) is None:
        return False

    return True


# VALIDAR CONTRASEÑA
def validar_contrasena(contrasena):

    if not contrasena:
        return False

    if len(contrasena) < 8:
        return False

    return True