# Resumen de ventas de la semana
contador = 0
total = 0
mejor_dia = None
peor_dia = None

for venta in [12, 8, 15, 0, 20, 9]:
    if venta == 0:
        continue                      # día sin ventas: no cuenta
    contador = contador + 1
    total = total + venta
    if mejor_dia is None or venta > mejor_dia:
        mejor_dia = venta
    if peor_dia is None or venta < peor_dia:
        peor_dia = venta

print('Días con ventas:',contador)
print('Total vendido:',total)
print('Mejor venta:',mejor_dia)
print('Peor venta:',peor_dia)
