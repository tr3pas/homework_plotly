import plotly.express as px
import pandas as pd

# df = px.data.gapminder()

# fig = px.scatter(
#     df[df['year'] == 2007],
#     x="gdpPercap",
#     y="lifeExp",
#     color="continent",
#     size="pop",
#     hover_name="country",
#     log_x=True,
#     title="Взаємозв'язок між ВВП і тривалістю життя (2007 р.)"
# )

# fig.show()

# df = pd.DataFrame({
#     'data': pd.date_range(start='2023-01-01', periods=7, freq='D'),
#     "A": [10, 12, 9, 14, 20, 18, 22],
#     "B": [5, 7, 3, 10, 12, 11, 15],
#     "C": [8, 6, 10, 9, 13, 17, 19]
# })


# fig = px.go.figure(df, x='data', y=['A', 'B', 'C'], title='Графік лінійних даних')
# fig2 = px.scatter(df, x='data', y=['A', 'B', 'C'], mode='lines+markers', title='Продажі трьох відділів за тиждень', xaxis_title='Дата', yaxis_title='Продажі')
# fig2.update_layout(legend=dict(x=0.1, y=1.2), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
# fig2.show()

import plotly.graph_objects as go

# Дані
dates = [
    '2023-01-01', '2023-01-02', '2023-01-03',
    '2023-01-04', '2023-01-05', '2023-01-06',
    '2023-01-07'
]

series_a = [10, 12, 9, 14, 20, 18, 22]
series_b = [5, 7, 3, 10, 12, 11, 15]
series_c = [8, 6, 10, 9, 13, 17, 19]

# Створення фігури
fig = go.Figure()

# Додавання трьох серій
fig.add_trace(go.Scatter(
    x=dates,
    y=series_a,
    mode='lines+markers',
    name='Серія A',
    line=dict(color='blue')
))

fig.add_trace(go.Scatter(
    x=dates,
    y=series_b,
    mode='lines+markers',
    name='Серія B',
    line=dict(color='red')
))

fig.add_trace(go.Scatter(
    x=dates,
    y=series_c,
    mode='lines+markers',
    name='Серія C',
    line=dict(color='green')
))

# Налаштування діаграми
fig.update_layout(
    title=dict(
        text='Продажі трьох відділів за тиждень',
        font=dict(size=24, family='Arial', color='black')
    ),

    xaxis_title='Дата',
    yaxis_title='Шт.',

    legend=dict(
        x=0.1,
        y=1.2,
        orientation='h'
    ),

    paper_bgcolor='lightgray',
    plot_bgcolor='white',

    font=dict(
        family='Arial',
        size=14,
        color='black'
    )
)

# Відображення діаграми
fig.show()