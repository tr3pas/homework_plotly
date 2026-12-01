# import plotly.graph_objects as go

# x=  [1, 2, 3, 4, 5]
# seriesA= [20, 22, 25, 23, 26]
# seriesB= [50, 45, 55, 60, 65]

# fig = go.Figure()

# fig.add_trace(go.Scatter(
#     x=x,
#     y=seriesA,
#     mode='lines+markers',
#     name='A',
#     yaxis='y'))\

# fig.add_trace(go.Scatter(
#     x=x,
#     y=seriesB,
#     mode='lines+markers',
#     name='B',
#     yaxis='y2'))

# fig.update_layout(
#     template='plotly_dark',
#     paper_bgcolor='#f0f0f0',
#     plot_bgcolor="#ffffff",
#     colorway=["#FF5733", "#33C9FF"],
#     title = 'Завднаяя 7',
#     xaxis=dict(title="Вісь X"),

#     yaxis=dict(title="Вісь Y (Серія 1)"),

#     yaxis2=dict(
#         title="Вісь Y2 (Серія 2)",
#         overlaying="y",
#         side="right"
#     )
# )

# fig.show()

"""

Завдання 2
Ви маєте DataFrame з даними про температуру у різних містах і хочете швидко побудувати лінійну діаграму для кожного міста.
DataFrame temperature_data містить колонки ["City", "Month", "Temperature"].
 Міста: ["Kyiv", "Lviv"]
 Місяці: ["January", "February", "March", "April"]
 Температури: [[-5, -3, 2, 10], [-7, -4, 1, 9]]
Завдання:
Створити DataFrame з наданими даними.
Побудувати лінійну діаграму за допомогою px.line, де вісь X — місяці, а вісь Y — температура, кольором розділити дані за містами.
Задати послідовність кольорів ["green", "orange"].
Додати заголовок графіка.

"""

import pandas as pd
import plotly.express as px

df = pd.DataFrame({

    'City':["Kyiv"]*4 + ["Lviv"]*4,
    'Month':["January", "February", "March", "April"] * 2,
    'Temperature':[-5, -3, 2, 10, -7, -4, 1, 9]
})

color = {"Kyiv":'green', 'Lviv':'orange'}

fig = px.line(df, x='Month', y='Temperature', color='City', title='Температура у Києві і Львові', color_discrete_map=color)
fig.show()