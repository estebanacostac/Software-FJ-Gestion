from abc import ABC, abstractmethod

class Entidad(ABC): # Declaramos una clase abstracta

    def __init__(self, id_entidad):
        self._id = id_entidad

    def obtener_id(self):
        return self._id

    @abstractmethod
    def mostrar_informacion(self):
        pass