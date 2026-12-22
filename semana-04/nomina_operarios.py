#nómina semanal de operarios

def calcular_pago(horas,tarifa):
    if 0 <= horas <= 40:
        pago = tarifa * horas
    else:
        pago = (tarifa * 40) + ((horas - 40)* 1.5 * tarifa)
    return pago
tarifa_real = 20000
cantidad_operativos = 0
nomina_total = 0
cantidad_horas_extra = 0
cantidad_horas_normales = 0
mayor_horas = None
while True:
    horas_trabajadas = input('Horas: ')
    if horas_trabajadas == 'fin':
        break
    try:
        horas_finales = float(horas_trabajadas)
    except:
        print('Dato no numérico')
        continue
    if horas_finales < 0 or horas_finales > 60:
        print('Horas fuera de rango')
        continue
    else:
        cantidad_operativos = cantidad_operativos + 1
        pago_real = calcular_pago(horas_finales,tarifa_real)
        nomina_total = nomina_total + pago_real
        if horas_finales <= 40:
            cantidad_horas_normales = cantidad_horas_normales + 1            
        else:
            cantidad_horas_extra = cantidad_horas_extra + 1
        if mayor_horas is None or mayor_horas < horas_finales:
            mayor_horas = horas_finales
if cantidad_operativos == 0:
    print('Sin operarios válidos')
else:
    promedio_nomina = nomina_total / cantidad_operativos
    print('Operarios liquidados:',cantidad_operativos)
    print('Nómina total:',nomina_total)
    print('Mayor número de horas:',mayor_horas)
    print('Con horas extra:',cantidad_horas_extra)
    print('Pago promedio:',promedio_nomina)

        
        
    
