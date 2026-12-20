class Usuario:

    def __init__(
        self,
        id_usuario,
        nombre,
        correo,
        contrasena,
        rol,
        fecha_registro
    ):

        self.id_usuario = id_usuario
        self.nombre = nombre
        self.correo = correo
        self.contrasena = contrasena
        self.rol = rol
        self.fecha_registro = fecha_registro