#Stock en cajas de 24 unidades cada una
#producto = "Cerveza Amstel caja x24 Unds."
#stock_inicial = 1
#no incluyo el precio porque no es relevante para mi caso
#print(f"Producto: {producto} | Stock: {stock_inicial}")

inventario = [{'nombre': "Cerveza Amstel caja x24 Unds.", 'stock':1}, {'nombre': "Cerveza Amstel Tostada 0.0 caja x24 Unds.", 'stock':1}]
#print(f"Producto: {inventario[0]['nombre']} | Stock: {inventario[0]['stock']}")
print("1. Ver primer producto")
print("2. Ver segundo producto")


eleccion = input("Elija un producto:")
if eleccion == "1":
    print(f"{inventario[0]['nombre']} | Stock: {inventario[0]['stock']}")
elif eleccion == "2":
    print(f"{inventario[1]['nombre']} | Stock: {inventario[1]['stock']}")
else:
    print("Dato invalido!")