import unittest

from pedido import Pedido
from producto import Producto


class TestPedido(unittest.TestCase):
    def test_total_dos_productos(self):
        pedido = Pedido("Carlos")
        pedido.agregar_producto(Producto("Cuaderno", 4.50))
        pedido.agregar_producto(Producto("Bolígrafo", 1.50))
        self.assertAlmostEqual(pedido.calcular_total(), 6.00)

    def test_pedido_vacio(self):
        pedido = Pedido("Lucía")
        self.assertEqual(pedido.calcular_total(), 0)
        self.assertIn("Sin productos", pedido.mostrar_resumen())

    def test_rechazo_tipo_incorrecto(self):
        pedido = Pedido("Mateo")
        with self.assertRaises(TypeError):
            pedido.agregar_producto("no es un producto")

    def test_producto_precio_invalido(self):
        with self.assertRaises(ValueError):
            Producto("Gratis", 0)
        with self.assertRaises(ValueError):
            Producto("Negativo", -10)


if __name__ == "__main__":
    unittest.main()