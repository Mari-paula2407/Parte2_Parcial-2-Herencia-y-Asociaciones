import unittest

from modelo.cliente import Cliente
from modelo.factura import Factura
from modelo.control_plagas import ControlPlagas

class TestSistema(unittest.TestCase):

    def test_cliente(self):

        cliente = Cliente("Juan", "111")

        self.assertEqual(cliente.nombre, "Juan")
        self.assertEqual(cliente.cedula, "111")

    def test_factura(self):

        factura = Factura("2026-05-11")

        producto = ControlPlagas(
            "ICA001",
            "Producto",
            "15 dias",
            10000,
            "20 dias"
        )

        factura.agregar_producto(producto)

        self.assertEqual(factura.valor_total, 10000)

    def test_relacion_cliente_factura(self):

        cliente = Cliente("Ana", "222")

        factura = Factura("2026-05-11")

        cliente.agregar_factura(factura)

        self.assertEqual(len(cliente.facturas), 1)

if __name__ == '__main__':
    unittest.main()