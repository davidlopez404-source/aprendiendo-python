#cuántas unidades vendió cada vendedor ayer

suma_total = 0
cantidad = 0

while True:
    parcial = input('Unidades: ')
    if parcial == 'done':
        break                               # sale del bucle
    try:
        unidades = int(parcial)                    # 1. convertir el dato
        suma_total = suma_total + unidades             # 2. sumar el total
        cantidad = cantidad + 1                 # 3. cuenta cada dato ingresado
    except:
        print('Dato inválido')

if cantidad == 0:
    print('No se ingresaron datos')
else:
    promedio = suma_total / cantidad
    print('Total:',suma_total,'| Cantidad:',cantidad,'| Promedio:',promedio)
print('Terminé')


