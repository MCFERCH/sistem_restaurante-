# Crear una nueva orden
orden = orden.crear_nueva(
    numero_orden=1,
    platillos=["Tacos al pastor", "Enchiladas verdes", "Chiles rellenos"]
)
print(orden)  # Orden #1 - 3 platillo(s) - Estado: pendiente

# Obtener cantidad de platillos
cantidad = orden.obtener_cantidad_platillos()
print(f"Cantidad de platillos: {cantidad}")

# Cambiar estado
orden.cambiar_estado("preparando")

# Agregar más platillos
orden.agregar_platillo("Carne asada")

# Listar todas las órdenes
ordenes = orden.listar_todas()
for o in ordenes:
    print(o)

# Buscar orden por número
orden = orden.buscar_por_numero(1)

# Eliminar platillo
orden.eliminar_platillo(0)