from abc import abstractmethod
from modelos.entidad import Entidad


class Servicio(Entidad):

    def __init__(self, id_entidad, nombre):
        super().__init__(id_entidad)

        if not nombre or not nombre.strip():
            raise ValueError("El nombre del servicio no puede estar vacío.")

        self._nombre = nombre

    @abstractmethod
    def validar_parametros(self, duracion, recursos):
        pass

    @abstractmethod
    def calcular_costo(self, duracion, recursos):
        pass

    @abstractmethod
    def mostrar_descripcion(self):
        pass