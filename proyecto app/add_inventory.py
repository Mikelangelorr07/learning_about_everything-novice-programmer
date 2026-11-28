

print("Digite el nombre del producto a añadir")
new_product_name = input(">")

print("Digite el stock inicial del producto nuevo")
initial_stock = int(input(">"))

#'nombre':new_product_name,'stock':initial_stock
inventario = []

inventario.append({'nombre':new_product_name,'stock':initial_stock})

print(f"se ha añadido: {inventario[0]['nombre']} con stock inicial: {inventario[0]['stock']}")