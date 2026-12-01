import plotly.graph_objects as go
import numpy as np

# Дані для прикладу
x = np.arange(1, 11)
y1 = np.random.randint(10, 100, 10)
y2 = np.random.randint(1000, 5000, 10)

# 2. Дві траси: перша на yaxis='y', друга на yaxis='y2'
trace1 = go.Scatter(x=x, y=y1, name="Серія 1", mode="lines+markers", yaxis="y")
trace2 = go.Scatter(x=x, y=y2, name="Серія 2", mode="lines+markers", yaxis="y2")

fig = go.Figure(data=[trace1, trace2])

fig.update_layout(
    # 3. Темний шаблон
    template="plotly_dark",

    # 4. Перевизначення кольорів фону та палітри ліній
    paper_bgcolor="#f0f0f0",
    plot_bgcolor="#ffffff",
    colorway=["#FF5733", "#33C9FF"],

    # 6. Заголовок та назви осей
    title="Графік із двома осями Y",
    xaxis=dict(title="Вісь X"),
    yaxis=dict(title="Вісь Y (Серія 1)"),

    # 5. Друга вісь Y праворуч
    yaxis2=dict(
        title="Вісь Y2 (Серія 2)",
        overlaying="y",
        side="right"
    )
)

# 7. Показ графіка
fig.show()