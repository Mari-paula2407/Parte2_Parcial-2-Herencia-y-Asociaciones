class Cliente:

    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula
        self.facturas = []

    def agregar_factura(self, factura):
        self.facturas.append(factura)

    def mostrar_facturas(self):

        print(f"\nCliente: {self.nombre}")
        print(f"Cédula: {self.cedula}")

        for factura in self.facturas:
            factura.mostrar_factura()