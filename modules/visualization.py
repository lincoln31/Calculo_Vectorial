import plotly.graph_objects as go
import numpy as np

def crear_superficie_3d(X, Y, Z, nombre="Superficie"):
    """
    Crea una superficie 3D con Plotly.
    """
    return go.Surface(
        x=X, y=Y, z=Z,
        colorscale='Viridis',
        name=nombre,
        opacity=0.9,
        showscale=True
    )

def crear_marcadores_puntos_criticos(puntos_criticos):
    """
    Crea marcadores 3D para los puntos críticos encontrados.
    
    Args:
        puntos_criticos: Lista de diccionarios con info de cada punto
    
    Returns:
        Lista de trazas de Plotly para agregar al gráfico
    """
    trazas = []
    
    if not puntos_criticos:
        return trazas
    
    # Agrupar por tipo para mejor visualización
    tipos = {}
    for punto in puntos_criticos:
        tipo = punto['tipo']
        if tipo not in tipos:
            tipos[tipo] = {'x': [], 'y': [], 'z': [], 'color': punto['color']}
        tipos[tipo]['x'].append(punto['x'])
        tipos[tipo]['y'].append(punto['y'])
        tipos[tipo]['z'].append(punto['z'])
    
    # Crear una traza por tipo
    simbolos = {
        'Mínimo Local': 'diamond',
        'Máximo Local': 'circle',
        'Punto Silla': 'square',
        'Indeterminado': 'x'
    }
    
    for tipo, datos in tipos.items():
        traza = go.Scatter3d(
            x=datos['x'],
            y=datos['y'],
            z=datos['z'],
            mode='markers',
            marker=dict(
                size=12,
                color=datos['color'],
                symbol=simbolos.get(tipo, 'circle'),
                line=dict(color='white', width=2)
            ),
            name=f'{tipo} ({len(datos["x"])})',
            text=[f'{tipo}<br>({x:.2f}, {y:.2f}, {z:.2f})' 
                  for x, y, z in zip(datos['x'], datos['y'], datos['z'])],
            hoverinfo='text'
        )
        trazas.append(traza)
    
    return trazas

def crear_plano_tangente_3d(X, Y, Z):
    """
    Crea el plano tangente como superficie semitransparente.
    """
    return go.Surface(
        x=X, y=Y, z=Z,
        colorscale='Reds',
        name='Plano Tangente',
        opacity=0.5,
        showscale=False
    )

def crear_vector_gradiente(x0, y0, z0, fx, fy, escala=1.0):
    """
    Crea una flecha 3D representando el vector gradiente.
    """
    # Normalizar para visualización
    magnitud = np.sqrt(fx**2 + fy**2)
    if magnitud > 0:
        fx_norm = fx / magnitud * escala
        fy_norm = fy / magnitud * escala
    else:
        fx_norm, fy_norm = 0, 0
    
    return go.Scatter3d(
        x=[x0, x0 + fx_norm],
        y=[y0, y0 + fy_norm],
        z=[z0, z0],
        mode='lines+markers',
        line=dict(color='green', width=6),
        marker=dict(size=[4, 8], color='green', symbol=['circle', 'diamond']),
        name='∇f (Gradiente)'
    )

def crear_curvas_nivel(X, Y, Z, x0, y0, derivadas):
    """
    Crea un gráfico 2D de curvas de nivel con el gradiente superpuesto.
    """
    fig = go.Figure()
    
    # Curvas de nivel
    fig.add_trace(go.Contour(
        x=X[0, :],
        y=Y[:, 0],
        z=Z,
        colorscale='Viridis',
        contours=dict(
            showlabels=True,
            labelfont=dict(size=10, color='white')
        ),
        name='Curvas de nivel',
        showscale=True
    ))
    
    # Punto de evaluación
    fig.add_trace(go.Scatter(
        x=[x0],
        y=[y0],
        mode='markers',
        marker=dict(size=12, color='red', symbol='circle'),
        name=f'Punto P({x0:.2f}, {y0:.2f})'
    ))
    
    # Vector gradiente
    if derivadas['fx'] is not None:
        magnitud = derivadas['magnitud']
        if magnitud > 0:
            # Escalar para visualización
            escala = 0.5
            fx_scaled = derivadas['fx'] / magnitud * escala
            fy_scaled = derivadas['fy'] / magnitud * escala
            
            # Flecha del gradiente
            fig.add_trace(go.Scatter(
                x=[x0, x0 + fx_scaled],
                y=[y0, y0 + fy_scaled],
                mode='lines+markers',
                line=dict(color='green', width=4),
                marker=dict(size=[8, 12], color='green', symbol=['circle', 'triangle-up']),
                name='∇f (Gradiente)'
            ))
            
            # Línea perpendicular (tangente a la curva de nivel)
            perp_x = -fy_scaled
            perp_y = fx_scaled
            fig.add_trace(go.Scatter(
                x=[x0 - perp_x, x0 + perp_x],
                y=[y0 - perp_y, y0 + perp_y],
                mode='lines',
                line=dict(color='orange', width=2, dash='dash'),
                name='Tangente a curva de nivel'
            ))
    
    fig.update_layout(
        title='Curvas de Nivel y Gradiente',
        xaxis_title='x',
        yaxis_title='y',
        height=500,
        showlegend=True,
        yaxis=dict(scaleanchor="x", scaleratio=1)
    )
    
    return fig
