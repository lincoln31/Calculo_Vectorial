import streamlit as st
import numpy as np
import plotly.graph_objects as go
from modules.calculus import calcular_derivadas, evaluar_funcion, calcular_plano_tangente, encontrar_puntos_criticos
from modules.visualization import crear_superficie_3d, crear_plano_tangente_3d, crear_vector_gradiente, crear_curvas_nivel, crear_marcadores_puntos_criticos
from modules.ui_components import mostrar_explicacion, mostrar_resultados, mostrar_feedback_contextual, obtener_leccion_tutorial, mostrar_puntos_criticos, mostrar_info_hessiana
from modules.tutorial import LECCIONES, inicializar_tutorial

st.set_page_config(page_title="Cálculo Vectorial Interactivo", layout="wide")

# Inicializar estado del tutorial
if 'modo_tutorial' not in st.session_state:
    st.session_state.modo_tutorial = False
if 'leccion_actual' not in st.session_state:
    st.session_state.leccion_actual = 0
if 'tutorial_completado' not in st.session_state:
    st.session_state.tutorial_completado = [False] * len(LECCIONES)

st.title("📐 Plataforma Interactiva de Cálculo Vectorial")
st.markdown("Explora funciones 3D, gradientes y planos tangentes en tiempo real")

# Sidebar para inputs
with st.sidebar:
    st.header("⚙️ Configuración")
    
    # Selector de modo
    modo = st.radio(
        "Modo de uso:",
        ["🎓 Tutorial Guiado", "🔬 Exploración Libre"],
        index=0 if st.session_state.modo_tutorial else 1
    )
    st.session_state.modo_tutorial = (modo == "🎓 Tutorial Guiado")
    
    st.markdown("---")
    
    # Si está en modo tutorial
    if st.session_state.modo_tutorial:
        st.subheader("📚 Lecciones")
        leccion_actual = st.session_state.leccion_actual
        
        # Mostrar progreso
        completadas = sum(st.session_state.tutorial_completado)
        st.progress(completadas / len(LECCIONES))
        st.caption(f"Progreso: {completadas}/{len(LECCIONES)} lecciones")
        
        # Selector de lección
        opciones_lecciones = []
        for i, leccion in enumerate(LECCIONES):
            check = "✅" if st.session_state.tutorial_completado[i] else "⭕"
            opciones_lecciones.append(f"{check} {i+1}. {leccion['titulo']}")
        
        seleccion = st.selectbox(
            "Selecciona una lección:",
            range(len(LECCIONES)),
            format_func=lambda x: opciones_lecciones[x],
            index=leccion_actual
        )
        st.session_state.leccion_actual = seleccion
        
        # Cargar configuración de la lección
        leccion = LECCIONES[seleccion]
        funcion_str = leccion['funcion']
        x0 = leccion['x0']
        y0 = leccion['y0']
        rango = leccion.get('rango', 5)
        mostrar_plano = leccion.get('mostrar_plano', True)
        mostrar_gradiente = leccion.get('mostrar_gradiente', True)
        mostrar_campo = leccion.get('mostrar_campo', False)
        
        st.markdown("---")
        if st.button("✓ Marcar como completada"):
            st.session_state.tutorial_completado[seleccion] = True
            st.rerun()
        
        if seleccion < len(LECCIONES) - 1:
            if st.button("➡️ Siguiente lección"):
                st.session_state.leccion_actual = seleccion + 1
                st.rerun()
    
    else:
        # Modo exploración libre
        funcion_str = st.text_input(
            "Función f(x,y):",
            value="x**2 + y**2",
            help="Usa x, y como variables. Ejemplos: x**2 + y**2, sin(x)*cos(y), x*y"
        )
        
        st.subheader("Punto de evaluación")
        x0 = st.slider("x₀", -5.0, 5.0, 1.0, 0.1)
        y0 = st.slider("y₀", -5.0, 5.0, 1.0, 0.1)
        
        st.subheader("Rango de visualización")
        rango = st.slider("Rango", 1, 10, 5)
        
        mostrar_plano = st.checkbox("Mostrar plano tangente", value=True)
        mostrar_gradiente = st.checkbox("Mostrar vector gradiente", value=True)
        mostrar_campo = st.checkbox("Mostrar campo vectorial", value=False)
    
    st.markdown("---")
    mostrar_curvas = st.checkbox("Mostrar curvas de nivel 2D", value=True)
    
    st.markdown("---")
    st.subheader("🎯 Puntos Críticos")
    buscar_criticos = st.checkbox("Buscar puntos críticos", value=False)
    
    if buscar_criticos:
        try_symbolic = st.checkbox(
            "Intentar resolución simbólica",
            value=True,
            help="Intenta resolver fx=0, fy=0 algebraicamente (más rápido y exacto cuando funciona)"
        )
        
        col_tol1, col_tol2 = st.columns(2)
        with col_tol1:
            tol_root = st.select_slider(
                "Tolerancia",
                options=[1e-10, 1e-9, 1e-8, 1e-7, 1e-6, 1e-5],
                value=1e-8,
                format_func=lambda x: f"{x:.0e}",
                help="Tolerancia para considerar ∇f = 0. Recomendado: 1e-8"
            )
        
        with col_tol2:
            resolucion = st.slider(
                "Resolución",
                min_value=51,
                max_value=151,
                value=101,
                step=10,
                help="Puntos en la grilla de búsqueda. Recomendado: 101"
            )

# Mostrar información de la lección si está en modo tutorial
if st.session_state.modo_tutorial:
    leccion = LECCIONES[st.session_state.leccion_actual]
    st.info(f"**Lección {st.session_state.leccion_actual + 1}: {leccion['titulo']}**\n\n{leccion['descripcion']}")

# Layout principal
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Visualización 3D")
    
    try:
        # Calcular derivadas y gradiente
        derivadas = calcular_derivadas(funcion_str, x0, y0)
        
        # Buscar puntos críticos si está activado
        puntos_criticos = []
        if buscar_criticos:
            with st.spinner("🔍 Buscando puntos críticos..."):
                puntos_criticos = encontrar_puntos_criticos(
                    funcion_str, 
                    rango, 
                    resolucion=resolucion,
                    tol_root=tol_root,
                    try_symbolic=try_symbolic
                )
        
        # Crear malla para la superficie
        x = np.linspace(-rango, rango, 50)
        y = np.linspace(-rango, rango, 50)
        X, Y = np.meshgrid(x, y)
        Z = evaluar_funcion(funcion_str, X, Y)
        
        # Crear figura
        fig = go.Figure()
        
        # Superficie principal
        fig.add_trace(crear_superficie_3d(X, Y, Z, "Superficie f(x,y)"))
        
        # Punto de evaluación
        z0 = evaluar_funcion(funcion_str, x0, y0)
        fig.add_trace(go.Scatter3d(
            x=[x0], y=[y0], z=[z0],
            mode='markers',
            marker=dict(size=8, color='red'),
            name=f'Punto P({x0:.2f}, {y0:.2f})'
        ))
        
        # Marcadores de puntos críticos
        if buscar_criticos and puntos_criticos:
            marcadores = crear_marcadores_puntos_criticos(puntos_criticos)
            for marcador in marcadores:
                fig.add_trace(marcador)
        
        # Plano tangente
        if mostrar_plano and derivadas['fx'] is not None:
            X_plano, Y_plano, Z_plano = calcular_plano_tangente(
                x0, y0, z0, derivadas['fx'], derivadas['fy'], x, y
            )
            fig.add_trace(crear_plano_tangente_3d(X_plano, Y_plano, Z_plano))
        
        # Vector gradiente
        if mostrar_gradiente and derivadas['fx'] is not None:
            fig.add_trace(crear_vector_gradiente(
                x0, y0, z0, derivadas['fx'], derivadas['fy']
            ))
        
        # Campo vectorial
        if mostrar_campo and derivadas['fx'] is not None:
            paso = rango // 2
            x_campo = np.linspace(-rango, rango, 8)
            y_campo = np.linspace(-rango, rango, 8)
            for xi in x_campo:
                for yi in y_campo:
                    derivs = calcular_derivadas(funcion_str, xi, yi)
                    zi = evaluar_funcion(funcion_str, xi, yi)
                    if derivs['fx'] is not None:
                        escala = 0.3
                        fig.add_trace(go.Scatter3d(
                            x=[xi, xi + derivs['fx']*escala],
                            y=[yi, yi + derivs['fy']*escala],
                            z=[zi, zi],
                            mode='lines',
                            line=dict(color='orange', width=2),
                            showlegend=False,
                            opacity=0.5
                        ))
        
        fig.update_layout(
            scene=dict(
                xaxis_title='x',
                yaxis_title='y',
                zaxis_title='z',
                camera=dict(eye=dict(x=1.5, y=1.5, z=1.3))
            ),
            height=600,
            showlegend=True
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
    except Exception as e:
        st.error(f"Error al procesar la función: {str(e)}")
        st.info("Verifica que la función esté bien escrita. Usa x, y como variables.")

with col2:
    st.subheader("📊 Resultados")
    
    try:
        mostrar_resultados(funcion_str, x0, y0, derivadas)
        
        # Feedback contextual dinámico
        st.markdown("---")
        st.subheader("💡 Análisis en Tiempo Real")
        mostrar_feedback_contextual(derivadas, x0, y0)
        
    except:
        st.warning("Ingresa una función válida para ver los resultados")

# Curvas de nivel 2D
if mostrar_curvas:
    st.subheader("📈 Curvas de Nivel (Vista 2D)")
    
    try:
        # Crear malla para curvas de nivel
        x = np.linspace(-rango, rango, 100)
        y = np.linspace(-rango, rango, 100)
        X_contour, Y_contour = np.meshgrid(x, y)
        Z_contour = evaluar_funcion(funcion_str, X_contour, Y_contour)
        
        fig_contour = crear_curvas_nivel(X_contour, Y_contour, Z_contour, x0, y0, derivadas)
        st.plotly_chart(fig_contour, use_container_width=True)
        
        st.info("💡 **Observa:** El vector gradiente (verde) es siempre perpendicular a las curvas de nivel. Esto significa que apunta en la dirección donde la función crece más rápido.")
        
    except Exception as e:
        st.error(f"Error al crear curvas de nivel: {str(e)}")

# Sección de explicación
with st.expander("📚 Conceptos Teóricos", expanded=False):
    mostrar_explicacion()

# Objetivos de la lección en modo tutorial
if st.session_state.modo_tutorial:
    with st.expander("🎯 Objetivos de esta lección", expanded=True):
        leccion = LECCIONES[st.session_state.leccion_actual]
        for objetivo in leccion['objetivos']:
            st.markdown(f"- {objetivo}")

# Panel de puntos críticos encontrados
if buscar_criticos:
    st.markdown("---")
    st.header("🎯 Puntos Críticos Encontrados")
    
    col_pc1, col_pc2 = st.columns([2, 1])
    
    with col_pc1:
        try:
            mostrar_puntos_criticos(puntos_criticos)
        except:
            st.warning("No se pudieron mostrar los puntos críticos")
    
    with col_pc2:
        with st.expander("ℹ️ ¿Cómo funciona?", expanded=False):
            mostrar_info_hessiana()

st.markdown("---")
st.caption("Desarrollado para Cálculo Vectorial | Python + Streamlit + Plotly")
