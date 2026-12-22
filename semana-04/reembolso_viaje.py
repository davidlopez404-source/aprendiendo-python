#reembolso de gastos de viaje

def calcular_reembolso(total):
    if total > 800000:
        return 800000
    else:
        return total

cantidad_gastos = 0
mayor_gasto = None
requieren_factura = 0
total_gastado = 0

while True:
    gasto = input('Gasto: ')
    if gasto == 'fin':
        break
    try:
        gasto_parcial = float(gasto)
    except:
        print('Dato no numérico')
    if gasto_parcial <= 0:
        print('Gasto inválido')
    else:
        cantidad_gastos = cantidad_gastos + 1
        total_gastado = total_gastado + gasto_parcial
        if mayor_gasto is None or gasto_parcial > mayor_gasto:
            mayor_gasto = gasto_parcial
        if gasto_parcial > 200000:
            requieren_factura = requieren_factura + 1
if cantidad_gastos == 0:
    print('Sin gastos válidos')
else:
    reembolso = calcular_reembolso(total_gastado)
    print('Gastos válidos:',cantidad_gastos)
    print('Total gastado:',total_gastado)
    print('Mayor gasto:',mayor_gasto)
    print('Requieren factura:',requieren_factura)
    print('Reembolso:',reembolso)
            
                              
        
