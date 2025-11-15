
class Producto:
    def __init__(self, nombre, id, descripcion, precio, cantidad,categoria):
        self.nombre = nombre
        self.id = id
        self.descripcion = descripcion
        self.precio = precio
        self.cantidad = cantidad
        self.categoria = categoria

class Usuario:
    def __init__(self, nombre, correo, contrasena_hash,rol):
        self.nombre = nombre
        self.correo = correo
        self.contrasena_hash = contrasena_hash
        self.rol = rol

# Simulando registros de productos en base de datos
Producto1 = Producto("Impresora", 0, "Impresora de alta definicion 70x50cm", 2400, 100, "Electronica")
Producto2 = Producto("Mouse", 1, "Mouse inalambrico con bateria recargable", 800, 150, "Electronica")
Producto3 = Producto("Teclado", 2, "Teclado mecanico RGB", 1500, 75, "Electronica")
Producto4 = Producto("Monitor", 3, "Monitor 4K 27 pulgadas", 7000, 50, "Electronica")

# Simulando usuario en base de datos
Usuario1 = Usuario("Luis Enrique", "luisenrique@ejemplo.com", "hashed_password_123", "admin")
Usuario2 = Usuario("Alan Bauza", "alanb@ejemplo.com", "hashed_password_456", "admin")

lista_productos = [Producto1, Producto2, Producto3, Producto4]

ejecutar = True
while ejecutar:
    print("-------  Lista de Productos: -------")
    for producto in lista_productos:
        print(f"ID: {producto.id}, Nombre: {producto.nombre}, Descripcion: {producto.descripcion}, Precio: {producto.precio}, Stock: {producto.cantidad}, Categoria: {producto.categoria}")

    print("Elige el ID del producto que deseas seleccionar:")
    producto_id = int(input())

    producto_seleccionado = None
    for producto in lista_productos:
        if producto.id == producto_id:
            producto_seleccionado = producto
            break
    if producto_seleccionado:
        print(f"Has seleccionado: {producto_seleccionado.nombre}")
        
        # En la aplicacion real aqui se despliegaria una interfaz para consultar los detalles del producto y/o poder modificar la informacion
        print("-------  Simulacion de haber seleccionado modificar stock desde interfaz: -------")
        print("Opcion seleccionada, modificar stock:")
        
        # Simulando verificacion de permisos de usuarios en base de datos
        Usuario_actual = Usuario1  # Simulando que el usuario actual es Usuario1, que es admin. Usuario2 no tiene acceso
        
        if Usuario1.rol == "admin":
            print("Ingresa la nueva cantidad en stock:")
            nueva_cantidad = int(input())
            if nueva_cantidad < 0:
                print("La cantidad no puede ser negativa.")
            else:
                producto_seleccionado.cantidad = nueva_cantidad
                print(f"Stock actualizado de {producto_seleccionado.nombre}: {producto_seleccionado.cantidad}")
        else:
            print(f"No tienes permisos de administrador, {Usuario1.nombre}.")
    else:
        print("Producto no encontrado.")
    print("¿Deseas realizar otra operación? (s/n)")
    respuesta = input().lower()
    if respuesta != 's':
        ejecutar = False
        print("Saliendo del sistema.")
