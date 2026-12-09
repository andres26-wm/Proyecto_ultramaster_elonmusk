# PROYECTO FINAL - BOLETERIA DE CINE

# ==============================
# DATOS DEL CINE
# ==============================

nombres_funciones = ["Aventura", "Comedia", "Misterio"]
precios = [16000, 14000, 18000]

TOTAL_PUESTOS = 12
DESCUENTO = 0.15

sillas = [[0] * 12, [0] * 12, [0] * 12]

ids = []
clientes = []
funciones = []
puestos_compras = []
cargos = []
subtotales = []
descuentos = []
totales = []

siguiente_id = 1

# ==============================
# MENU PRINCIPAL
# ==============================

opcion = ""

while opcion != "7":

    print("\n========================================")
    print("          BOLETERIA DE CINE")
    print("========================================")
    print("1. Mostrar funciones y puestos disponibles")
    print("2. Registrar una compra")
    print("3. Consultar compras")
    print("4. Modificar nombre del cliente")
    print("5. Cancelar una compra")
    print("6. Mostrar resumen general")
    print("7. Salir")
    print("========================================")

    opcion = input("Seleccione una opcion: ").strip()

    # ------------------------------
    # 1. MOSTRAR FUNCIONES Y PUESTOS
    # ------------------------------
    if opcion == "1":

        print("\n========== FUNCIONES DISPONIBLES ==========")

        for f in range(3):
            libres = 0
            for p in range(TOTAL_PUESTOS):
                if sillas[f][p] == 0:
                    libres = libres + 1

            print("\n" + str(f + 1) + ". " + nombres_funciones[f])
            print("   Precio: $" + str(precios[f]))
            print("   Puestos disponibles: " + str(libres))

            # Mostrar los puestos (4 por fila)
            for p in range(TOTAL_PUESTOS):
                if sillas[f][p] != 0:
                    print("[X]", end=" ")
                else:
                    print("[" + str(p + 1) + "]", end=" ")

                if (p + 1) % 4 == 0:
                    print()

        print("\n[X] = Ocupado")

    # ------------------------------
    # 2. REGISTRAR UNA COMPRA
    # ------------------------------
    elif opcion == "2":

        print("\n========== REGISTRAR COMPRA ==========")

        cliente = input("Nombre del cliente: ").strip()
        while cliente == "":
            print("El nombre no puede estar vacio.")
            cliente = input("Nombre del cliente: ").strip()

        # Elegir la funcion
        print()
        for f in range(3):
            print(str(f + 1) + ". " + nombres_funciones[f] + " - $" + str(precios[f]))

        f = 0
        while f < 1 or f > 3:
            texto = input("Seleccione una funcion (1-3): ")
            if texto.isdigit():
                f = int(texto)
                if f < 1 or f > 3:
                    print("Error: seleccione una funcion valida.")
            else:
                print("Debe ingresar un numero entero.")
        f = f - 1  # ahora f es la posicion en las listas (0, 1 o 2)

        # Mostrar puestos de esa funcion
        print("\n========== PUESTOS ==========")
        libres = 0
        for p in range(TOTAL_PUESTOS):
            if sillas[f][p] != 0:
                print("[X]", end=" ")
            else:
                print("[" + str(p + 1) + "]", end=" ")
                libres = libres + 1

            if (p + 1) % 4 == 0:
                print()
        print("[X] = Ocupado")

        # Cantidad de entradas
        cantidad = 0
        while cantidad < 1 or cantidad > TOTAL_PUESTOS:
            texto = input("\nCantidad de entradas (1-12): ")
            if texto.isdigit():
                cantidad = int(texto)
                if cantidad < 1 or cantidad > TOTAL_PUESTOS:
                    print("La cantidad debe estar entre 1 y 12.")
            else:
                print("Ingrese un numero entero.")

        if cantidad > libres:
            print("No hay suficientes puestos disponibles.")
            continue

        # Elegir los puestos
        puestos = []
        for i in range(cantidad):
            valido = False
            while not valido:
                texto = input("Seleccione el puesto " + str(i + 1) + ": ")
                if not texto.isdigit():
                    print("Ingrese un numero entero.")
                else:
                    puesto = int(texto)
                    if puesto < 1 or puesto > TOTAL_PUESTOS:
                        print("El puesto debe estar entre 1 y 12.")
                    elif sillas[f][puesto - 1] != 0 or puesto in puestos:
                        print("Este puesto ya esta ocupado o seleccionado.")
                    else:
                        puestos.append(puesto)
                        valido = True

        # Cargo adicional (decimal)
        cargo = -1
        while cargo < 0:
            try:
                cargo = float(input("\nCargo adicional por entrada (puede ser 0): $"))
                if cargo < 0:
                    print("El valor no puede ser negativo.")
            except ValueError:
                print("Ingrese un valor decimal valido.")
                cargo = -1

        # Calculos
        subtotal = (precios[f] + cargo) * cantidad

        if cantidad >= 4:
            descuento = subtotal * DESCUENTO
        else:
            descuento = 0

        total = subtotal - descuento

        # Guardar la compra en las listas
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

    # ------------------------------
    # 3. CONSULTAR COMPRAS
    # ------------------------------
    elif opcion == "3":

        print("\n========== CONSULTAR COMPRAS ==========")

        if len(ids) == 0:
            print("No existen compras registradas.")
        else:
            nombre = input("Nombre del cliente (Enter para mostrar todas): ").strip()

            encontradas = 0

            for i in range(len(ids)):
                if nombre == "" or nombre.lower() in clientes[i].lower():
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

    # ------------------------------
    # 4. MODIFICAR NOMBRE DEL CLIENTE
    # ------------------------------
    elif opcion == "4":

        print("\n========== MODIFICAR CLIENTE ==========")

        if len(ids) == 0:
            print("No existen compras registradas.")
        else:
            texto = input("Ingrese el codigo de compra: ")

            if not texto.isdigit():
                print("Codigo invalido.")
            else:
                codigo = int(texto)

                # Buscar la compra
                pos = -1
                for i in range(len(ids)):
                    if ids[i] == codigo:
                        pos = i

                if pos == -1:
                    print("No se encontro la compra.")
                else:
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

    # ------------------------------
    # 5. CANCELAR UNA COMPRA
    # ------------------------------
    elif opcion == "5":

        print("\n========== CANCELAR COMPRA ==========")

        if len(ids) == 0:
            print("No existen compras registradas.")
        else:
            texto = input("Ingrese el codigo de compra: ")

            if not texto.isdigit():
                print("Codigo invalido.")
            else:
                codigo = int(texto)

                pos = -1
                for i in range(len(ids)):
                    if ids[i] == codigo:
                        pos = i

                if pos == -1:
                    print("No se encontro la compra.")
                else:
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

                        cliente_cancelado = clientes[pos]
                        puestos_liberados = puestos_compras[pos]

                        # Eliminar la compra de todas las listas
                        ids.pop(pos)
                        clientes.pop(pos)
                        funciones.pop(pos)
                        puestos_compras.pop(pos)
                        cargos.pop(pos)
                        subtotales.pop(pos)
                        descuentos.pop(pos)
                        totales.pop(pos)

                        print("\nCompra cancelada correctamente.")
                        print("\nDESPUES DE LA CANCELACION:")
                        print("Cliente: " + cliente_cancelado)
                        print("Puestos liberados: " + str(puestos_liberados))

                        print("\nPuestos de la funcion " + nombres_funciones[f] + ":")
                        for p in range(TOTAL_PUESTOS):
                            if sillas[f][p] != 0:
                                print("[X]", end=" ")
                            else:
                                print("[" + str(p + 1) + "]", end=" ")

                            if (p + 1) % 4 == 0:
                                print()
                        print("[X] = Ocupado")
                    else:
                        print("La cancelacion fue anulada.")

    # ------------------------------
    # 6. RESUMEN GENERAL POR FUNCION
    # ------------------------------
    elif opcion == "6":

        print("\n========== RESUMEN GENERAL ==========")

        ingresos_totales = 0

        for f in range(3):
            entradas_vendidas = 0
            ingresos = 0

            for i in range(len(ids)):
                if funciones[i] == f:
                    entradas_vendidas = entradas_vendidas + len(puestos_compras[i])
                    ingresos = ingresos + totales[i]

            puestos_libres = TOTAL_PUESTOS - entradas_vendidas
            ingresos_totales = ingresos_totales + ingresos

            print("\nFuncion: " + nombres_funciones[f])
            print("Entradas vendidas: " + str(entradas_vendidas))
            print("Puestos libres: " + str(puestos_libres))
            print("Ingresos: $" + str(ingresos))

        print("\n=====================================")
        print("INGRESOS TOTALES: $" + str(ingresos_totales))
        print("=====================================")

    # ------------------------------
    # 7. SALIR
    # ------------------------------
    elif opcion == "7":
        print("\nGracias por utilizar la boleteria de cine.")

    else:
        print("Opcion no valida. Intente nuevamente.")