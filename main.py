from crud import (
    listar_clientes,
    listar_productos,
    listar_ventas,
    agregar_cliente,
    agregar_producto,
    actualizar_cliente,
    actualizar_producto,
    registrar_venta,
    eliminar_venta
)

while True:

    print("\n========== MENU ==========")
    print("1. Listar clientes")
    print("2. Listar productos")
    print("3. Listar ventas")
    print("4. Agregar cliente")
    print("5. Agregar producto")
    print("6. Actualizar cliente")
    print("7. Actualizar producto")
    print("8. Registrar venta")
    print("9. Eliminar venta")
    print("10. Salir")

    opcion = input("\nSeleccione una opcion: ")

    if opcion == "1":
        listar_clientes()

    elif opcion == "2":
        listar_productos()

    elif opcion == "3":
        listar_ventas()

    elif opcion == "4":
        agregar_cliente()

    elif opcion == "5":
        agregar_producto()

    elif opcion == "6":
        actualizar_cliente()

    elif opcion == "7":
        actualizar_producto()

    elif opcion == "8":
        registrar_venta()

    elif opcion == "9":
        eliminar_venta()

    elif opcion == "10":
        print("\nSaliendo del sistema...")
        break

    else:
        print("\nOpcion invalida")