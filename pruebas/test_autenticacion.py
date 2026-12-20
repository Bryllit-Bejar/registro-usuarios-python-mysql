import unittest

from negocio.usuario_negocio import proteger_contrasena

from negocio.autenticacion import verificar_contrasena


class TestAutenticacion(unittest.TestCase):

    def test_contrasena_correcta(self):

        contrasena = "12345678"

        protegida = proteger_contrasena(contrasena)

        resultado = verificar_contrasena(
            contrasena,
            protegida
        )

        self.assertTrue(resultado)

    def test_contrasena_incorrecta(self):

        protegida = proteger_contrasena("12345678")

        resultado = verificar_contrasena(
            "87654321",
            protegida
        )

        self.assertFalse(resultado)


if __name__ == "__main__":
    unittest.main()