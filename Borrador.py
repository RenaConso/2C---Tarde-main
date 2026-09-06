# ÍNDICES DE COLUMNAS 
COL_MESA = 0
COL_VENDEDOR = 1
COL_CLIENTE = 2
COL_MONTO = 3
COL_CANT_PERSONAS = 4
COL_CONSUMICION = 5


# FUNCIONES DE INGRESO Y VALIDACIÓN

def numvendedor():
    numVendedor = int(input("Ingrese su número de vendedor (entre 100 y 200): "))
    while numVendedor < 100 or numVendedor > 200:
        print("ERROR! | NÚMERO FUERA DE RANGO: Asegurese de que su numero sea valido (entre 100 y 200). Intente nuevamente:")
        numVendedor = int(input("Ingrese su número de vendedor (entre 100 y 200): "))
    return numVendedor

def consumoo():
    precio_consumo = int(input("Ingrese el precio en consumición que desea abonar: "))
    while precio_consumo < 10000:
        print("ERROR! | PRECIO FUERA DE RANGO: Asegurese de que su precio sea valido (mayor o igual a $10000). Intente nuevamente:")
        precio_consumo = int(input("Ingrese el precio en consumición que desea abonar: "))
    return precio_consumo

def entrada(matriz, num_vendedor):
    print("- VENTA DE ENTRADAS GENERALES - ")
    cantidad = int(input("Ingrese la cantidad de entradas a vender (-1 para terminar): "))

    while cantidad != -1:
        while (cantidad < 1 or cantidad >= 10) and cantidad != -1:
            print("ERROR! | CANTIDAD FUERA DE RANGO: Asegurese de que su numero sea valido (entre 1 y 9). (-1 para terminar) Intente nuevamente:")
            cantidad = int(input("Ingrese la cantidad de entradas (-1 para terminar): "))

        if cantidad != -1:
            for i in range(cantidad):
                print("- Registrando Entrada - ")
                cliente = input("Nombre del cliente: ")

                print("Ocpciones de entrada:")
                print("1) Entrada para mujer")
                print("2) Entrada para hombre")
                moh = int(input('Ingrese su opcion:'))
                while moh < 1 or moh > 2:
                    print("ERROR! | NÚMERO FUERA DE RANGO: Asegurese de que su numero sea valido (1 o 2). Intente nuevamente:")
                    moh = int(input('Ingrese su opcion, (1) para mujer / (2) para hombre: '))

                if moh==1:
                     monto_entrada = 10000
                else:
                    monto_entrada = 20000

                print("Opciones de consumición:")
                print("0) Sin consumición")
                print("1) Con consumición")
                consumo_eleccion = int(input("Ingrese su opcion: "))
                while consumo_eleccion < 0 or consumo_eleccion > 1:
                    print("ERROR! | NÚMERO FUERA DE RANGO: Asegurese de que su numero sea valido (0 o 1). Intente nuevamente:")
                    consumo_eleccion = int(input("Ingrese su opcion: "))

                monto_consumo = 0
                if consumo_eleccion == 1:
                    monto_consumo = consumoo()

                fila = [0, num_vendedor, cliente, monto_entrada + monto_consumo, 1, monto_consumo]
                matriz.append(fila)
                print("Venta registrada con éxito!")

            cantidad = int(input("Ingrese la cantidad de entradas para una nueva venta (-1 para terminar): "))

def mesa(matriz, num_vendedor):
    print("- VENTA DE MESAS VIP - ")
    num_mesa = int(input("Ingrese el número de mesa (1 a 50): "))
    while num_mesa < 1 or num_mesa > 50:
        print("ERROR! | NÚMERO DE MESA INVÁLIDO: Asegurese de que su numero sea valido (entre 1 y 50). Intente nuevamente:")
        num_mesa = int(input("Ingrese el número de mesa (1 a 50): "))

    cliente = input("Nombre del titular de la mesa: ")

    cant_personas = int(input("Cantidad de personas para la mesa (Máx - 10): "))
    while cant_personas < 1 or cant_personas > 10:
        print("ERROR! | CANTIDAD FUERA DE RANGO: Asegurese de que su numero sea valido (entre 1 y 10). Intente nuevamente:")
        cant_personas = int(input("Cantidad de personas para la mesa (Máx - 10): "))

    monto_mesa = float(input("Ingrese el costo total de la reserva de la mesa (Min - $50000): "))
    while monto_mesa < 50000:
        print("ERROR! | COSTO FUERA DE RANGO: Asegurese de que su costo sea valido (mayor o igual a $50000). Intente nuevamente:")
        monto_mesa = float(input("Ingrese el costo total de la reserva de la mesa (Min - $50000): "))

    monto_consumo = consumoo()

    fila = [num_mesa, num_vendedor, cliente, monto_mesa + monto_consumo, cant_personas, monto_consumo]
    matriz.append(fila)
    print("Mesa VIP registrada con éxito!")


def free(matriz, num_vendedor):
    print("- RESERVA DE FREES -")
    cantidad = int(input('Ingrese la cantidad de "frees" a reservar (Máx - 3): '))
    while cantidad <= 0 or cantidad > 3:
        print("ERROR! | CANTIDAD FUERA DE RANGO: Asegurese de que su numero sea valido (entre 1 y 3). Intente nuevamente:")
        cantidad = int(input('Ingrese la cantidad de "frees" a reservar (Máx - 3): '))

    cliente = input('Nombre del cliente para la reserva de "Free": ')

    fila = [0, num_vendedor, cliente, 0.0, cantidad, 0.0]
    matriz.append(fila)
    print('"Free" registrado a nombre de', cliente, 'con costo $0.')


def venta(matriz, num_vendedor):
    opcion = -1
    while opcion != 0:
        print(" - MENÚ DE OPERACIONES - ")
        print("1. Vender Entrada General")
        print("2. Vender Mesa VIP")
        print('3. Reservar "Free"')
        print("0. Finalizar")

        opcion = int(input("Ingrese opción (1, 2, 3 o 0 para salir): "))
        while opcion < 0 or opcion > 3:
            print("ERROR! | NÚMERO FUERA DE RANGO: Asegurese de que su numero sea valido (0, 1, 2 o 3). Intente nuevamente:")
            opcion = int(input("Ingrese opción (1, 2, 3 o 0 para salir): "))

        if opcion == 1:
            entrada(matriz, num_vendedor)
        elif opcion == 2:
            mesa(matriz, num_vendedor)
        elif opcion == 3:
            free(matriz, num_vendedor)


# VISTAS Y REPORTES
def mostrar_matriz(matriz):
    print("MUESTRA DE VENTAS ACUMULADAS")

    if len(matriz) == 0:
        print("La matriz está vacía. No hay registros cargados.")
    else:
        print(f"{'MESA':<6} {'VENDEDOR':<10} {'CLIENTE':<12} {'MONTO':<10} {'CANT_PERS':<11} {'CONSUMICION':<11}")
        for fila in matriz:
            print(f"{fila[COL_MESA]:<6} {fila[COL_VENDEDOR]:<10} {fila[COL_CLIENTE]:<12} {fila[COL_MONTO]:<10} {fila[COL_CANT_PERSONAS]:<11} {fila[COL_CONSUMICION]:<11}")


# PROGRAMA PRINCIPAL

def main():
    matriz_ventas = []

    print("CLUB MANAGER - SISTEMA DE RRPP")
    print('Bienvenido al programa de registros de ventas "ClubManager", a continuacion ingrese la informacion solicitada para comenzar a registrar sus ventas.')
    print("--- Ingreso de datos ---")

    vendedor_actual = numvendedor()
    venta(matriz_ventas, vendedor_actual)
    mostrar_matriz(matriz_ventas)
main()

