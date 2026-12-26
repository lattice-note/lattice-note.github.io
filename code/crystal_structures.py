"""BCC・FCC・HCPをPlotlyで3D表示するコード

必要なもの: numpy, plotly
実行すると、ブラウザに図が3つ開きます。
"""

import numpy as np
import plotly.graph_objects as go

#----------BCC(α-Fe)----------
import numpy as np
import plotly.graph_objects as go

LATTICE_CONST = 2.8665 # 格子定数

coordinate = np.array([[0,0,0],
                      [1,0,0],
                      [0,1,0],
                      [1,1,0],
                      [0,0,1],
                      [1,0,1],
                      [0,1,1],
                      [1,1,1],
                      [0.5,0.5,0.5]])

coordinate *= LATTICE_CONST

line = []

color=["black"]*8
color.append("blue")
for i in range(len(coordinate)):
    for j in range(i + 1, len(coordinate)):
        distance = np.linalg.norm(coordinate[i] - coordinate[j])
        if np.isclose(distance, LATTICE_CONST):
            line.append(coordinate[i])
            line.append(coordinate[j])
            line.append([np.nan, np.nan, np.nan])

line = np.array(line)


fig = go.Figure(data=[go.Scatter3d(x=coordinate[:,0], y=coordinate[:,1], z=coordinate[:,2], mode='markers', marker=dict(size=5,color=color, opacity=1)),
                       go.Scatter3d(x=line[:,0], y=line[:,1], z=line[:,2], mode='lines', hoverinfo='skip')])

fig.update_layout(
    showlegend=False,
    height=600,
    scene=dict(
        xaxis=dict(range=[-0.5,3.4],title="X", backgroundcolor='rgb(240,240,240)'),
        yaxis=dict(range=[-0.5,3.4],title="Y", backgroundcolor='rgb(240,240,240)'),
        zaxis=dict(range=[-0.5,3.4],title="Z", backgroundcolor='rgb(240,240,240)')
    ))


fig.show()


#----------FCC(Al)----------
AL_LATTICE =4.05
al_coor=np.array([[0,0,0],
                      [1,0,0],
                      [0,1,0],
                      [1,1,0],
                      [0,0,1],
                      [1,0,1],
                      [0,1,1],
                      [1,1,1],
                      [0.5,0.5,0],
                      [0.5,0,0.5],
                      [0,0.5,0.5],
                      [1,0.5,0.5],
                      [0.5,1,0.5],
                      [0.5,0.5,1]])

al_coor *= AL_LATTICE

line=[]

for i in range(8):
    for j in range(i+1, 8):
        distance = np.linalg.norm(al_coor[i] - al_coor[j])
        if np.isclose(distance, AL_LATTICE):
                    line.append(al_coor[i])
                    line.append(al_coor[j])
                    line.append([np.nan, np.nan, np.nan])

line = np.array(line)


color=["black"]*8
for i in range(6):
       color.append("blue")
       
fig = go.Figure(data=[go.Scatter3d(x=al_coor[:,0], y=al_coor[:,1], z=al_coor[:,2], mode='markers', marker=dict(size=5,color=color, opacity=1)),
                       go.Scatter3d(x=line[:,0], y=line[:,1], z=line[:,2], mode='lines', hoverinfo='skip')])

fig.update_layout(
    showlegend=False,
    height=600,
    scene=dict(
        xaxis=dict(range=[-0.5,AL_LATTICE+0.5],title="X", backgroundcolor='rgb(240,240,240)'),
        yaxis=dict(range=[-0.5,AL_LATTICE+0.5],title="Y", backgroundcolor='rgb(240,240,240)'),
        zaxis=dict(range=[-0.5,AL_LATTICE+0.5],title="Z", backgroundcolor='rgb(240,240,240)')
    ))


fig.show()

#----------HCP(Mg)----------
def lattice_hcp_draw(coor, lattice, c, num):

    line=[]
    for i in range(num):
        for j in range(i+1, num):
            distance = np.linalg.norm(coor[i]-coor[j])
            if np.isclose(distance, lattice):
                                line.append(coor[i])
                                line.append(coor[j])
                                line.append([np.nan, np.nan, np.nan])
            elif np.isclose(distance, c):
                    line.append(coor[i])
                    line.append(coor[j])
                    line.append([np.nan, np.nan, np.nan])
    line = np.array(line)
    
    color=["black"]*num
    for i in range(len(coor) - num):
           color.append("blue")
           
    fig = go.Figure(data=[go.Scatter3d(x=coor[:,0], y=coor[:,1], z=coor[:,2], mode='markers', marker=dict(size=5,color=color, opacity=1)),
                           go.Scatter3d(x=line[:,0], y=line[:,1], z=line[:,2], mode='lines', hoverinfo='skip')])
    
    fig.update_layout(
        showlegend=False,
        height=600,
        scene=dict(
            xaxis=dict(title="X", backgroundcolor='rgb(240,240,240)'),
            yaxis=dict(title="Y", backgroundcolor='rgb(240,240,240)'),
            zaxis=dict(range=[-0.5, c+0.5],title="Z", backgroundcolor='rgb(240,240,240)'),
            aspectmode="data"
        ))
    
    
    return fig.show()

LATTICE_A = 3.2094
LATTICE_B = 5.2103
sin_60 = np.sin(np.radians(60))


coor_hcp = np.array([[0,0,0],
                    [LATTICE_A*sin_60, LATTICE_A/2, 0],
                    [LATTICE_A*sin_60, 3*LATTICE_A/2, 0],
                    [0, 2*LATTICE_A, 0],
                    [-LATTICE_A*sin_60, LATTICE_A/2,0],
                    [-LATTICE_A*sin_60, 3*LATTICE_A/2,0],
                    [0,0,LATTICE_B],
                    [LATTICE_A*sin_60, LATTICE_A/2, LATTICE_B],
                    [LATTICE_A*sin_60, 3*LATTICE_A/2, LATTICE_B],
                    [0, 2*LATTICE_A, LATTICE_B],
                    [-LATTICE_A*sin_60, LATTICE_A/2,LATTICE_B],
                    [-LATTICE_A*sin_60, 3*LATTICE_A/2,LATTICE_B],
                    [0,LATTICE_A,0],
                    [0,LATTICE_A,LATTICE_B],
                    [(3**0.5)/3*LATTICE_A,LATTICE_A, LATTICE_B/2],
                    [-(3**0.5)/6*LATTICE_A, LATTICE_A/2, LATTICE_B/2],
                    [-(3**0.5)/6*LATTICE_A, 3*LATTICE_A/2,LATTICE_B/2],
                    ])
num_line = 12
lattice_hcp_draw(coor_hcp, LATTICE_A, LATTICE_B, num_line)