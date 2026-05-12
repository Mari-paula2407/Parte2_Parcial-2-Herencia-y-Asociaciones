class Tienda:

    def __init__(self):
        self.clientes = []

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def buscar_por_cedula(self, cedula):

        for cliente in self.clientes:

            if cliente.cedula == cedula:

                print("\nCLIENTE ENCONTRADO")
                cliente.mostrar_facturas()
                return cliente

        print("Cliente no encontrado")
        return None