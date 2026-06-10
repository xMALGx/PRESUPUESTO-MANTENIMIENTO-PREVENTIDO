# PRESUPUESTO MANTENIMIENTO PREVENTIVO
# ESTAMOS ORGANIZANDO EL MANTENIMIENTO DE UNA FLOTA DE CAMIONETAS FORD EXPLORER
# EN UNA EMPRESA. SE NECESITA REGISTRAR LOS REPUESTOS, SU PRECIO UNITARIO Y LA CANTIDAD
# QUE SE VA A COMPRAR.

#Creamos las listas

repuestos = []
precios = []
cantidades = []

print("-" * 50)
print("---PROGRAMA DE MANTENIMIENTO PREVENTIVO---")
print("---Escribe 'fin' si terminaste---")
print("-" * 50)

while True:
    nombre_del_repuesto = input("Ingrese el nombre del repuesto: ").lower().strip()
    if nombre_del_repuesto == "fin":
        break

    try: # USAMOS try para proteger las entradas de numero.
        cantidad = int(input("Cuantas unidades vas a llevar?: "))
        precio = float(input("Ingresa el costo del repuesto($): "))
    
        repuestos.append(nombre_del_repuesto)
        precios.append(precio)
        cantidades.append(cantidad)

    except ValueError: # NO escribir letras en donde van los numeros.
        print("ERROR: Por favor, ingresa solo numeros en precios y cantidad.!")
        continue

#Ahora agregamos el titulo del proceso.

print("-" * 50)
print("RESUMEN DE LA COTIZACION")
print("-" * 50)

#VARIABLES

total_presupuesto = 0

#LOGICA DEL PROGRAMA

for i in range(len(repuestos)):
    subtotal = precios[i] * cantidades[i]
    
    mensaje = ""
    if subtotal > 100:
        mensaje = "[COMPRA MAYORISTA]"
    
    total_presupuesto += subtotal

    print(f"{i+1}:. {repuestos[i].capitalize()}: {cantidades[i]} unid x ${precios[i]:.2f} = ${subtotal:.2f} {mensaje} ")

#SALIDA DE DATOS TOTAL A PAGAR
print(f"TOTAL A PAGAR: ${total_presupuesto:.2f}")

