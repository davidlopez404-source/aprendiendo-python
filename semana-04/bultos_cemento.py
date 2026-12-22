#Una ferretería compra bultos de cemento a varios proveedores

mayor = None
menor = None
cantidad_precio_validos = 0

while True:
    precio_bulto = input('Precio: ')
    if precio_bulto == 'fin':
        break
    try:
        precio = float(precio_bulto)
        if mayor is None or precio > mayor:
            mayor = precio
            
        if menor is None or precio < menor:
            menor = precio
        cantidad_precio_validos = cantidad_precio_validos + 1
    except:
        print('Dato inválido')
if cantidad_precio_validos == 0:
    print('Sin precios válidos')
else:
    print('Mayor:',mayor)
    print('Menor:',menor)
