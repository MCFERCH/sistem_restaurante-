from db_connection import get_conn

class Menu:
    def __init__(self, id_, platillo1, platillo2, platillo3, platillo4):
        self.id = id_
        self.platillo1 = platillo1
        self.platillo2 = platillo2
        self.platillo3 = platillo3
        self.platillo4 = platillo4

    @classmethod
    def agregar_nuevo(cls, platillo1, platillo2, platillo3, platillo4):
        """Crea un nuevo menú y lo guarda en la base de datos"""
        if not all([platillo1, platillo2, platillo3, platillo4]):
            raise ValueError("Todos los platillos son requeridos")
        
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO menus (platillo1, platillo2, platillo3, platillo4) VALUES (%s, %s, %s, %s)",
                (platillo1.strip(), platillo2.strip(), platillo3.strip(), platillo4.strip())
            )
            conn.commit()
            mid = cur.lastrowid
            return cls(mid, platillo1.strip(), platillo2.strip(), platillo3.strip(), platillo4.strip())
        finally:
            cur.close()
            conn.close()

    @classmethod
    def listar_todos(cls):
        """Lista todos los menús"""
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute("SELECT id, platillo1, platillo2, platillo3, platillo4 FROM menus ORDER BY id DESC")
            rows = cur.fetchall()
            return [cls(r[0], r[1], r[2], r[3], r[4]) for r in rows]
        finally:
            cur.close()
            conn.close()

    @classmethod
    def buscar_por_id(cls, id_):
        """Busca un menú por ID"""
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT id, platillo1, platillo2, platillo3, platillo4 FROM menus WHERE id = %s",
                (id_,)
            )
            r = cur.fetchone()
            return cls(r[0], r[1], r[2], r[3], r[4]) if r else None
        finally:
            cur.close()
            conn.close()

    def actualizar(self, platillo1=None, platillo2=None, platillo3=None, platillo4=None):
        """Actualiza los platillos del menú"""
        self.platillo1 = platillo1 or self.platillo1
        self.platillo2 = platillo2 or self.platillo2
        self.platillo3 = platillo3 or self.platillo3
        self.platillo4 = platillo4 or self.platillo4
        
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "UPDATE menus SET platillo1=%s, platillo2=%s, platillo3=%s, platillo4=%s WHERE id=%s",
                (self.platillo1, self.platillo2, self.platillo3, self.platillo4, self.id)
            )
            conn.commit()
        finally:
            cur.close()
            conn.close()

    def eliminar(self):
        """Elimina el menú de la base de datos"""
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute("DELETE FROM menus WHERE id=%s", (self.id,))
            conn.commit()
        finally:
            cur.close()
            conn.close()

    def __str__(self):
        return f"Menú ID {self.id}: {self.platillo1}, {self.platillo2}, {self.platillo3}, {self.platillo4}"