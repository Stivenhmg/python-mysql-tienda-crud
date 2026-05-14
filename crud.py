
from database import conectar

def listar_clientes():

    conexion = conectar()
    cursor = conexion.cursor()

    sql = "SELECT * FROM clientes"

    cursor.execute(sql)

    clientes = cursor.fetchall()

    print("\n--- CLIENTES ---")

    for cliente in clientes:
        print(cliente)

    cursor.close()
    conexion.close()

def agregar_cliente():

    nombre = input("Ingrese el nombre: ")
    correo = input("Ingrese el correo: ")

    conexion = conectar()
    cursor = conexion.cursor()

    sql = "INSERT INTO clientes (nombre, correo) VALUES (%s, %s)"

    valores = (nombre, correo)

    cursor.execute(sql, valores)

    conexion.commit()

    print("\nCliente agregado correctamente")

    cursor.close()
    conexion.close()

def actualizar_cliente():

    listar_clientes()

    id_cliente = input("\nIngrese el ID del cliente a actualizar: ")
    nuevo_nombre = input("Nuevo nombre: ")
    nuevo_correo = input("Nuevo correo: ")

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    UPDATE clientes
    SET nombre = %s, correo = %s
    WHERE id = %s
    """

    valores = (nuevo_nombre, nuevo_correo, id_cliente)

    cursor.execute(sql, valores)

    conexion.commit()

    print("\nCliente actualizado correctamente")

    cursor.close()
    conexion.close()

def listar_productos():

    conexion = conectar()
    cursor = conexion.cursor()

    sql = "SELECT * FROM productos"

    cursor.execute(sql)

    productos = cursor.fetchall()

    print("\n--- PRODUCTOS ---")

    for producto in productos:
        print(producto)

    cursor.close()
    conexion.close()

def agregar_producto():

    nombre = input("Ingrese el nombre del producto: ")
    precio = input("Ingrese el precio: ")
    stock = input("Ingrese el stock: ")

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    INSERT INTO productos (nombre, precio, stock)
    VALUES (%s, %s, %s)
    """

    valores = (nombre, precio, stock)

    cursor.execute(sql, valores)

    conexion.commit()

    print("\nProducto agregado correctamente")

    cursor.close()
    conexion.close()

def actualizar_producto():

    listar_productos()

    id_producto = input("\nIngrese el ID del producto a actualizar: ")
    nuevo_nombre = input("Nuevo nombre: ")
    nuevo_precio = input("Nuevo precio: ")
    nuevo_stock = input("Nuevo stock: ")

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    UPDATE productos
    SET nombre = %s,
        precio = %s,
        stock = %s
    WHERE id = %s
    """

    valores = (
        nuevo_nombre,
        nuevo_precio,
        nuevo_stock,
        id_producto
    )

    cursor.execute(sql, valores)

    conexion.commit()

    print("\nProducto actualizado correctamente")

    cursor.close()
    conexion.close()

def listar_ventas():

    conexion = conectar()
    cursor = conexion.cursor()

    sql = """
    SELECT 
        ventas.id,
        clientes.nombre,
        productos.nombre,
        ventas.cantidad,
        ventas.fecha_venta
    FROM ventas
    INNER JOIN clientes
        ON ventas.cliente_id = clientes.id
    INNER JOIN productos
        ON ventas.producto_id = productos.id
    """

    cursor.execute(sql)

    ventas = cursor.fetchall()

    print("\n--- VENTAS ---")

    for venta in ventas:
        print(venta)

    cursor.close()
    conexion.close()


def registrar_venta():

    listar_clientes()
    listar_productos()

    cliente_id = input("\nIngrese el ID del cliente: ")
    producto_id = input("Ingrese el ID del producto: ")
    cantidad = int(input("Ingrese la cantidad: "))
    fecha = input("Ingrese la fecha (YYYY-MM-DD): ")

    conexion = conectar()
    cursor = conexion.cursor()

    sql_venta = """
    INSERT INTO ventas (
        cliente_id,
        producto_id,
        cantidad,
        fecha_venta
    )
    VALUES (%s, %s, %s, %s)
    """

    valores_venta = (
        cliente_id,
        producto_id,
        cantidad,
        fecha
    )

    cursor.execute(sql_venta, valores_venta)

    # Actualizar stock
    sql_stock = """
    UPDATE productos
    SET stock = stock - %s
    WHERE id = %s
    """

    valores_stock = (
        cantidad,
        producto_id
    )

    cursor.execute(sql_stock, valores_stock)

    conexion.commit()

    print("\nVenta registrada correctamente")

    cursor.close()
    conexion.close()


def eliminar_venta():

    listar_ventas()

    id_venta = input("\nIngrese el ID de la venta a eliminar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    # Mostrar venta a eliminar
    sql_buscar = """
    SELECT 
        ventas.id,
        clientes.nombre,
        productos.nombre,
        ventas.cantidad
    FROM ventas
    INNER JOIN clientes
        ON ventas.cliente_id = clientes.id
    INNER JOIN productos
        ON ventas.producto_id = productos.id
    WHERE ventas.id = %s
    """

    cursor.execute(sql_buscar, (id_venta,))

    venta = cursor.fetchone()

    if venta:
        print("\nVenta eliminada:")
        print(venta)

        sql_delete = "DELETE FROM ventas WHERE id = %s"

        cursor.execute(sql_delete, (id_venta,))

        conexion.commit()

    else:
        print("\nLa venta no existe")

    cursor.close()
    conexion.close()