print("Bienvenido al Sistema de Entradas del Cine")
edad = int(input("Ingrese su edad para poder acceder :"))

if (0 <= edad <= 11):
    print("[Precio de Menor de edad] Valor de Entrada: $8000")
    
elif (12 <= edad <= 59):
    print("[Precio Regular] Valor de entrada: $12000")
    
elif (edad >= 60):
    print("[Precio de Adulto Mayor] Valor de entrada: $9000")