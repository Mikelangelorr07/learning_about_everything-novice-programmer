#creando una lista con "list"

lista = list(["chocolate", "katy", "chonto"])


cadena = "hola"

#devuelve la cantidad de elementos de la ista
cantidad_elementos = len(lista)


#agregando un elemento a la lista

lista.append("XD")

#agregando un elemento a la lista en un indice especifico

lista.insert(0,"pvta")

#agregando varios elementos a la lista
lista.extend(["heilen", 69, True])

#eliminando un elemto de la lista (por su indice) si se usan negativos elimina desde el ultimo en sentido contrario de la 
# lista desde el final al inicio

lista.pop(1)

#emoviendo un elemento de la lista por su valor

lista.remove("pvta")

#eliminando todos los elementos de la lista

#lista.clear()

#sort es para ordenar elementos pero no recibe STR
"""
lista.sort()

lista.sort(remove=True) #es para ordenar a la inversa

"""
#invirtiendo los elementos de una lista

lista.reverse()

print(lista)
