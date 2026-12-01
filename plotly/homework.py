import plotly.graph_objects as go
import numpy as np
import pandas as pd

# df = pd.DataFrame({
#     'Features1':np.random.randint(10.0, 100.0, 10),
#     'Features2':np.random.randint(10.0, 100.0, 10),
#     'Features3':np.random.randint(10.0, 100.0, 10),
#     'Category':np.random.choice(['A','B','C'], size=10)
# })

# color = {'A':'red','B':'blue','C':'green'}

# fig = go.Figure()

# for categ,color in color.items():
#     s = df[df['Category'] == categ]
#     fig.add_trace(go.Scatter3d(
#         x=s['Features1'],
#         y=s['Features2'],
#         z=s['Features3'],
#         mode='markers',
#         name=f'Категорія {categ}',
#         marker=dict(size=5,color=color,opacity=0.8)
#     ))
# fig.update_layout(
#     title='1 task',
#     scene=dict(
#         xaxis_title='X',
#         yaxis_title='Y',
#         zaxis_title='Z'
#     ),
#     width=700,
#     height=700
# )
# fig.show()



# df = pd.DataFrame({
#     'City': ['Нью-Йорк','Лос-Анджелес','Чикаго',"Х'юстон",'Фінікс'],
#     'Latitude':[40.7128,34.0522,41.8781,29.7604,33.4484],
#     'Longitude':[-74.0060,-118.2437,-87.6298,-95.3698,-112.0740],
#     'Sales':[1000,1500,800,1200,900]
#     })

# fig = go.Figure(go.Scattergeo(
#     lon=df['Longitude'],
#     lat=df['Latitude'],
#     text=df['City'],
#     mode='markers',
#     marker=dict(
#         size= df['Sales']/100,
#         color = df['Sales'],
#         colorscale= 'Viridis',
#         colorbar_title = "Продажі"
#         )
# ))


# fig.update_layout(
#     title = 'Продажі за містами',
#     geo = dict(
#         scope='usa',
#         projection_type='albers usa',
#         showland = True,
#         landcolor = 'rgb(217, 217, 217)',
#         subunitwidth=1,
#         countrywidth=1,
#         subunitcolor="rgb(255, 255, 255)",
#         countrycolor="rgb(255, 255, 255)"
#     )
# )

# fig.show()


x = np.linspace(-10,10,20)
y = np.linspace(-10,10,20)
x, y = np.meshgrid(x, y)
z = np.sin(np.sqrt(x**3 + y**3))