numero1 = float(input("introduce su primer digito: "))
numero2 = float(input("introduce su segundo digito: "))

operacion = input("que operacion vas a hacer??? (+, -, *, /): ")

print(f"operacion seleccionada: {operacion}")

print(numero1)
print(numero2)

resultado = None

if operacion == "*":
    resultado = numero1 * numero2

elif operacion == "+":
    resultado = numero1 + numero2

elif operacion == "-":
    resultado = numero1 - numero2

elif operacion == "/":
    if numero2 == 0:
        print("No se puede dividir entre 0")
    else:
        resultado = numero1 / numero2

else:
    print("operacion no valida")

if resultado is not None:
    print(f"El resultado es (.-.): {resultado}")

  #ya termine ptooo
#Prueba de git