import math

#paso 1 Solicitar al usuario que ingrese el radio del circulo:
radio = float(input("Por favor, ingrese el radio del circulo: "))
#paso 2 Calcular el area del circulo utilizando la formula area = pi*(radio**2):
area = math.pi*(radio**2)
#paso 3 Mostrar al usuario el area calculada.:
print("El area del circulo con radio: ", radio, "es de: ", area)