def Registrar_libros(invetario,codigo,titulo,autor,cantidad,precio):
    if codigo in [libro["codigo"]for libro in inventario]:
        print("Error: El codigo del libro ya existe . No se puede registrar el libro.")
        return inventario
    libro={
        "codigo":codigo,
        "titulo":titulo,
        "autor":autor,
        "cantidad":cantidad,
        "precio":precio
    }

    inventario.append(libro)
    print("libro registrado con exito")
    return inventario

def imprimir_menu():
    print("1.Registrar libro")
    print("2.Buscar libro")
    print("3.Actualizar stock")
    print("4. Mostrar inventario")
    print("5.Mostrar libro mas caro")
    print("6.Eliminar libro")
    print("7.Salir")
# Programa principal 
inventario =[]
while True:
    imprimir_menu()

    try:
        opcion=int(input("Ingrese una opcion (1-7):"))
        if opcion not in [1,2,3,4,5,6,7]:
            print("Opcion no valida. Por favor seleccione una opcion del 1 al 7.")
    except ValueError:
        print("Error: Ingrese un numero valido.")

        if opcion== 1:
            print("Registrar libro")
            codigo= input("Ingrese el codigo del libro")
            titulo= input("Ingrese el titulo del libro")
            autor= input("Ingrese el autor del libro")
            while True:
                try:
                    cantidad= int(input("Ingrese la cantidad de stock."))
                    if cantidad < 0:
                        print("Error: La cantidad no puede ser negativa.")
                    else:
                        break
                except ValueError:
                    print("ERROR: Por favor ingrese un numero valido para la cantidad.")
            
            while True:
                try:
                    precio= int(input("Ingrese el precio del libro."))
                    if precio < 0:
                        print("Error: el precio  no puede ser negativo.")
                    else:
                        break
                except ValueError:
                    print("ERROR: Por favor ingrese un numero valido para el precio.") 
            inventario = Registrar_libros(inventario,codigo,titulo,autor,cantidad,precio)   





                
        