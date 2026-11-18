from modelos.cliente import Cliente
from modelos.excepciones import DatosInvalidosError

try:
    cliente = Cliente(
        "C001",
        "123456789",
        "Carlos Pérez",
        "carlos@gmail.com",
        "3001234567"
    )

    print(cliente.mostrar_informacion())

except DatosInvalidosError as error:
    print(f"Error al crear cliente: {error}")