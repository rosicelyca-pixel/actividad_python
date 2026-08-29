user=input("Ingrese su usuario: ")
contra=int(input("Ingrese su contraseña: "))

while user!=input and contra!=123456:
    print("Sus datos son invalidos, ingrese nuevamente")
    user=input("Ingrese su usuario: ")
    contra=int(input("Ingrese su contraseña: "))
else:
    print("Bienvenido al sistema")
    