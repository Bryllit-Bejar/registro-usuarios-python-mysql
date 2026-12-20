import unittest

from negocio.validaciones import (
    validar_nombre,
    validar_correo,
    validar_contrasena
)


class TestValidaciones(unittest.TestCase):

    def test_nombre_valido(self):
        self.assertTrue(validar_nombre("Carlos"))

    def test_nombre_vacio(self):
        self.assertFalse(validar_nombre(""))

    def test_correo_valido(self):
        self.assertTrue(validar_correo("carlos@gmail.com"))

    def test_correo_invalido(self):
        self.assertFalse(validar_correo("carlos@gmail"))

    def test_contrasena_valida(self):
        self.assertTrue(validar_contrasena("12345678"))

    def test_contrasena_corta(self):
        self.assertFalse(validar_contrasena("123"))


if __name__ == "__main__":
    unittest.main()