#Stock en cajas de 24 unidades cada una
#producto = "Cerveza Amstel caja x24 Unds."
#stock_inicial = 1
#no incluyo el precio porque no es relevante para mi caso
#print(f"Producto: {producto} | Stock: {stock_inicial}")
print("Gestor de Inventario by Mikelangelo")
print("seleccionar la opcion deseada:")

#base de datos (provicional) hecha en una lista con diccionarios
inventario = [{'nombre': "Cerveza Amstel caja x24 Unds.", 'stock':1}, {'nombre': "Cerveza Amstel Tostada 0.0 caja x24 Unds.", 'stock':1}]
#print(f"Producto: {inventario[0]['nombre']} | Stock: {inventario[0]['stock']}")
print("1. Ver primer producto")
print("2. Ver segundo producto")

indice = None
accion_1 = input("Elija un producto:")
if accion_1 == "1":
    indice = 0 #(f"{inventario[0]['nombre']} | Stock: {inventario[0]['stock']}")
elif accion_1 == "2":
    indice = 1 #(f"{inventario[1]['nombre']} | Stock: {inventario[1]['stock']}")
else:
    print("Dato invalido!")
    
if indice is not None:
    print(f"{inventario[indice]['nombre']} | Stock: {inventario[indice]['stock']}")

    print("Opciones:")
    print("1. Añadir stock (ENTRADA)")
    print("2. Restar stock(SALIDA)")

    accion_2 = input("Que desea hacer?: ")
    if accion_2 == "1":
        print("cuantas unidades desea añadir?")
        cantidad_sumar = int(input("indique numero:"))
        if cantidad_sumar > 0:
            inventario[indice]['stock'] = inventario[indice]['stock'] + cantidad_sumar
            print(f"se ha añadido (+) {cantidad_sumar} a: {inventario[indice]['nombre']} | Stock:{inventario[indice]['stock']}")
    elif accion_2 == "2":
        print("cuantas unidades desea restar?")
        cantidad_restar = int(input("indique numero:"))
        if cantidad_restar > 0:
            if inventario[indice]['stock'] >= cantidad_restar:
                inventario[indice]['stock'] = inventario[indice]['stock'] - cantidad_restar
                print(f"se ha restado (-) {cantidad_restar} a: {inventario[indice]['nombre']} | Stock:{inventario[indice]['stock']}")
            else :
                print("no puedes restar mas de lo que hay en stock")
        else:
            print("el numero debe ser mayor a 0")
    else:
        print("Opcion invalida!")


#print(f"{inventario[0]['nombre']} | Stock:"{inventario[0]['stock']} = {inventario[0]['stock']-1})
    