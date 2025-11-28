import os
from empleado import Empleado
from menu import Menu
from platillo import Platillo
from orden import Orden

def limpiar_pantalla():
    """Limpia la pantalla de la consola"""
    os.system('cls' if os.name == 'nt' else 'clear')

def pausa():
    """Pausa la ejecución"""
    input("\nPresiona Enter para continuar...")

def encabezado(titulo):
    """Imprime un encabezado formateado"""
    print("\n" + "="*60)
    print(f"{'':>15}{titulo:^30}")
    print("="*60)

# ==================== MENÚ EMPLEADOS ====================
def menu_empleados():
    while True:
        limpiar_pantalla()
        encabezado("GESTIÓN DE EMPLEADOS")
        print("\n1. Agregar nuevo empleado")
        print("2. Listar todos los empleados")
        print("3. Buscar empleado por nombre")
        print("4. Validar contraseña de empleado")
        print("5. Volver al menú principal")
        
        opcion = input("\nSelecciona una opción (1-5): ").strip()
        
        if opcion == "1":
            limpiar_pantalla()
            encabezado("AGREGAR NUEVO EMPLEADO")
            try:
                nombre = input("Nombre del empleado: ").strip()
                contraseña = input("Contraseña: ").strip()
                emp = Empleado.agregar_nuevo(nombre, contraseña)
                print(f"\n✅ Empleado '{emp.nombre}' registrado exitosamente")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "2":
            limpiar_pantalla()
            encabezado("LISTA DE EMPLEADOS")
            try:
                empleados = Empleado.listar_todos()
                if empleados:
                    print(f"\n{'ID':<5} {'Nombre':<25}")
                    print("-"*30)
                    for emp in empleados:
                        print(f"{emp.id:<5} {emp.nombre:<25}")
                else:
                    print("\n❌ No hay empleados registrados")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "3":
            limpiar_pantalla()
            encabezado("BUSCAR EMPLEADO")
            try:
                nombre = input("Nombre a buscar: ").strip()
                emp = Empleado.buscar_por_nombre(nombre)
                if emp:
                    print(f"\n✅ Empleado encontrado:")
                    print(f"  ID: {emp.id}")
                    print(f"  Nombre: {emp.nombre}")
                else:
                    print(f"\n❌ No se encontró empleado con nombre '{nombre}'")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "4":
            limpiar_pantalla()
            encabezado("VALIDAR CONTRASEÑA")
            try:
                nombre = input("Nombre del empleado: ").strip()
                emp = Empleado.buscar_por_nombre(nombre)
                if emp:
                    contraseña = input("Contraseña: ").strip()
                    if emp.validar_contraseña(contraseña):
                        print("\n✅ Contraseña correcta")
                    else:
                        print("\n❌ Contraseña incorrecta")
                else:
                    print(f"\n❌ No se encontró empleado")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "5":
            break

# ==================== MENÚ PLATILLOS ====================
def menu_platillos():
    while True:
        limpiar_pantalla()
        encabezado("GESTIÓN DE PLATILLOS")
        print("\n1. Crear nuevo platillo")
        print("2. Listar todos los platillos")
        print("3. Listar platillos disponibles")
        print("4. Buscar platillo por nombre")
        print("5. Actualizar platillo")
        print("6. Cambiar disponibilidad")
        print("7. Volver al menú principal")
        
        opcion = input("\nSelecciona una opción (1-7): ").strip()
        
        if opcion == "1":
            limpiar_pantalla()
            encabezado("CREAR NUEVO PLATILLO")
            try:
                nombre = input("Nombre del platillo: ").strip()
                ingredientes = input("Ingrediente principal: ").strip()
                bebida = input("Bebida: ").strip()
                acompañamiento = input("Acompañamiento: ").strip()
                precio = float(input("Precio: "))
                plat = Platillo.crear_nuevo(nombre, ingredientes, bebida, acompañamiento, precio)
                print(f"\n✅ Platillo '{plat.nombre}' creado exitosamente")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "2":
            limpiar_pantalla()
            encabezado("LISTA DE PLATILLOS")
            try:
                platillos = Platillo.listar_todos()
                if platillos:
                    for plat in platillos:
                        print(f"\n{plat}")
                else:
                    print("\n❌ No hay platillos registrados")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "3":
            limpiar_pantalla()
            encabezado("PLATILLOS DISPONIBLES")
            try:
                platillos = Platillo.listar_disponibles()
                if platillos:
                    for plat in platillos:
                        print(f"\n{plat}")
                else:
                    print("\n❌ No hay platillos disponibles")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "4":
            limpiar_pantalla()
            encabezado("BUSCAR PLATILLO")
            try:
                nombre = input("Nombre del platillo: ").strip()
                plat = Platillo.buscar_por_nombre(nombre)
                if plat:
                    print(f"\n✅ Platillo encontrado:")
                    print(f"\n{plat}")
                else:
                    print(f"\n❌ No se encontró platillo '{nombre}'")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "5":
            limpiar_pantalla()
            encabezado("ACTUALIZAR PLATILLO")
            try:
                nombre = input("Nombre del platillo a actualizar: ").strip()
                plat = Platillo.buscar_por_nombre(nombre)
                if plat:
                    print("\nDejar en blanco para no cambiar el valor")
                    nuevo_nombre = input("Nuevo nombre: ").strip() or None
                    nuevo_precio = input("Nuevo precio: ").strip()
                    nuevo_precio = float(nuevo_precio) if nuevo_precio else None
                    plat.actualizar(nombre=nuevo_nombre, precio=nuevo_precio)
                    print("\n✅ Platillo actualizado")
                else:
                    print(f"\n❌ No se encontró platillo")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "6":
            limpiar_pantalla()
            encabezado("CAMBIAR DISPONIBILIDAD")
            try:
                nombre = input("Nombre del platillo: ").strip()
                plat = Platillo.buscar_por_nombre(nombre)
                if plat:
                    print(f"Disponibilidad actual: {'Sí' if plat.disponible else 'No'}")
                    cambiar = input("¿Cambiar disponibilidad? (s/n): ").lower()
                    if cambiar == 's':
                        plat.cambiar_disponibilidad(not plat.disponible)
                        print(f"\n✅ Disponibilidad cambiad a: {'Sí' if plat.disponible else 'No'}")
                else:
                    print(f"\n❌ No se encontró platillo")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "7":
            break

# ==================== MENÚ ÓRDENES ====================
def menu_ordenes():
    while True:
        limpiar_pantalla()
        encabezado("GESTIÓN DE ÓRDENES")
        print("\n1. Crear nueva orden")
        print("2. Listar todas las órdenes")
        print("3. Buscar orden por número")
        print("4. Cambiar estado de orden")
        print("5. Agregar platillo a orden")
        print("6. Volver al menú principal")
        
        opcion = input("\nSelecciona una opción (1-6): ").strip()
        
        if opcion == "1":
            limpiar_pantalla()
            encabezado("CREAR NUEVA ORDEN")
            try:
                numero_orden = int(input("Número de orden: "))
                platillos = []
                while True:
                    plat = input("Nombre del platillo (o 'fin' para terminar): ").strip()
                    if plat.lower() == 'fin':
                        break
                    platillos.append(plat)
                if platillos:
                    orden = Orden.crear_nueva(numero_orden, platillos)
                    print(f"\n✅ {orden}")
                else:
                    print("\n❌ Debe agregar al menos un platillo")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "2":
            limpiar_pantalla()
            encabezado("LISTA DE ÓRDENES")
            try:
                ordenes = Orden.listar_todas()
                if ordenes:
                    for orden in ordenes:
                        print(f"\n{orden}")
                else:
                    print("\n❌ No hay órdenes registradas")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "3":
            limpiar_pantalla()
            encabezado("BUSCAR ORDEN")
            try:
                numero = int(input("Número de orden: "))
                orden = Orden.buscar_por_numero(numero)
                if orden:
                    print(f"\n✅ {orden}")
                else:
                    print(f"\n❌ No se encontró orden")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "4":
            limpiar_pantalla()
            encabezado("CAMBIAR ESTADO DE ORDEN")
            try:
                numero = int(input("Número de orden: "))
                orden = Orden.buscar_por_numero(numero)
                if orden:
                    print(f"Estado actual: {orden.estado}")
                    print("Estados disponibles: pendiente, preparando, completada, entregada")
                    nuevo_estado = input("Nuevo estado: ").lower()
                    orden.cambiar_estado(nuevo_estado)
                    print(f"\n✅ Estado actualizado a: {nuevo_estado}")
                else:
                    print(f"\n❌ No se encontró orden")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "5":
            limpiar_pantalla()
            encabezado("AGREGAR PLATILLO A ORDEN")
            try:
                numero = int(input("Número de orden: "))
                orden = Orden.buscar_por_numero(numero)
                if orden:
                    platillo = input("Nombre del platillo: ").strip()
                    orden.agregar_platillo(platillo)
                    print(f"\n✅ Platillo agregado. Total: {orden.obtener_cantidad_platillos()}")
                else:
                    print(f"\n❌ No se encontró orden")
                pausa()
            except Exception as e:
                print(f"\n❌ Error: {e}")
                pausa()
        
        elif opcion == "6":
            break

# ==================== MENÚ PRINCIPAL ====================
def menu_principal():
    while True:
        limpiar_pantalla()
        print("\n" + "="*60)
        print(f"{'':>15}SISTEMA DE RESTAURANTE")
        print("="*60)
        print("\n1. Gestión de Empleados")
        print("2. Gestión de Platillos")
        print("3. Gestión de Órdenes")
        print("4. Salir")
        
        opcion = input("\nSelecciona una opción (1-4): ").strip()
        
        if opcion == "1":
            menu_empleados()
        elif opcion == "2":
            menu_platillos()
        elif opcion == "3":
            menu_ordenes()
        elif opcion == "4":
            limpiar_pantalla()
            print("\n👋 ¡Gracias por usar el sistema! ¡Hasta luego!\n")
            break
        else:
            print("\n❌ Opción inválida. Intenta de nuevo")
            pausa()

if __name__ == "__main__":
    menu_principal()