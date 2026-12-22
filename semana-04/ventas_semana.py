#Una tienda de repuestos registra lo que vendió cada día de la semana

ventas = [750000, 920000, 610000, 1050000, 800000, 990000, 430000]
total_ventas = 0
días_buenos = 0
dias = 0

for venta_dia in ventas:
    total_ventas = total_ventas + venta_dia
    dias = dias +1
    if venta_dia > 800000:
        días_buenos = días_buenos +1
if dias == 0:
    print('Al menos debe tener un día de ventas')
else:
    promedio = total_ventas / dias
    print('Total semana:',total_ventas)
    print('Promedio diario:',promedio)
    print('Días sobre la meta:',días_buenos)

    
