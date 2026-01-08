def verificar_edad():
    print("\n*** VERIFICADOR DE EDAD ***\n")

    #Poner nombre
    nombre = input("¿Como te llamas?")

    #Validad que el nombre no este vacio
    if nombre.strip() == "":
        print("Error: Debes ingresar un nombre")
        return
    
    #Pedir edad con validacion
    try: 
        edad = int(input("¿Cuantos años tienes?"))

        #Validar edad razonable
        if edad < 0:
            print("Error: La edad no puede ser negativa")
        elif edad > 120:
            print("Error: Edad no valida")
        elif edad >= 18:
            print(f"\n ¡Bienvenido {nombre}!")
            print(f"Tienes {edad} años y eres mayor de edad.")
        else:
            años_faltan = 18 - edad
            print(f"\n Lo siento {nombre}, eres muy joven.")
            print(f"Te faltan {años_faltan} año(s) para ser mayor de edad.")

    except ValueError:
        print("Error: Debes ingresar un numero valido")

#Ejecutar el programa
verificar_edad()

#Preguntar si quiere verificar a alguien mas
while True: 
    respuesta = input("\n ¿Quieres verificar a otra persona? (si/no): ")
    if respuesta.lower() == "si":
        verificar_edad()
    else:
        print("¡Hasta pronto!")
        break