import hashlib
from db_connection import get_conn

class Empleado:
    def __init__(self, id_, nombre, contraseña_hash=None):
        self.id = id_
        self.nombre = nombre
        self.contraseña_hash = contraseña_hash

    @staticmethod
    def crear_contraseña(contraseña):
        """Encripta la contraseña usando SHA-256"""
        if len(contraseña) < 6:
            raise ValueError("La contraseña debe tener al menos 6 caracteres")
        return hashlib.sha256(contraseña.encode()).hexdigest()

    @staticmethod
    def verificar_contraseña(contraseña, hash_almacenado):
        """Verifica si la contraseña coincide con el hash almacenado"""
        return hashlib.sha256(contraseña.encode()).hexdigest() == hash_almacenado

    @classmethod
    def agregar_nuevo(cls, nombre, contraseña):
        """Crea un nuevo empleado y lo guarda en la base de datos"""
        if not nombre or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        
        # Validar y encriptar contraseña
        contraseña_hash = cls.crear_contraseña(contraseña)
        
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO empleados (nombre, contraseña) VALUES (%s, %s)",
                (nombre.strip(), contraseña_hash)
            )
            conn.commit()
            eid = cur.lastrowid
            return cls(eid, nombre.strip(), contraseña_hash)
        finally:
            cur.close()
            conn.close()

    @classmethod
    def listar_todos(cls):
        """Lista todos los empleados"""
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute("SELECT id, nombre, contraseña FROM empleados ORDER BY nombre")
            rows = cur.fetchall()
            return [cls(r[0], r[1], r[2]) for r in rows]
        finally:
            cur.close()
            conn.close()

    @classmethod
    def buscar_por_nombre(cls, nombre):
        """Busca un empleado por nombre"""
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT id, nombre, contraseña FROM empleados WHERE nombre = %s",
                (nombre,)
            )
            r = cur.fetchone()
            return cls(r[0], r[1], r[2]) if r else None
        finally:
            cur.close()
            conn.close()

    @classmethod
    def buscar_por_id(cls, id_):
        """Busca un empleado por ID"""
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT id, nombre, contraseña FROM empleados WHERE id = %s",
                (id_,)
            )
            r = cur.fetchone()
            return cls(r[0], r[1], r[2]) if r else None
        finally:
            cur.close()
            conn.close()

    def validar_contraseña(self, contraseña):
        """Valida la contraseña del empleado"""
        return self.verificar_contraseña(contraseña, self.contraseña_hash)

    def __str__(self):
        return f"{self.nombre}"