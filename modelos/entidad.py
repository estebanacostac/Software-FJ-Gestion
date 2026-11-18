from abc import ABC, abstractmethod

class Entidad(ABC): # Declaramos una clase abstracta

    def __init__(self, id_entidad):
        self._id = id_entidad

    @abstractmethod
    def mostrar_informacion(self):
        pass