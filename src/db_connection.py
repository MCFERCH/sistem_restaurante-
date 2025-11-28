import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error
from mysql.connector import pooling

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", 3306)),
    "database": os.getenv("DB_NAME", "restaurante"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "autocommit": False,
    "charset": "utf8mb4",
}

POOL_NAME = os.getenv("POOL_NAME", "restaurante_pool")
POOL_SIZE = int(os.getenv("POOL_SIZE", 5))

pool = pooling.MySQLConnectionPool(
    pool_name=POOL_NAME,
    pool_size=POOL_SIZE,
    **DB_CONFIG
)

def get_conn():
    """Obtiene una conexión del pool"""
    try:
        return pool.get_connection()
    except Error as e:
        print(f"Error obteniendo conexión: {e}")
        raise

def create_connection():
    """Crea una conexión (compatible con código anterior)"""
    try:
        conn = pool.get_connection()
        print("✅ Conexión creada correctamente.")
        return conn
    except Error as e:
        print(f"❌ Error creando la conexión: {e}")
        return None

def close_connection(conn):
    """Cierra la conexión"""
    try:
        if conn.is_connected():
            conn.close()
            print("✅ Conexión cerrada.")
    except Exception as e:
        print(f"Error cerrando conexión: {e}")

def crear_tablas():
    """Crea las tablas necesarias en la base de datos"""
    conn = get_conn()
    try:
        cur = conn.cursor()
        
        # Tabla de empleados
        cur.execute("""
            CREATE TABLE IF NOT EXISTS empleados (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL UNIQUE,
                contraseña VARCHAR(255) NOT NULL,
                fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Tabla de platillos
        cur.execute("""
            CREATE TABLE IF NOT EXISTS platillos (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL UNIQUE,
                ingredientes VARCHAR(255) NOT NULL,
                bebida VARCHAR(100) NOT NULL,
                acompañamiento VARCHAR(100) NOT NULL,
                precio DECIMAL(10, 2) DEFAULT 0.00,
                disponible BOOLEAN DEFAULT 1,
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Tabla de menús
        cur.execute("""
            CREATE TABLE IF NOT EXISTS menus (
                id INT AUTO_INCREMENT PRIMARY KEY,
                platillo1 VARCHAR(100) NOT NULL,
                platillo2 VARCHAR(100) NOT NULL,
                platillo3 VARCHAR(100) NOT NULL,
                platillo4 VARCHAR(100) NOT NULL,
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Tabla de órdenes
        cur.execute("""
            CREATE TABLE IF NOT EXISTS ordenes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                numero_orden INT NOT NULL UNIQUE,
                platillos JSON NOT NULL,
                estado VARCHAR(50) DEFAULT 'pendiente',
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
        print("✅ Tablas creadas exitosamente")
        
    except Error as e:
        print(f"❌ Error al crear las tablas: {e}")
        conn.rollback()
    finally:
        cur.close()
        close_connection(conn)

if __name__ == "__main__":
    # Ejecuta esto para crear las tablas
    crear_tablas()