
print("Bienvenido al sistema de Registro GYM")
edad = int(input("Por favor, ingrese su edad para el registro: "))


if (0 <= edad <= 12):
    print("Lo siento, no cumple con el rango de edad minimo requerido")
    
elif edad >= 13 and edad <= 17:
    print("Usted califica a la Clase Juvenil")
    
elif edad >= 18 and edad <= 59:
    print("Usted Califica a la Clase General")
    
else:
    print("usted Califica a la Clase Senior")