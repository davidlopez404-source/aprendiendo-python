#Una distribuidora te pide revisar su cartera. No se sabe cuántas facturas hay

numero_facturas_criticas = 0
factura_invalidas = 0
valor_factura = 0
valor_critico = 0

while True:
    dias = input('Días de atraso: ')
    if dias == 'fin':
        break
    valor = input('Valor: ')
    try:
        cantidad_dias = int(dias)
        monto_factura = float(valor)
        if cantidad_dias < 0 or monto_factura < 0:
            factura_invalidas = factura_invalidas +1
            print('Factura inválida')
        elif cantidad_dias <= 90:
            valor_factura = valor_factura + monto_factura
        else:
            numero_facturas_criticas = numero_facturas_criticas + 1
            valor_critico = valor_critico + monto_factura
    except:
        factura_invalidas = factura_invalidas +1
        print('Factura inválida')

print('Críticas:',numero_facturas_criticas,'| Valor crítico:',valor_critico,'| Inválidas:',factura_invalidas)
if (valor_critico + valor_factura) == 0:
    print('Sin facturas válidas')
else:
    porcentaje_riesgo = (valor_critico * 100) /(valor_critico + valor_factura)
    print('Porcentaje en riesgo:',porcentaje_riesgo)


