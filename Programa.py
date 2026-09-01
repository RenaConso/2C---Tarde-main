def informacion():
    print('Bienvenido al programa de registros de ventas "ClubManager", a continuacion ingrese la informacion solicitada para comenzar a registrar sus ventas.')
    print("--- Ingreso de datos ---")

#Funcion registrar publica
def numvendedor():
    numVendedor = int(input("Ingrese su número de vendedor (entre 100 y 200): "))
    while numVendedor < 100 or numVendedor > 200:
        print("ERROR! | NÚMERO FUERA DE RANGO: Asegurese de que su numero sea valido (entre 100 y 200). Intente nuevamente:")
        numVendedor = int(input("Ingrese su número de vendedor (entre 100 y 200): "))
    return numVendedor
    #hacer funcion para que si se repite el numero de vendedor añadir a ese espacio de la matriz lo que vendio

#Funcion q vas a vender
def venta():
    print("- Opciones de venta:")
    print(" 1) Vender una entrada")
    print(" 2) Vender una mesa")
    print(' 3) Reservar "free"')
    venta = int(input('Ingrese su opción: '))
    while venta < 1 or venta > 3:
        print("ERROR! | NÚMERO FUERA DE RANGO: Asegurese de que su numero sea valido (1, 2 o 3). Intente nuevamente:")
        venta = int(input('Ingrese su opción: '))
    return venta

#Funcion entrada
def entrada():
    cantidad = int(input("Ingrese la cantidad de entradas. (Min: 1, Max: 9): "))
    while cantidad < 1 or cantidad >= 10:
        print("ERROR! | CANTIDAD FUERA DE RANGO: Asegurese de que su numero sea valido (entre 1 y 9). Intente nuevamente:")
        cantidad = int(input("Ingrese la cantidad de entradas: "))

    cont = 0
    while cont != cantidad:
        cont = cont + 1

        print("Opciones de entrada:")
        print("1) Entrada para mujer")
        print("2) Entrada para hombre")
        genero = int(input("Ingrese su opcion: "))

        while genero != 1 and genero != 2:
            print("ERROR! | NÚMERO FUERA DE RANGO: Asegurese de que su numero sea valido (1 o 2). Intente nuevamente:")
            genero = int(input("Ingrese su opcion: "))

        if genero == 1:
            print("Valor de entrada (M): $10.000")
        else:
            print("Valor de entrada (H): $12.000")

        consumo = int(input('Ingrese "0" si no quiere consumición. Ingrese "1" si quiere consumición: '))
        while consumo != 0 and consumo != 1:
            print("ERROR, NÚMERO FUERA DE RANGO")
            consumo = int(input('Ingrese "0" si no quiere consumición. Ingrese "1" si quiere consumición: '))

        if consumo == 1:
            print("Se agrego consumición.")
            # ir a funcion consumo
        else:
            print("No se agrego consumición.")
            print('NP | No se agrego consumición.')
            

        # aqui instruccion #guardar en la matriz / para el total vendido y el num de vendedor

    return cantidad

#Programa Principal
informacion()
num_vendedor = numvendedor()
opcion_venta = venta()
if opcion_venta == 1:
    print("Seleccion: VENDER UNA ENTRADA")
elif opcion_venta == 2:
    print("Seleccion: VENDER UNA MESA")
else:
    print('Seleccion: RESERVAR "FREE"')

