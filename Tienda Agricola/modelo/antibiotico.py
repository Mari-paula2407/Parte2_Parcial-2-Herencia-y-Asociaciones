class Antibiotico:

    def __init__(self, nombre, dosis, tipo_animal, precio):
        self.nombre = nombre
        self.dosis = dosis
        self.tipo_animal = tipo_animal
        self.precio = precio

    def mostrar_info(self):
        return f"{self.nombre} - ${self.precio}"