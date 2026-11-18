from modelos.excepciones import ClienteDuplicadoError

try:
    raise ClienteDuplicadoError("El documento ya está registrado.")

except ClienteDuplicadoError as error:
    print(f"Error: {error}")