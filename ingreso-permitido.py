#solicitar al usuario que ingrese la edad del cliente
edad = int(input("Ingrese la edad del cliente: "))

#Verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca.

permitido = True if edad >= 18 else False

# mostrar un mensaje indicando si el cliente puede ingresar o no.
if permitido:
    print("El cliente puede ingresar a la discoteca.")
else:
    print("Lo sentimos mucho, el cliente no puede ingresar a la discoteca.")

