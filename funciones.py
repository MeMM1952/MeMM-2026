"""
Tiene todo el menú del programa a ejecutar con las validaciones.  El mismo se ejecutará a través de main.py  
"""
import database
#import sqlite3    # probando que todo el programa funcione en  un solo archivo, no me resultó claro y comprensible
# productos = []   estaba localizada acá, cuando se arma toda la programacion
# toda la sentencia siguiente para colorama, estamos diciendo que si está instalada colorama, importe los colores de textos (Fore), estilos (Style) y la función iniciadora (init)
try:
    from colorama import Fore, Style, init
    init(autoreset=True)  # activa el soporte de colores y restablece el color normal después de cada print.

except ImportError:     #  si colorama no está instalada
    class Dummy:        #  crea una clase falsa o simulada
        def __getattr__(self, name): return ""    # toda esta sentencia se ejecuta cuando se intenta acceder a atributos que no existen como GREEN, RED.  La sentencia devuelve un texto vacío en lugar de dar error
    Fore = Style = Dummy()    # dummy significa ficticio.  Si se coloca Fore.GREEN (CON UN ERROR DE ESCRITURA) en lugar de FORE.GREEN lo reemplaza por texto sin color pero no detiene el programa.  Acá importé Fore por eso se usa de ese modo (dado que se reconocen las mayúsculas y minúsculas).  


def encabezado(): #función para el encabezado del programa
    print(Fore.CYAN + Style.BRIGHT + "=" * 50)
    print(Fore.CYAN + Style.BRIGHT + "   SISTEMA DE GESTIÓN DE STOCK - Materiales")
    print(Fore.CYAN + Style.BRIGHT + "=" * 50)
# ----------------
def menu():  # desarrollo del menú con los distintos pasos y opciones a realizar
    print(Fore.CYAN + "\n--- MENÚ PRINCIPAL ---")
    print("1 - Ingresar Producto con nombre, descripción, cantidad, precio, categoría") # TEXTOS OBLIGATORIOS, todas las características del producto. Se tiene que poder volver a cargar productos hasta que cancelemos la opción. por lo tanto debe continuar preguntando si cargamos un nuevo producto
    print("2 - Visualizar productos")  # Mostrar datos de los productos registrados en el stock (guardados en: inventario.db) 
    print("3 - Actualizar producto") # Pedimos el ID del producto y podemos modificar alguno de sus datos (precio, cantidad, etc). Modifica el stock.  
    print("4 - Eliminar producto") # Buscamos el producto por su ID (no es el número de lista, no confundir)
    print("5 - Buscar productos") # por ID o bien nombre, categoría (esto último resultó más práctico).
    print("6 - Reporte productos mínimo stock") # Poner un valor de mínima para el stock de productos. Nos debe mostrar sólo los productos que tengan menor o igual valor de ese límite.  Habría que ver que cada producto tiene en realidad un límite de stock diferente, pero no lo consideramos en este programa.
    print(Fore.RED + "7 - Salir")

# --------------------------

def pedir_descripcion():   # usando verbos para las funciones que nos de idea exacta de qué hacer (acción de hacer algo)
    descrip = (input("Indica forma de presentación del material: ").strip()) # si viene en bolsas por kg, si son unidades, fardos, etc
    while descrip =="": 
        print("La descripcion no puede quedar vacía")  # vuelve al requrimiento de la descripcion
        print(input("Ingrese la unidad en que se mide el producto:").strip())
    return descrip  # se cierra la función 
# ----------------  
def pedir_cantidad(): 
    cant = input("Ingresa la cantidad del producto: ").strip()  #bucle que controle que no quede vacía la casilla de cantidad
    while not cant.isdigit() :          
        print("Error: ingresá un número entero válido.")
        cant = input("Ingresa la cantidad del producto: ").strip()
    return int(cant)   
# ----------------  
def pedir_valor(): 
    while True:
        precio_str = input("Ingresa el precio de venta del producto: $ ").strip()
        try:
            precio = float(precio_str)  # que pueda recibir decimales.  Ver que pueda tener decimales aun que sea .00
            if precio < 0:              # que se eviten los números negativos
                print("El precio no puede ser negativo.")
            else:                       # si el precio está bien ingresado se sale del bucle
                return precio
        except ValueError:               # indicar cómo se separan los decimales (punto, no coma)
            print("Error: ingresá un número válido (usá punto para decimales).")
# ----------------  
def pedir_categoria():
    categ = input("Ingresa la categoria que corresponde: ").strip()  # bucle que controle que no quede vacía la casilla de categoría
    while categ =="":               
        print("La categoría no puede quedar vacía")  # vuelve al requrimiento de la categoría
        categ = input("Categoría del producto: ").strip()
    return categ     # variable que devuelve el dato guardado
# ----------------
def cargar_producto():   # "1 - Ingresar Producto con nombre, descripción, cantidad, precio, categoría"
   
    continuar_cargando = "si"       # necesario para que se pueda continuar cargando productos sin volver menú ppal.  
    while continuar_cargando == "si":  
        print("---> Agregar producto")

        nombre = input("Nombre del producto: ").strip()   # es necesario que no quede vacío el renglón. generar un bucle infinito de advertencia   
        while nombre =="":
            print("El nombre no puede quedar vacío")  # vuelve al requrimiento del nombre
            nombre = input("Nombre del producto: ").strip()
        #  en este punto debo solicitar las funciones de las características del producto.  Las llamamos
        descrip = pedir_descripcion()
        cant = pedir_cantidad()
        precio = pedir_valor()
        categ = pedir_categoria()

# al haberse llenado los datos del producto, lo guardamos con append, trayendo todas las variables dentro de la lista productos

        database.guardar_producto(nombre, descrip, cant, precio, categ)
        print(f"{Fore.GREEN}✔ Producto guardado en la base de datos.")

        
# se vuelve a preguntar si se carga otro producto o no.  Si no se carga vuelve al menú ppal para elegir otra opción. 

        continuar_cargando = input("¿Cargar otro producto? (si/no): ").lower().strip()  


# --------------------------

def ver_stock():  # "2 - Visualizar productos"  

    print(Fore.CYAN + Style.BRIGHT + "-" * 92)     
    print(Fore.CYAN + Style.BRIGHT +
        f"{'ID':<4} | {'    Nombre':<26} | {'Descripción':<18} | {'Cant':>5} | {'Precio':>12} | {'Categoría':<15}"
    ) 
    print(Fore.CYAN + Style.BRIGHT + "-" * 92)

    filas = database.obtener_productos()
    

    #filas = database.obtener_productos()
    if not filas:
        print("No hay materiales registrados en el stock.")
    else:
        print(Fore.CYAN + "--> Materiales en stock:")
        for fila in filas:
            # fila es una tupla: (id, nombre, descripcion, cantidad, precio, categoria)
            print(f"ID: {fila[0]:<4} | {fila[1]:<22} | {fila[2]:<18} | {fila[3]:>5} | ${fila[4]:>11.2f} | {fila[5]:<15}")

# --------------------------

def actualizar_stock():  # "3 - Actualizar producto"

    ver_stock()   # 3 - comwenzamos en el punto 3, actualizar (posibilidad de modificar algún o algunos productos en una, más o todas sus características), mostrando la lista para luego poder elegir el producto por su id. 

# luego pedimos y validamos el id que ingresa el usuario y que será del producto objeto d modificación

    id_str = input("Ingresá el ID del producto a actualizar: ").strip()
    while not id_str.isdigit():
        print("Error: ingresá un número entero válido.")
        id_str = input("Ingresá el ID del producto a actualizar: ").strip()
    id_producto = int(id_str)

# el dato lo buscamos en el registro actual, en mi database.py

    producto = database.obtener_productos_por_id(id_producto)
    if producto is None:
        print(f"No existe un producto con el ID {id_producto}.")
        return   

# acá es práctico desempaquetar la tupla (que es como viene el dato) teniendo, contando el id, 6 elementos de info. la expresión siguiente es la que se utiliza para el desempaquetado de la tupla.  No es necesario que lleve paréntesis, si es fundamental la coma.  El primer elemento _ (guión bajo) está representando al id, que como el dato ya lo está tieniendo no lo guarda en una varialbe.
# se abreviaron las características (descripción, cantidad, categoría y se agregó a todos para esta nueva variable, la abreviatura de actual)  Necesitamos diferenciar el valor que viene con el nuevo que vendrá

    _, nombre_act, desc_act, cant_act, precio_act, cat_act = producto
    print("Presioná Enter para mantener el valor actual.")

# en las 3 características siguientes (2 acá y una al final) se pide texto solamente por lo cual la sintaxis es más sencilla
    nuevo_nombre = input(f"Nombre [{nombre_act}]: ").strip() or nombre_act
    nueva_desc = input(f"Descripción [{desc_act}]: ").strip() or desc_act

# ---------------
# para cantidad probamos que la cantidad no esté vacía (siendo un str)
    cant_str = input(f"Cantidad [{cant_act}]: ").strip()
    if cant_str == "":              
        nueva_cant = cant_act    # si es esta la situación, al darle Enter, queda el valor de cantidad original, sin cambio
    else:
        while not cant_str.isdigit():
            print("Error: ingresá un número entero válido.")
            cant_str = input(f"Cantidad [{cant_act}]: ").strip()
        nueva_cant = int(cant_str)

# ----------------
    # para el precio, las validaciones serían
    precio_str = input(f"Precio [{precio_act:.2f}]: ").strip()
    if precio_str == "":
        nuevo_precio = precio_act   # al dale Enter en este punto deja el precio actual

    else:
        while True:    # este bucle acá sería necesario para que si no deja el precio actual, sin modificación, vuelva a esctribir un precio.  
            try:      #  hay que corroborar con try / except que marque el error y siga el programa
                nuevo_precio = float(precio_str)
                if nuevo_precio < 0:
                    print("El precio no puede ser negativo.")
                    precio_str = input(f"Precio [{precio_act:.2f}]: ").strip()
                else:
                    break

            except ValueError:
                print("Error: ingresá un número válido (usá punto para decimales).")
                precio_str = input(f"Precio [{precio_act:.2f}]: ").strip()        # se incorpora el pedido de 2 decimales para que queden los valores encolumnados. 

# -------------
    nueva_cat = input(f"Categoría [{cat_act}]: ").strip() or cat_act

    database.actualizar_producto(id_producto, nuevo_nombre, nueva_desc, nueva_cant, nuevo_precio, nueva_cat)
    print(Fore.GREEN + "✔ Producto actualizado en la base de datos.")

# --------------------------

def eliminar():
    ver_stock()
    print(Fore.CYAN + Style.BRIGHT + "-" * 92)     
    print(Fore.CYAN + Style.BRIGHT +
        f"{'ID':<4} | {'    Nombre':<26} | {'Descripción':<18} | {'Cant':>5} | {'Precio':>12} | {'Categoría':<15}"
        ) 
    print(Fore.CYAN + Style.BRIGHT + "-" * 92)
    

    id_str = input("Ingresá el ID del producto a eliminar: ").strip()
    while not id_str.isdigit():
        print("Error: ingresá un número entero válido.")
        id_str = input("Ingresá el ID del producto a eliminar: ").strip()
    id_producto = int(id_str)

    producto = database.obtener_productos_por_id(id_producto)
    if producto is None:
        print(f"No existe un producto con el ID {id_producto}.")
        return

    confirmacion = input(f"{Fore.YELLOW}¿Seguro que querés eliminar {producto[1]}? (si/no): ")
    if confirmacion == "si":
        database.eliminar_producto(id_producto)
        print(f"{Fore.GREEN}✔ Producto eliminado de la base de datos.")  # otra manera de incorporar coloramaa través de format
        
    else:
        print(f"{Fore.RED} 🚫\tOperación cancelada.")
    
# --------------------------

def buscar():
    print(Fore.CYAN + Style.BRIGHT + "-" * 92)     
    print(Fore.CYAN + Style.BRIGHT +
        f"{'ID':<4} | {'    Nombre':<26} | {'Descripción':<18} | {'Cant':>5} | {'Precio':>12} | {'Categoría':<15}"
    ) 
    print(Fore.CYAN + Style.BRIGHT + "-" * 92)


    texto = input("Ingresá nombre o categoría a buscar: ").strip()
    while texto == "":
        print("Error: ingresá al menos una palabra para buscar.")
        texto = input("Ingresá nombre o categoría a buscar: ").strip()

    resultados = database.buscar_productos_por_texto(texto)


    if len(resultados) == 0:
        print(f"No se encontraron materiales que coincidan con '{texto}'.")
    else:
        print(f"--> Resultados encontrados para '{texto}':")
        for fila in resultados:
            # fila es una tupla: (id, nombre, descripcion, cantidad, precio, categoria)
            print(f"ID: {fila[0]:<4} | {fila[1]:<22} | {fila[2]:<18} | {fila[3]:>5} | ${fila[4]:>11.2f} | {fila[5]:<15}")

# --------------------------

def ver_reporte_min_stock():
    print(Fore.CYAN + Style.BRIGHT + "-" * 92)     
    print(Fore.CYAN + Style.BRIGHT +
            f"{'ID':<4} | {'    Nombre':<26} | {'Descripción':<18} | {'Cant':>5} | {'Precio':>12} | {'Categoría':<15}"
        ) 
    print(Fore.CYAN + Style.BRIGHT + "-" * 92)


    limite_str = input("Ingresá el límite mínimo de stock para el reporte: ").strip()
    while not limite_str.isdigit():
        print("Error: ingresá un número entero válido.")
        limite_str = input("Ingresá el límite mínimo de stock para el reporte: ").strip()
    limite = int(limite_str)

    resultados = database.obtener_productos_bajo_stock (limite)

    if len(resultados) == 0:
        print(f"✔ No hay materiales con stock menor o igual a {limite}.")
    else:
        print(Fore.YELLOW + f"⚠️\tMateriales con stock crítico (<= {limite}):")
        for fila in resultados:
            # print(f"ID: {fila[0]} | {fila[1]} ({fila[2]}) - Cant: {fila[3]} - Precio: ${fila[4]:.2f} - Cat: {fila[5]}")

            print(f"ID: {fila[0]:<4} | {fila[1]:<22} | {fila[2]:<18} | {fila[3]:>5} | ${fila[4]:>11.2f} | {fila[5]:<15}")  

# --------------------------
















