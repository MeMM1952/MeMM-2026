"""
==========================================
PROYECTO FINAL: SISTEMA DE GESTIÓN DE PRODUCTOS
ALUMNA: María Elena Mazzeo
DNI: 10240528
CURSO: 26206
==========================================
"""
"""
Este sistema, compuesto por una tabla de productos y un menú de gestión, está pensado como una base adaptable para controlar el stock de materiales en cualquier obra en construcción.


Módulo PRINCIPAL del proyecto
    Contiene las importaciones tanto del módulo de base de datos como del de funciones, y es el módulo principal a través del cual se ejecuta el programa en su totalidad.
    Un bucle infinito (while True) permite recorrer las distintas opciones del programa, elegir una de ellas, cumplir la demanda y volver al menú principal.
    El funcionamiento interno de cada opción, sus requisitos, demandas y validaciones, se encuentran en el Módulo de Funciones.
    El tercer elemento es el Módulo de Base de Datos, en el cual se crea la tabla que da origen al sistema. A través de SQLite3 —siendo este el motor de base de datos— se administra directamente, mediante sentencias SQL, el archivo inventario.db, el cual guarda de forma permanente los datos que el usuario va creando.
"""

import database

import funciones

# import configuracion   
# import pandas as database (elijo hacer las filas dentro de python) 

database.crear_tabla()

while True:
    funciones.encabezado() 
    funciones.menu()
    opcion = input("Ingresá una de las 7 opciones presentadas: ").strip() 

    
    if opcion == "1":
        funciones.cargar_producto()

    elif opcion == "2":
        funciones.ver_stock()

    elif opcion == "3":
        funciones.actualizar_stock()

    elif opcion == "4":
        funciones.eliminar()

    elif opcion == "5":
        funciones.buscar()
          
    elif opcion == "6":
        funciones.ver_reporte_min_stock()

    elif opcion == "7":
        print("Saliendo del Sistema. ¡Hasta la próxima!")
        break
    else:
        print("Opción inválida. Elegí una opcion del 1 al 7")
        
