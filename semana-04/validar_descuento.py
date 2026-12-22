
def validar_descuento(porcentaje):
    if 50 < porcentaje or porcentaje <= 0:
        descuento = 'Datos no válidos'
    else:
        descuento = 'válido'
    return descuento

try:
    desc = float(input('Descuento: '))
    total = validar_descuento(desc)
    print('Descuento:',total)
except:
    print('Error: ingrese solo números')
        
