# PROYECTO FINAL - BOLETERIA DE CINE

nombres_funciones = ["Aventura", "Comedia", "Misterio"]
precios = [16000, 14000, 18000]

TOTAL_PUESTOS = 12
DESCUENTO = 0.15

sillas = [[0] * 12, [0] * 12, [0] * 12]

# Una posicion en cada lista = una compra
ids = []
clientes = []
funciones = []
puestos_compras = []
cargos = []
subtotales = []
descuentos = []
totales = []

siguiente_id = 1
opcion = ""

while opcion != "7":

    print("\n=======================================")
    print("          BOLETERIA DE CINE")
    print("=======================================")
    print("1. Mostrar funciones y puestos disponibles")
    print("2. Registrar una compra")
    print("3. Consultar compras")
    print("4. Modificar nombre del cliente")
    print("5. Cancelar una compra")
    print("6. Mostrar resumen general")
    print("7. Salir")
    print("=======================================")

    opcion = input("Seleccione una opcion: ").strip()

    # 1. MOSTRAR FUNCIONES Y PUESTOS
    if opcion == "1":

        print("\n========== FUNCIONES DISPONIBLES ==========")

        for f in range(3):
            libres = sillas[f].count(0)

            print("\n" + str(f + 1) + ". " + nombres_funciones[f])
            print("   Precio: $" + str(precios[f]))
            print("   Puestos disponibles: " + str(libres))

            for p in range(TOTAL_PUESTOS):
                if sillas[f][p] != 0:
                    print("[X]", end=" ")
                else:
                    print("[" + str(p + 1) + "]", end=" ")
                if (p + 1) % 4 == 0:
                    print()

        print("\n[X] = Ocupado")

    # 2. REGISTRAR UNA COMPRA
    elif opcion == "2":

        print("\n========== REGISTRAR COMPRA ==========")

        cliente = input("Nombre del cliente: ").strip()
        while cliente == "":
            print("El nombre no puede estar vacio.")
            cliente = input("Nombre del cliente: ").strip()

        # Elegir la funcion
        print()
        for i in range(3):
            print(str(i + 1) + ". " + nombres_funciones[i] + " - $" + str(precios[i]))

        texto = input("Seleccione una funcion (1-3): ")
        while not texto.isdigit() or int(texto) < 1 or int(texto) > 3:
            print("Error: seleccione una funcion valida (1-3).")
            texto = input("Seleccione una funcion (1-3): ")
        f = int(texto) - 1

        # Mostrar puestos de esa funcion
        print("\n========== PUESTOS ==========")
        libres = sillas[f].count(0)
        for p in range(TOTAL_PUESTOS):
            if sillas[f][p] != 0:
                print("[X]", end=" ")
            else:
                print("[" + str(p + 1) + "]", end=" ")
            if (p + 1) % 4 == 0:
                print()
        print("[X] = Ocupado")

        # Cantidad de entradas
        texto = input("\nCantidad de entradas (1-12): ")
        while not texto.isdigit() or int(texto) < 1 or int(texto) > TOTAL_PUESTOS:
            print("La cantidad debe ser un numero entero entre 1 y 12.")
            texto = input("Cantidad de entradas (1-12): ")
        cantidad = int(texto)

        if cantidad > libres:
            print("No hay suficientes puestos disponibles.")
            continue

        # Elegir los puestos
        puestos = []
        for i in range(cantidad):
            while True:
                texto = input("Seleccione el puesto " + str(i + 1) + ": ")
                if not texto.isdigit() or int(texto) < 1 or int(texto) > TOTAL_PUESTOS:
                    print("Ingrese un numero entero entre 1 y 12.")
                elif sillas[f][int(texto) - 1] != 0 or int(texto) in puestos:
                    print("Este puesto ya esta ocupado o seleccionado.")
                else:
                    puestos.append(int(texto))
                    break

        # Cargo adicional (decimal)
        while True:
            try:
                cargo = float(input("\nCargo adicional por entrada (puede ser 0): $"))
                if cargo >= 0:
                    break
                print("El valor no puede ser negativo.")
            except ValueError:
                print("Ingrese un valor decimal valido.")

        # Calculos
        subtotal = (precios[f] + cargo) * cantidad
        descuento = 0
        if cantidad >= 4:
            descuento = subtotal * DESCUENTO
        total = subtotal - descuento

        # Guardar la compra
        ids.append(siguiente_id)
        clientes.append(cliente)
        funciones.append(f)
        puestos_compras.append(puestos)
        cargos.append(cargo)
        subtotales.append(subtotal)
        descuentos.append(descuento)
        totales.append(total)

        # Marcar los puestos como ocupados con el codigo de la compra
        for puesto in puestos:
            sillas[f][puesto - 1] = siguiente_id

        print("\n========== COMPRA REGISTRADA ==========")
        print("Codigo de compra: " + str(siguiente_id))
        print("Cliente: " + cliente)
        print("Funcion: " + nombres_funciones[f])
        print("Puestos: " + str(puestos))
        print("Cantidad de entradas: " + str(cantidad))
        print("Precio por entrada: $" + str(precios[f]))
        print("Cargo adicional por entrada: $" + str(cargo))
        print("Subtotal: $" + str(subtotal))
        print("Descuento: $" + str(descuento))
        print("TOTAL: $" + str(total))

        siguiente_id = siguiente_id + 1

    # 3. CONSULTAR COMPRAS
    elif opcion == "3":

        print("\n========== CONSULTAR COMPRAS ==========")

        if len(ids) == 0:
            print("No existen compras registradas.")
        else:
            nombre = input("Nombre del cliente (Enter para mostrar todas): ").strip()
            encontradas = 0

            for i in range(len(ids)):
                if nombre.lower() in clientes[i].lower():
                    encontradas = encontradas + 1
                    print("\n--------------------------------")
                    print("Codigo de compra: " + str(ids[i]))
                    print("Cliente: " + clientes[i])
                    print("Funcion: " + nombres_funciones[funciones[i]])
                    print("Puestos: " + str(puestos_compras[i]))
                    print("Cantidad de entradas: " + str(len(puestos_compras[i])))
                    print("Cargo adicional por entrada: $" + str(cargos[i]))
                    print("Subtotal: $" + str(subtotales[i]))
                    print("Descuento: $" + str(descuentos[i]))
                    print("TOTAL: $" + str(totales[i]))

            if encontradas == 0:
                print("No se encontraron compras para ese cliente.")

    # 4. MODIFICAR NOMBRE DEL CLIENTE
    elif opcion == "4":

        print("\n========== MODIFICAR CLIENTE ==========")

        if len(ids) == 0:
            print("No existen compras registradas.")
        else:
            texto = input("Ingrese el codigo de compra: ")

            if not texto.isdigit() or int(texto) not in ids:
                print("No se encontro la compra.")
            else:
                pos = ids.index(int(texto))

                print("\nANTES DE LA MODIFICACION:")
                print("Codigo de compra: " + str(ids[pos]))
                print("Cliente: " + clientes[pos])
                print("Funcion: " + nombres_funciones[funciones[pos]])
                print("Puestos: " + str(puestos_compras[pos]))

                nuevo_nombre = input("\nIngrese el nuevo nombre: ").strip()

                if nuevo_nombre == "":
                    print("El nombre no puede estar vacio.")
                else:
                    clientes[pos] = nuevo_nombre

                    print("\nDESPUES DE LA MODIFICACION:")
                    print("Codigo de compra: " + str(ids[pos]))
                    print("Cliente: " + clientes[pos])
                    print("Funcion: " + nombres_funciones[funciones[pos]])
                    print("Puestos: " + str(puestos_compras[pos]))

    # 5. CANCELAR UNA COMPRA
    elif opcion == "5":

        print("\n========== CANCELAR COMPRA ==========")

        if len(ids) == 0:
            print("No existen compras registradas.")
        else:
            texto = input("Ingrese el codigo de compra: ")

            if not texto.isdigit() or int(texto) not in ids:
                print("No se encontro la compra.")
            else:
                pos = ids.index(int(texto))

                print("\nANTES DE LA CANCELACION:")
                print("Codigo de compra: " + str(ids[pos]))
                print("Cliente: " + clientes[pos])
                print("Funcion: " + nombres_funciones[funciones[pos]])
                print("Puestos: " + str(puestos_compras[pos]))
                print("TOTAL: $" + str(totales[pos]))

                confirmacion = input("\nEsta seguro de cancelar esta compra? (S/N): ").strip().upper()

                if confirmacion == "S":
                    f = funciones[pos]

                    # Liberar los puestos
                    for puesto in puestos_compras[pos]:
                        sillas[f][puesto - 1] = 0

                    print("\nCompra cancelada correctamente.")
                    print("Cliente: " + clientes[pos])
                    print("Puestos liberados: " + str(puestos_compras[pos]))

                    # Eliminar la compra de todas las listas
                    ids.pop(pos)
                    clientes.pop(pos)
                    funciones.pop(pos)
                    puestos_compras.pop(pos)
                    cargos.pop(pos)
                    subtotales.pop(pos)
                    descuentos.pop(pos)
                    totales.pop(pos)
                else:
                    print("La cancelacion fue anulada.")

    # 6. RESUMEN GENERAL
    elif opcion == "6":

        print("\n========== RESUMEN GENERAL ==========")

        ingresos_totales = 0

        for f in range(3):
            puestos_libres = sillas[f].count(0)
            entradas_vendidas = TOTAL_PUESTOS - puestos_libres
            ingresos = 0

            for i in range(len(ids)):
                if funciones[i] == f:
                    ingresos = ingresos + totales[i]

            ingresos_totales = ingresos_totales + ingresos

            print("\nFuncion: " + nombres_funciones[f])
            print("Entradas vendidas: " + str(entradas_vendidas))
            print("Puestos libres: " + str(puestos_libres))
            print("Ingresos: $" + str(ingresos))

        print("\n=====================================")
        print("INGRESOS TOTALES: $" + str(ingresos_totales))
        print("=====================================")

    # 7. SALIR
    elif opcion == "7":
        print("\nGracias por utilizar la boleteria de cine.")

    else:
        print("Opcion no valida. Intente nuevamente.")