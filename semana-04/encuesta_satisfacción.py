#encuesta de satisfacción

validas = 0
descartadas = 0
suma_calificaciones = 0

while True:
    calificacion = input('Calificación: ')
    if calificacion == 'fin':
        break
    try:
        parcial = int(calificacion)
        if parcial < 1 or parcial > 5:
            print('Encuesta descartada')
            descartadas = descartadas + 1
        else:
            suma_calificaciones = suma_calificaciones + parcial
            validas = validas + 1
    except:
        print('Encuesta descartada')
        descartadas = descartadas + 1

if validas == 0:
    print('Sin encuestas válidas | Descartadas:',descartadas)
else:
    promedio = suma_calificaciones / validas
    print('Promedio:',promedio,'| Válidas:',validas,'| Descartadas:',descartadas)
