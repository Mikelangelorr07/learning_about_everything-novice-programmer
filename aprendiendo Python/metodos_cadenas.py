#dir: te permite ver que funciones puedes hacer con el valor de las variables
#dependiendo del tipo de dato que sea
"""
variable1 = "hola"

resultado = dir(variable1)
print (resultado)
"""


#UPPER: convertir datos a mayusculas

print ("holacocacola".upper()) 

#tambien se puede:

variable2 = "Que pasa Calabaziña"

mayusc = variable2.upper()

print (mayusc)

#y tambien sin una variable inicial

mayuscula = "texto de ejemplo".upper()

print (mayuscula)

"""igual sirve para LOWER (minusculas) y CAPITALIZE (mayuscula inicial)"""

#buscar cadena en otra cadena (FIND) - cuando no encuentra nada devuelve -1
"""
busqueda_find = variable2.find("e")

print (busqueda_find)

#buscar cadena en otra cadena (INDEX) - cuando no encuentra nada devuelve una excepcion (ERROR)

busqueda_index= variable2.index("C")

print(busqueda_index)

"""

#si es numerico, devuelve true de lo contrario, false

es_numerico = variable2.isnumeric()

print(es_numerico)

#si es alfanumerico, devuelve true de lo contrario, false

es_alphanumerico = variable2.isalpha()

print(es_alphanumerico)

#buscar cadena en otra cadena - devuelve la cantidad de veces que coincida

contar_coincidencia = variable2.count("a")

print(contar_coincidencia)

#contamos cuantos caracteres tiene una cadena

contar_caracteres = len(variable2)

print (contar_caracteres)

#veificamos si una cadena empieza con otra cadena dada, si es asi, devuelve true