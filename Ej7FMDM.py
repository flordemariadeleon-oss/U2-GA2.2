#FLOR DE MARIA DE LEON MONTES
#5TO COMPUTACION A
precio = input("Introduce el precio del producto con dos decimales: ")
print(precio[:precio.find('.')],'qutzales y', precio[precio.find('.')+1:], 'centimos.')
