from datos.conexion import conectar
from mysql.connector import Error

# REGISTRAR USUARIO
def registrar_usuario(nombre, correo, contrasena):

    conexion = conectar()

    if conexion is None:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        sql = """
        INSERT INTO usuarios (nombre, correo, contrasena)
        VALUES (%s, %s, %s)
        """

        valores = (nombre, correo, contrasena)

        cursor.execute(sql, valores)

        conexion.commit()

        return True

    except Error as error:

        conexion.rollback()
        print("Error al registrar:", error)

        return False

    finally:

        if cursor:
            cursor.close()

        conexion.close()


# BUSCAR USUARIO POR CORREO
def buscar_usuario(correo):

    conexion = conectar()

    if conexion is None:
        return None

    cursor = None

    try:
        cursor = conexion.cursor()

        sql = """
        SELECT id_usuario, nombre, correo,
               contrasena, rol, fecha_registro
        FROM usuarios
        WHERE correo = %s
        """

        cursor.execute(sql, (correo,))

        return cursor.fetchone()

    except Error as error:

        print("Error al buscar:", error)

        return None

    finally:

        if cursor:
            cursor.close()

        conexion.close()


# ==========================================
# BUSCAR USUARIO POR ID
# ==========================================
def buscar_usuario_por_id(id_usuario):

    conexion = conectar()

    if conexion is None:
        return None

    cursor = None

    try:

        cursor = conexion.cursor()

        sql = """
        SELECT id_usuario, nombre, correo,
               contrasena, rol, fecha_registro
        FROM usuarios
        WHERE id_usuario = %s
        """

        cursor.execute(sql, (id_usuario,))

        return cursor.fetchone()

    except Error as error:

        print("Error al buscar usuario:", error)

        return None

    finally:

        if cursor:
            cursor.close()

        conexion.close()


# ==========================================
# ACTUALIZAR CONTRASEÑA
# ==========================================

def actualizar_contrasena(id_usuario, contrasena):

    conexion = conectar()

    if conexion is None:
        return False

    cursor = None

    try:

        cursor = conexion.cursor()

        sql = """
        UPDATE usuarios
        SET contrasena = %s
        WHERE id_usuario = %s
        """

        cursor.execute(
            sql,
            (contrasena, id_usuario)
        )

        conexion.commit()

        return cursor.rowcount > 0

    except Exception as error:

        print("Error al actualizar contraseña:", error)

        return False

    finally:

        if cursor:
            cursor.close()

        conexion.close()


# LISTAR USUARIOS
def listar_usuarios():

    conexion = conectar()

    if conexion is None:
        return []

    cursor = None

    try:
        cursor = conexion.cursor()

        sql = """
        SELECT id_usuario, nombre, correo, rol, fecha_registro
        FROM usuarios
        ORDER BY id_usuario ASC
        """

        cursor.execute(sql)

        return cursor.fetchall()

    except Error as error:

        print("Error al listar:", error)

        return []

    finally:

        if cursor:
            cursor.close()

        conexion.close()


# ACTUALIZAR USUARIO
def actualizar_usuario(id_usuario, nombre, correo):

    conexion = conectar()

    if conexion is None:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        sql = """
        UPDATE usuarios
        SET nombre = %s, correo = %s
        WHERE id_usuario = %s
        """

        valores = (nombre, correo, id_usuario)

        cursor.execute(sql, valores)

        conexion.commit()

        return cursor.rowcount > 0

    except Error as error:

        conexion.rollback()
        print("Error al actualizar:", error)

        return False

    finally:

        if cursor:
            cursor.close()

        conexion.close()


# ACTUALIZAR PERFIL PERSONAL
def actualizar_perfil(id_usuario, nombre, correo):

    return actualizar_usuario(
        id_usuario,
        nombre,
        correo
    )


# CAMBIAR CONTRASEÑA
def actualizar_contrasena(id_usuario, contrasena):

    conexion = conectar()

    if conexion is None:
        return False

    cursor = None

    try:

        cursor = conexion.cursor()

        sql = """
        UPDATE usuarios
        SET contrasena = %s
        WHERE id_usuario = %s
        """

        cursor.execute(
            sql,
            (contrasena, id_usuario)
        )

        conexion.commit()

        return cursor.rowcount > 0

    except Error as error:

        conexion.rollback()
        print("Error al cambiar contraseña:", error)

        return False

    finally:

        if cursor:
            cursor.close()

        conexion.close()


# ELIMINAR USUARIO
def eliminar_usuario(id_usuario):

    conexion = conectar()

    if conexion is None:
        return False

    cursor = None

    try:
        cursor = conexion.cursor()

        sql = """
        DELETE FROM usuarios
        WHERE id_usuario = %s
        """

        cursor.execute(sql, (id_usuario,))

        conexion.commit()

        return cursor.rowcount > 0

    except Error as error:

        conexion.rollback()
        print("Error al eliminar:", error)

        return False

    finally:

        if cursor:
            cursor.close()

        conexion.close()