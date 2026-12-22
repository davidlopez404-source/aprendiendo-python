#cuánto se vendió en el día, cuántas ventas hubo y cuántos errores de digitación cometió la cajera

ventas_totales = 0
errores_totales = 0
cantidad_ventas = 0

while True:
    venta = input('Venta: ')
    if venta == 'fin':
        break
    try:
        parcial = int(venta)
        ventas_totales = ventas_totales + parcial
        cantidad_ventas = cantidad_ventas + 1
    except:
        print('Error de digitación')
        errores_totales = errores_totales +1

print('Vendido:',ventas_totales, '| Ventas:',cantidad_ventas,'| Errores:',errores_totales)
    
