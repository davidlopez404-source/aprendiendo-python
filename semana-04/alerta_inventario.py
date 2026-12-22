#alerta de inventario en bodega

def clasificar_stock(unidades):
    if unidades == 0:
        return 'Agotado'
    elif unidades <= 20:
        return 'Bajo'
    else:
        return 'Normal'

existencias = [35, 0, 12, -4, 50, 7, 0, 20, 21]
cantidad_valida = 0
suma_cantidad = 0
cantidad_agotados = 0
cantidad_bajos = 0
cantidad_normales = 0
total_cajas = 0

for cantidad  in existencias:
    if cantidad < 0:
        print('Dato inválido:',cantidad)
    else:
        cantidad_valida = cantidad_valida + 1
        suma_cantidad = suma_cantidad + cantidad
        tipo = clasificar_stock(cantidad)
        if tipo == 'Agotado':
            cantidad_agotados = cantidad_agotados + 1
        elif tipo == 'Bajo':
            cantidad_bajos = cantidad_bajos + 1
        else:
            cantidad_normales = cantidad_normales + 1
        if (tipo == 'Agotado' or tipo == 'Bajo') and (50 - cantidad ) % 12 > 0:
            cantidad_cajas = ( (50 - cantidad ) // 12 ) + 1
            total_cajas = total_cajas + cantidad_cajas

        elif (tipo == 'Agotado' or tipo == 'Bajo') and (50 - cantidad ) % 12 == 0:
            cantidad_cajas = ( (50 - cantidad ) // 12 )
            total_cajas = total_cajas + cantidad_cajas
        


if cantidad_valida == 0:
    print('Sin productos válidos')
else:
    porcentaje_alerta = (( cantidad_agotados + cantidad_bajos )/ cantidad_valida)*100
    print('Productos válidos:',cantidad_valida)
    print('Agotados:',cantidad_agotados)
    print('Bajos:',cantidad_bajos)
    print('Normales:',cantidad_normales)
    print('Unidades en bodega:',suma_cantidad)
    print('Cajas a pedir:',total_cajas)
    print('Porcentaje en alerta:',porcentaje_alerta)
