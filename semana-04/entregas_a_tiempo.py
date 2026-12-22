#medicion de tiempo en entregas

entrega_tiempo = 0
entrega_tarde = 0
datos_inválidos = 0

while True:
    dias = input('Días: ')
    if dias == 'fin':
        break
    try:
        tiempo_entrega = int(dias)
        if tiempo_entrega < 0:
            print('Dato inválido')
            datos_inválidos = datos_inválidos + 1
        elif tiempo_entrega <= 3:
            entrega_tiempo = entrega_tiempo + 1
        else:
            entrega_tarde = entrega_tarde + 1
    except:
        datos_inválidos = datos_inválidos + 1
        print('Dato inválido')
print('A tiempo:',entrega_tiempo,'| Tarde:',entrega_tarde,'| Inválidos:',datos_inválidos)
if entrega_tiempo == 0 and entrega_tarde == 0:
    print('Sin entregas válidas')
else:
    porcentaje = (entrega_tiempo) * 100 / (entrega_tiempo + entrega_tarde)
    print('Porcentaje a tiempo:',porcentaje,'%')
