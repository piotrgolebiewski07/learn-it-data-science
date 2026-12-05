import plotly.express as px
import pandas as pd

# Wczytanie wbudowanego datasetu
df = px.data.gapminder()

df = df[df['year'] == 2007]

# Scatter plot
fig = px.scatter(df,
    x='gdpPercap',
    y='lifeExp',
    size='pop', # rozmiar bąbelków
    color='continent', # kolor według kontynentu
    hover_name='country', # nazwa przy najechaniu
    size_max=60,
    range_x=[100, 100000],
    range_y=[25, 90],
    log_x=True, # skala logarytmiczna
    title='Gapminder: wskaźnik zamożności')


fig.show()