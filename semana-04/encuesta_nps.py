#encuesta de satisfacción de un cliente
#Saber cuántas respuestas válidas hubo, cuántos promotores, pasivos y detractores, cuál fue el peor puntaje y cuál es el NPS.

def clasificar_respuesta(puntaje):
    if 0 <= puntaje <= 6:
        return 'Detractor'
    elif puntaje == 7 or puntaje == 8:
        return 'Pasivo'
    elif puntaje == 9 or puntaje == 10:
        return 'Promotor'
cantidad_validos = 0
cantidad_invalidos = 0
cantidad_detractor = 0
cantidad_pasivo = 0
cantidad_promotor = 0
peor_puntaje = None
while True:
    score = input('Puntaje: ')
    if score == 'fin':
        break
    try:
        resultado_score = int(score)
    except:
        cantidad_invalidos = cantidad_invalidos + 1
        print('Dato no numérico')
        continue
    if resultado_score < 0 or resultado_score > 10:
        cantidad_invalidos = cantidad_invalidos + 1
        print('Puntaje fuera de rango')
        continue
    else:
        cantidad_validos = cantidad_validos + 1
        resultado_final = clasificar_respuesta(resultado_score)
        if resultado_final == 'Detractor':
            cantidad_detractor = cantidad_detractor + 1
        elif resultado_final == 'Pasivo':
            cantidad_pasivo = cantidad_pasivo + 1
        else:
            cantidad_promotor = cantidad_promotor + 1
        if peor_puntaje is None or resultado_score < peor_puntaje:
            peor_puntaje = resultado_score
if cantidad_validos == 0:
    print('Sin respuestas válidas')
else:
    NPS = ((cantidad_promotor - cantidad_detractor) * 100) / cantidad_validos
    print('Respuestas válidas:',cantidad_validos)
    print('Promotores:',cantidad_promotor)
    print('Pasivos:',cantidad_pasivo)
    print('Detractores:',cantidad_detractor)
    print('Peor puntaje:',peor_puntaje)
    print('NPS:',NPS)
    
        
            
            
            
        
    
