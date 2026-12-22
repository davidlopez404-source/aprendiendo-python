#Una empresa de mensajería guarda cuántos días tardó cada envío del mes.

mas_lenta = None
llegada_tarde = 0
llegada_tiempo = 0

for tiempos in [2, 5, 1, -1, 3, 7, 4, -3, 2]:
    if tiempos <0:
        print('Dato inválido:',tiempos)
    else:
        if tiempos > 3:
            llegada_tarde = llegada_tarde + 1
        else:
            llegada_tiempo = llegada_tiempo + 1
        if mas_lenta is None or tiempos > mas_lenta:
                mas_lenta = tiempos

if llegada_tarde + llegada_tiempo ==0:
    print('Sin entregas válidas')
else:
    porcentaje_tardio = (llegada_tarde / (llegada_tarde + llegada_tiempo))*100
    print('Entregas válidas:',llegada_tarde + llegada_tiempo)
    print('Entrega más lenta:',mas_lenta)
    print('Tardías:',llegada_tarde)
    print('Porcentaje tardías:',porcentaje_tardio)
    
    
        
    
