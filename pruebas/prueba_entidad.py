from modelos.entidad import Entidad


class Cliente(Entidad):

    def mostrar_informacion(self):
        return f"Identificador del cliente: {self._id}"


cliente = Cliente("C001")

print(cliente.mostrar_informacion())