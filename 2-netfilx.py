import pandas as pd
import duckdb
df = pd.read_csv("netflix.csv")


columns = df.columns
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['release_year'] = df['release_year'].astype(int)
df['date_added_iso'] = df['date_added'].dt.strftime('%Y-%m-%dT%H:%M:%S')
df['año_agregado'] = df['date_added']
df['listed_in'] = list(map(lambda num: num.split(',')[0], df['listed_in'].tolist()))

tv_show = 'TV Show'
movie = 'Movie'

movies =  df[df['type'] == movie]
movies_per_country = df.groupby("country").size().sort_values(ascending=False)
# print(movies_per_country)
# print(df['country'].value_counts())


query = """
SELECT country, COUNT(*) AS cantidad_peliculas
FROM df
WHERE type = 'Movie'
GROUP BY country
ORDER BY cantidad_peliculas DESC
LIMIT 10
"""

resultado = duckdb.query(query).to_df()
print(resultado)