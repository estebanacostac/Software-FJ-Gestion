from abc import ABC, abstractmethod

class Entidad(ABC): # Declaramos una clase abstracta

    def __init__(self, id):
        self._id = id

    @abstractmethod
    def mostrar_informacion(self):
        pass