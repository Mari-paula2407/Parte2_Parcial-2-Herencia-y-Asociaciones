from modelo.cliente import Cliente
from modelo.factura import Factura
from modelo.control_plagas import ControlPlagas
from modelo.fertilizante import Fertilizante
from modelo.antibiotico import Antibiotico

from crud.tienda import Tienda

# Crear tienda
tienda = Tienda()

# Crear cliente
cliente1 = Cliente("Maria Paula", "123")

# Crear productos
plaga = ControlPlagas(
    "ICA001",
    "Mata Gusanos",
    "15 dias",
    50000,
    "20 dias"
)

fertilizante = Fertilizante(
    "ICA002",
    "FertiMax",
    "30 dias",
    80000,
    "2026-05-10"
)

antibiotico = Antibiotico(
    "AntibioVac",
    "500Kg",
    "Bovinos",
    120000
)

# Crear factura
factura1 = Factura("2026-05-11")

factura1.agregar_producto(plaga)
factura1.agregar_producto(fertilizante)
factura1.agregar_producto(antibiotico)

# Asociar factura a cliente
cliente1.agregar_factura(factura1)

# Agregar cliente a tienda
tienda.agregar_cliente(cliente1)

# Buscar cliente
tienda.buscar_por_cedula("123")