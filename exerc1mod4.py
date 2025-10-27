import plotly.express as px

from enum import Enum



class Grafico ( Enum ) :
    HISTOGRAMA = 1
    DISPERSAO = 2
    BARRA = 3
    PIZZA = 4
    TEMPORAL = 5

#tipo de gráfico
tipo = 5

if Grafico.HISTOGRAMA.value == tipo:
    #histograma
    df = px.data.tips()
    fig = px.histogram(df, x='total_bill')
    fig.show()
elif   Grafico.DISPERSAO.value == tipo:
    #dispersão
    df = px.data.iris()
    fig = px.scatter(df, x='sepal_width', y='sepal_length', color='species', symbol='species')
    fig.show()

    #dispersão 3d
    df = px.data.iris()
    fig = px.scatter_3d(df, x='sepal_length', y='sepal_width',z="petal_width", color='species', symbol='species')
    fig.show()

elif Grafico.BARRA.value == tipo:
    #barras coloridas
    long_df = px.data.medals_long()
    fig = px.bar(long_df, x='nation', y='count', color='medal', title='medalhas olimpiadas')
    fig.show()

elif Grafico.PIZZA.value == tipo:

    #pizza
    df = px.data.tips()
    fig = px.pie(df, values='tip', names='day')
    fig.show()
elif Grafico.TEMPORAL.value == tipo:
    #temporal
    df = px.data.gapminder().query("continent=='Oceania'")
    fig = px.line(df, x='year', y='lifeExp', color='country')
    fig.show()