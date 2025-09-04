# Ejercicio: Limpieza y Transformación de Datos con Pandas

En este ejercicio vas a trabajar con un dataset real de **Netflix** para
practicar la limpieza y transformación de datos usando `pandas`.

------------------------------------------------------------------------

## 📂 Dataset sugerido

Usaremos el dataset de Netflix disponible en Kaggle: [Netflix
Data](https://www.kaggle.com/datasets/ariyoomotade/netflix-data-cleaning-analysis-and-visualization).\
Descargá el archivo `.csv` y guárdalo en tu carpeta de proyectos.

------------------------------------------------------------------------

## 🎯 Objetivos del ejercicio

### 1. Exploración inicial

-   Cargar el dataset con `pandas`.
-   Mostrar las primeras filas usando `.head()`.
-   Consultar la dimensión del dataset con `.shape`.
-   Revisar los tipos de datos y valores nulos con `.info()` y
    `.isnull().sum()`.

### 2. Limpieza de datos

-   Identificar cuántos **valores nulos** hay en cada columna.
-   Eliminar columnas que no aporten valor al análisis (por ejemplo,
    `show_id` si no es necesario).
-   Reemplazar valores faltantes:
    -   Si `director` está vacío, reemplazar con `"Desconocido"`.
    -   Si `country` está vacío, reemplazar con `"No especificado"`.

### 3. Transformaciones

-   Convertir `release_year` a tipo **entero** (`int`).
-   Convertir `date_added` a tipo \*\*datetime\`.
-   Crear una nueva columna `año_agregado` a partir de `date_added`.
-   En la columna `listed_in`, quedarte únicamente con la **primera
    categoría** (antes de la coma).

### 4. Análisis

-   Contar cuántas **películas** y cuántas **series** hay en el dataset.
-   Mostrar el **top 10 de países** con más contenido en Netflix.
-   Identificar el **año con más estrenos** en la plataforma.
-   Calcular el **promedio de duración de las películas**.

### 5. Extra (opcional)

-   Crear un gráfico de barras con el número de estrenos por año.
-   Exportar el DataFrame limpio en un archivo `netflix_clean.csv`.

------------------------------------------------------------------------

## ✅ Entregables

1.  Un Jupyter Notebook (`netflix_cleaning.ipynb`) con el código y las
    respuestas a las preguntas.
2.  El archivo limpio `netflix_clean.csv` generado con `pandas`.
