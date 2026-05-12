class Factura:

    def __init__(self, fecha):
        self.fecha = fecha
        self.productos = []
        self.valor_total = 0

    def agregar_producto(self, producto):

        self.productos.append(producto)

        if hasattr(producto, 'valor'):
            self.valor_total += producto.valor

        elif hasattr(producto, 'precio'):
            self.valor_total += producto.precio

    def mostrar_factura(self):

        print(f"\nFecha: {self.fecha}")
        print(f"Valor total: ${self.valor_total}")

        print("Productos:")

        for producto in self.productos:

            if hasattr(producto, 'valor'):
                print(f"- {producto.nombre} ${producto.valor}")

            else:
                print(f"- {producto.nombre} ${producto.precio}")