from db_connection import get_conn
from datetime import datetime

class Platillo:
    def __init__(self, id_, nombre, ingredientes, bebida, acompañamiento, precio=0.0, disponible=True):
        self.id = id_
        self.nombre = nombre
        self.ingredientes = ingredientes  # Ingrediente principal
        self.bebida = bebida
        self.acompañamiento = acompañamiento
        self.precio = precio
        self.disponible = disponible

    @classmethod
    def crear_nuevo(cls, nombre, ingredientes, bebida, acompañamiento, precio=0.0):
        """Crea un nuevo platillo y lo guarda en la base de datos"""
        if not all([nombre, ingredientes, bebida, acompañamiento]):
            raise ValueError("Todos los campos son requeridos")
        
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO platillos (nombre, ingredientes, bebida, acompañamiento, precio, disponible) VALUES (%s, %s, %s, %s, %s, %s)",
                (nombre.strip(), ingredientes.strip(), bebida.strip(), acompañamiento.strip(), precio, True)
            )
            conn.commit()
            pid = cur.lastrowid
            return cls(pid, nombre.strip(), ingredientes.strip(), bebida.strip(), acompañamiento.strip(), precio, True)
        finally:
            cur.close()
            conn.close()

    @classmethod
    def listar_todos(cls):
        """Lista todos los platillos"""
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT id, nombre, ingredientes, bebida, acompañamiento, precio, disponible FROM platillos ORDER BY nombre"
            )
            rows = cur.fetchall()
            return [cls(r[0], r[1], r[2], r[3], r[4], r[5], r[6]) for r in rows]
        finally:
            cur.close()
            conn.close()

    @classmethod
    def listar_disponibles(cls):
        """Lista solo los platillos disponibles"""
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT id, nombre, ingredientes, bebida, acompañamiento, precio, disponible FROM platillos WHERE disponible = 1 ORDER BY nombre"
            )
            rows = cur.fetchall()
            return [cls(r[0], r[1], r[2], r[3], r[4], r[5], r[6]) for r in rows]
        finally:
            cur.close()
            conn.close()

    @classmethod
    def buscar_por_nombre(cls, nombre):
        """Busca un platillo por nombre"""
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT id, nombre, ingredientes, bebida, acompañamiento, precio, disponible FROM platillos WHERE nombre = %s",
                (nombre,)
            )
            r = cur.fetchone()
            return cls(r[0], r[1], r[2], r[3], r[4], r[5], r[6]) if r else None
        finally:
            cur.close()
            conn.close()

    @classmethod
    def buscar_por_id(cls, id_):
        """Busca un platillo por ID"""
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT id, nombre, ingredientes, bebida, acompañamiento, precio, disponible FROM platillos WHERE id = %s",
                (id_,)
            )
            r = cur.fetchone()
            return cls(r[0], r[1], r[2], r[3], r[4], r[5], r[6]) if r else None
        finally:
            cur.close()
            conn.close()

    def actualizar(self, nombre=None, ingredientes=None, bebida=None, acompañamiento=None, precio=None):
        """Actualiza los datos del platillo"""
        self.nombre = nombre or self.nombre
        self.ingredientes = ingredientes or self.ingredientes
        self.bebida = bebida or self.bebida
        self.acompañamiento = acompañamiento or self.acompañamiento
        self.precio = precio if precio is not None else self.precio
        
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "UPDATE platillos SET nombre=%s, ingredientes=%s, bebida=%s, acompañamiento=%s, precio=%s WHERE id=%s",
                (self.nombre, self.ingredientes, self.bebida, self.acompañamiento, self.precio, self.id)
            )
            conn.commit()
        finally:
            cur.close()
            conn.close()

    def cambiar_disponibilidad(self, disponible):
        """Cambia la disponibilidad del platillo"""
        self.disponible = disponible
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "UPDATE platillos SET disponible=%s WHERE id=%s",
                (disponible, self.id)
            )
            conn.commit()
        finally:
            cur.close()
            conn.close()

    def obtener_detalles(self):
        """Retorna los detalles completos del platillo"""
        return {
            "id": self.id,
            "nombre": self.nombre,
            "ingredientes": self.ingredientes,
            "bebida": self.bebida,
            "acompañamiento": self.acompañamiento,
            "precio": self.precio,
            "disponible": "Sí" if self.disponible else "No"
        }

    def eliminar(self):
        """Elimina el platillo de la base de datos"""
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute("DELETE FROM platillos WHERE id=%s", (self.id,))
            conn.commit()
        finally:
            cur.close()
            conn.close()

    def __str__(self):
        estado = "Disponible" if self.disponible else "No disponible"
        return f"{self.nombre} - ${self.precio} ({estado})\n  Ingrediente: {self.ingredientes}\n  Bebida: {self.bebida}\n  Acompañamiento: {self.acompañamiento}"