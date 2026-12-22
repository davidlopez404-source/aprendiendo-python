#Pedir ventas una por una con el mensaje Venta (o fin para terminar)


cantidad_ventas = 0
total_ventas = 0
mayor_venta = None
menor_venta = None

while True:
    venta = input('Venta (o fin para terminar): ')
    if venta == 'fin':
        break
    try:
        venta_unica = float(venta)
        if venta_unica <= 0:
            print('Venta inválida: no puede ser negativa o cero')
            continue
        else:
            cantidad_ventas = cantidad_ventas + 1
            total_ventas = total_ventas + venta_unica
            if mayor_venta is None or venta_unica > mayor_venta:
                mayor_venta = venta_unica
            if menor_venta is None or venta_unica < menor_venta:
                menor_venta = venta_unica
    except:
        print('Dato inválido, escribe un número')
    

if total_ventas == 0:
    print('No se registraron ventas')
else:
    promedio_ventas = (total_ventas)/cantidad_ventas
    print('cantidad de ventas válidas:',cantidad_ventas)
    print('Total de ventas:',total_ventas)
    print('Venta mayor:',mayor_venta)
    print('Venta menor:',menor_venta)
    print('Promedio de ventas:',promedio_ventas)
    
