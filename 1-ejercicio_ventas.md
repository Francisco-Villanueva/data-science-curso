# 📝 Ejercicio de Análisis de Datos con Pandas

Archivo a usar: **ventas.csv**

```csv
id,producto,cantidad,monto,fecha
1,Mouse,2,500,2025-01-01
2,Teclado,1,1500,2025-01-02
3,Monitor,1,30000,2025-01-03
4,Mouse,1,250,2025-01-03
5,Notebook,1,250000,2025-01-04
6,Teclado,3,4500,2025-01-05
7,Mouse,5,1250,2025-01-06
8,Monitor,2,60000,2025-01-07
9,Notebook,1,260000,2025-01-08
10,Mouse,4,1000,2025-01-09
```

---

## 🎯 Objetivos

Practicar el uso de **pandas** para analizar datos reales en formato CSV.

---

## 📌 Consigna

1. **Lectura de datos**
   - Cargar el CSV en un DataFrame llamado `df`.
   - Mostrar las primeras filas con `df.head()`.

2. **Análisis básico**
   - Calcular el **total de ventas** (suma de la columna `monto`).
   - Calcular el **monto promedio por transacción**.
   - Identificar la **venta más grande** y el producto correspondiente.

3. **Agrupaciones**
   - Calcular el **total vendido por producto** (`groupby`).
   - Calcular la **cantidad de transacciones por producto**.
   - Calcular la **cantidad total de unidades vendidas por producto**.

4. **Fechas**
   - Convertir la columna `fecha` a formato de fecha (`datetime`).
   - Agrupar las ventas por día y mostrar cuánto se vendió en cada fecha.

5. **Extra (opcional)**
   - Graficar el **total de ventas por producto** en un gráfico de barras.
   - Guardar el resultado del análisis en un nuevo archivo llamado `resumen_ventas.csv`.

---

## ✅ Entregable

Un script en Python (`analisis_ventas.py` o un notebook `analisis_ventas.ipynb`) que realice todos los puntos de la consigna.
