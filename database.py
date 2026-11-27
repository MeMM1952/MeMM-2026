"""
Aquí estamos en el archivo de la Base de Datos.  Aquí es donde se crea la tabla del proyecto a través de las sentencias SQLite3 y permite su guardado permanente en el inventario.db

"""
import sqlite3  

def crear_tabla():
    conexion = sqlite3.connect("inventario.db")   # se establece la conexion con la base de datos inventario.py) 
    cursor = conexion.cursor()  # creamos el mensajero que es el cursor

    # creamos la tabla con las sentencias y sus modos propios de DB
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
    """)
    conexion.commit()    # gurdamos los cambios en forma permanente
    conexion.close()

def guardar_producto(nombre, descripcion, cantidad, precio, categoria):
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    cursor.execute("""
        INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
    """,(nombre, descripcion, cantidad, precio, categoria))

    conexion.commit()    # gurdamos los cambios en forma permanente en cada función
    conexion.close()

def obtener_productos():
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM productos")   
    filas = cursor.fetchall()
    conexion.close()
    return filas 

def obtener_productos_por_id(id_producto):
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    cursor.execute ("SELECT * FROM productos WHERE id = ?", (id_producto,))
    fila = cursor.fetchone()
    conexion.close()
    return fila 

def actualizar_producto(id_producto, nombre, descripcion, cantidad, precio, categoria):
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    cursor.execute("""
        UPDATE productos
        SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
        WHERE id = ?
    """, (nombre, descripcion, cantidad, precio, categoria, id_producto))
    conexion.commit()
    filas_afectadas = cursor.rowcount     # cambiar palabra por modificada 
    conexion.close()
    return filas_afectadas


def eliminar_producto(id_producto):
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
    conexion.commit()
    filas_afectadas = cursor.rowcount
    conexion.close()
    return filas_afectadas


def buscar_productos_por_texto(texto):
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    prod_buscado = f"%{texto}%"
    cursor.execute("SELECT * FROM productos WHERE nombre LIKE ? OR categoria LIKE ?", (prod_buscado, prod_buscado))
    filas = cursor.fetchall()
    conexion.close()
    return filas


def obtener_productos_bajo_stock(limite):
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM productos WHERE cantidad <= ?", (limite,))
    filas = cursor.fetchall()
    conexion.close()
    return filas

