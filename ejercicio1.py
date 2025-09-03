import pandas as pd


ventas = pd.read_csv("./csv/ventas.csv")

def salto():
   print ('\n')

th_k = {
    "id": "id",
    "producto": "producto",
    "cantidad": "cantidad",
    "monto": "monto",
    "fecha": "fecha"
}

# Análisis básico
    #1. Calcular el total de ventas (suma de la columna monto).
    #2. Calcular el monto promedio por transacción.
    #3. Identificar la venta más grande y el producto correspondiente.

choice = input("Seleccione una opción\n\n 1: Total de ventas\n 2: Promedio por transacción\n 3: Venta más grande \n ")

if choice == '1':
    salto()
    total = sum(ventas[th_k['monto']])
    print(f"Total ventas: ${total}")
elif choice == '2':
    
    total = sum(ventas[th_k['monto']])
    promedio = total / len(ventas)
    print(f"Monto promedio por transacción: ${promedio:.2f}")
elif choice == '3':
    indice_max = ventas[th_k['monto']].idxmax() #return the index of the max value in the list
    venta_max = ventas.loc[indice_max] 
    print(f"Venta más grande: ${venta_max[th_k['monto']]} - Producto: {venta_max[th_k['producto']]}")
else:
    print("Opción no válida.")





