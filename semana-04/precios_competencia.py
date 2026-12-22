#Análisis de precios de la competencia

cantidad_competidores = 0
total_precio = 0
precio_alto = None
precio_bajo =None

for precio in [450, 0, 380, 520, 0, 410]:
    if precio == 0:
        continue
    cantidad_competidores = cantidad_competidores + 1
    total_precio = total_precio + precio
    if precio_alto is None or precio > precio_alto:
        precio_alto = precio
    if precio_bajo is None or precio < precio_bajo:
        precio_bajo = precio
precio_prom = total_precio / cantidad_competidores

print('Competidores con precio:',cantidad_competidores)
print('Precio promedio:',precio_prom)
print('Precio más alto:',precio_alto)
print('Precio más bajo:',precio_bajo)
    
    
