import unittest
from decimal import Decimal

from usuario import Usuario
from cuenta import Cuenta
from movimiento import Movimiento
from categoria import Categoria
from presupuesto import Presupuesto


class TestUsuario(unittest.TestCase):

    def test_datos_usuario(self):
        usuario = Usuario(1, "Carlos", "carlos@gmail.com", "12345")
        self.assertEqual(usuario.obtener_datos()["nombre"], "Carlos")

    def test_contrasena_correcta(self):
        usuario = Usuario(1, "Carlos", "carlos@gmail.com", "12345")
        self.assertTrue(usuario.verificar_contrasena("12345"))

    def test_contrasena_incorrecta(self):
        usuario = Usuario(1, "Carlos", "carlos@gmail.com", "12345")
        self.assertFalse(usuario.verificar_contrasena("54321"))


class TestCuenta(unittest.TestCase):

    def test_depositar(self):
        cuenta = Cuenta(1, "Ahorros", 100000)
        cuenta.depositar(50000)
        self.assertEqual(cuenta.consultar_saldo(), Decimal("150000"))

    def test_retirar(self):
        cuenta = Cuenta(1, "Ahorros", 100000)
        cuenta.retirar(30000)
        self.assertEqual(cuenta.consultar_saldo(), Decimal("70000"))

    def test_saldo_insuficiente(self):
        cuenta = Cuenta(1, "Ahorros", 10000)
        with self.assertRaises(ValueError):
            cuenta.retirar(20000)


class TestMovimiento(unittest.TestCase):

    def test_crear_movimiento(self):
        movimiento = Movimiento(
            1, "ingreso", 50000, "Salario", 1, 1
        )
        self.assertEqual(
            movimiento.obtener_detalles()["tipo"], "ingreso"
        )

    def test_tipo_invalido(self):
        with self.assertRaises(ValueError):
            Movimiento(1, "otro", 50000, "Prueba", 1, 1)


class TestCategoria(unittest.TestCase):

    def test_crear_categoria(self):
        categoria = Categoria(1, "Alimentacion", "gasto")
        self.assertEqual(categoria.obtener_nombre(), "Alimentacion")

    def test_tipo_invalido(self):
        with self.assertRaises(ValueError):
            Categoria(1, "Prueba", "otro")


class TestPresupuesto(unittest.TestCase):

    def test_registrar_gasto(self):
        presupuesto = Presupuesto(1, 1, 500000)
        presupuesto.registrar_gasto(100000)
        self.assertEqual(
            presupuesto.consultar_disponible(), Decimal("400000")
        )

    def test_presupuesto_excedido(self):
        presupuesto = Presupuesto(1, 1, 500000)
        resultado = presupuesto.registrar_gasto(600000)
        self.assertEqual(resultado, "Presupuesto excedido.")


if __name__ == "__main__":
    unittest.main()