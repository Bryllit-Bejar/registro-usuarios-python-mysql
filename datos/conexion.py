import mysql.connector

from datos.configuracion import (
    HOST,
    USER,
    PASSWORD,
    DATABASE
)


def conectar():

    try:

        conexion = mysql.connector.connect(
            host=HOST,
            user=USER,
            password=PASSWORD,
            database=DATABASE
        )

        return conexion

    except mysql.connector.Error as error:

        print("Error de conexión:", error)

        return None