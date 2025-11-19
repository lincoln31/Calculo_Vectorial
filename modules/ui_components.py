import streamlit as st
import numpy as np

def mostrar_resultados(funcion_str, x0, y0, derivadas):
    """
    Muestra los resultados numéricos de los cálculos.
    """
    st.markdown(f"**Función:** `f(x,y) = {funcion_str}`")
    st.markdown(f"**Punto:** P({x0:.2f}, {y0:.2f})")
    
    if derivadas['fx'] is not None:
        st.markdown("---")
        st.markdown("### Derivadas Parciales")
        st.latex(f"\\frac{{\\partial f}}{{\\partial x}} = {derivadas['fx_sym']}")
        st.markdown(f"En P: **{derivadas['fx']:.4f}**")
        
        st.latex(f"\\frac{{\\partial f}}{{\\partial y}} = {derivadas['fy_sym']}")
        st.markdown(f"En P: **{derivadas['fy']:.4f}**")
        
        st.markdown("---")
        st.markdown("### Gradiente")
        st.latex(f"\\nabla f = ({derivadas['fx']:.4f}, {derivadas['fy']:.4f})")
        st.markdown(f"**Magnitud:** {derivadas['magnitud']:.4f}")
        
        st.markdown("---")
        st.markdown("### Plano Tangente")
        st.latex(f"z = f(x_0,y_0) + f_x(x-x_0) + f_y(y-y_0)")
        st.info("El plano tangente se muestra en rojo semitransparente")

def mostrar_feedback_contextual(derivadas, x0, y0):
    """
    Proporciona feedback contextual dinámico basado en los valores actuales.
    """
    if derivadas['fx'] is None:
        return
    
    fx = derivadas['fx']
    fy = derivadas['fy']
    magnitud = derivadas['magnitud']
    
    feedback = []
    
    # Análisis de punto crítico
    if abs(fx) < 0.01 and abs(fy) < 0.01:
        feedback.append("🎯 **¡Punto crítico encontrado!** El gradiente es aproximadamente cero. Esto podría ser un máximo, mínimo o punto silla.")
    
    # Análisis de magnitud
    if magnitud > 2.0:
        feedback.append("⚡ **Pendiente pronunciada:** La función crece muy rápido en este punto. La magnitud del gradiente es grande.")
    elif magnitud < 0.5 and magnitud > 0.01:
        feedback.append("📉 **Pendiente suave:** La función cambia lentamente aquí. La superficie es relativamente plana.")
    
    # Análisis de dirección
    if abs(fx) < 0.01 and abs(fy) > 0.1:
        feedback.append("↕️ **Cambio solo en Y:** La función no cambia en dirección x (∂f/∂x ≈ 0), pero sí en dirección y.")
    elif abs(fy) < 0.01 and abs(fx) > 0.1:
        feedback.append("↔️ **Cambio solo en X:** La función no cambia en dirección y (∂f/∂y ≈ 0), pero sí en dirección x.")
    
    # Análisis de signos
    if fx > 0 and fy > 0:
        feedback.append("↗️ **Crecimiento:** La función crece tanto en x como en y. El gradiente apunta al primer cuadrante.")
    elif fx < 0 and fy < 0:
        feedback.append("↙️ **Decrecimiento:** La función decrece tanto en x como en y. El gradiente apunta al tercer cuadrante.")
    elif fx > 0 and fy < 0:
        feedback.append("↘️ **Crece en X, decrece en Y:** Comportamiento mixto. Posible punto silla cercano.")
    elif fx < 0 and fy > 0:
        feedback.append("↖️ **Decrece en X, crece en Y:** Comportamiento mixto. Posible punto silla cercano.")
    
    # Análisis de simetría
    if abs(abs(fx) - abs(fy)) < 0.1 and magnitud > 0.1:
        feedback.append("⚖️ **Cambio simétrico:** Las derivadas parciales tienen magnitudes similares. El gradiente apunta en diagonal.")
    
    # Mostrar feedback
    for msg in feedback:
        st.markdown(msg)
    
    if not feedback:
        st.markdown("📊 Explora moviendo los sliders para ver cómo cambian las derivadas y el gradiente.")

def obtener_leccion_tutorial(leccion_num):
    """
    Retorna la información de una lección específica.
    """
    from modules.tutorial import LECCIONES
    if 0 <= leccion_num < len(LECCIONES):
        return LECCIONES[leccion_num]
    return None

def mostrar_puntos_criticos(puntos_criticos):
    """
    Muestra un panel con la lista de puntos críticos encontrados.
    """
    if not puntos_criticos:
        st.info("No se encontraron puntos críticos en la región especificada. Intenta ajustar el rango o la resolución.")
        return
    
    # Verificar calidad de los resultados
    max_magnitud = max(p['magnitud'] for p in puntos_criticos)
    
    if max_magnitud > 1e-6:
        st.warning(f"⚠️ Algunos puntos tienen |∇f| > 1e-6 (máx: {max_magnitud:.2e}). Considera aumentar la resolución o verificar manualmente.")
    else:
        st.success(f"✅ Se encontraron {len(puntos_criticos)} punto(s) crítico(s) válido(s)")
    
    # Agrupar por tipo
    por_tipo = {}
    for punto in puntos_criticos:
        tipo = punto['tipo']
        if tipo not in por_tipo:
            por_tipo[tipo] = []
        por_tipo[tipo].append(punto)
    
    # Mostrar cada tipo
    iconos = {
        'Mínimo Local': '🟢',
        'Máximo Local': '🔴',
        'Punto Silla': '🟠',
        'Indeterminado': '⚪'
    }
    
    for tipo, puntos in por_tipo.items():
        st.markdown(f"### {iconos.get(tipo, '⚫')} {tipo} ({len(puntos)})")
        
        for i, punto in enumerate(puntos, 1):
            # Indicador de calidad
            calidad = "✓" if punto['magnitud'] < 1e-8 else "⚠"
            
            with st.expander(f"{calidad} Punto {i}: ({punto['x']:.3f}, {punto['y']:.3f})"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.metric("Coordenada X", f"{punto['x']:.6f}")
                    st.metric("Coordenada Y", f"{punto['y']:.6f}")
                
                with col2:
                    st.metric("Valor f(x,y)", f"{punto['z']:.6f}")
                    
                    # Color según calidad
                    if punto['magnitud'] < 1e-8:
                        st.metric("Magnitud ∇f", f"{punto['magnitud']:.2e}", delta="Excelente", delta_color="normal")
                    elif punto['magnitud'] < 1e-6:
                        st.metric("Magnitud ∇f", f"{punto['magnitud']:.2e}", delta="Bueno", delta_color="normal")
                    else:
                        st.metric("Magnitud ∇f", f"{punto['magnitud']:.2e}", delta="Revisar", delta_color="inverse")
                
                # Explicación del tipo
                if tipo == "Mínimo Local":
                    st.info("📉 En este punto la función alcanza un valor mínimo local. La superficie forma un 'valle'.")
                elif tipo == "Máximo Local":
                    st.info("📈 En este punto la función alcanza un valor máximo local. La superficie forma una 'colina'.")
                elif tipo == "Punto Silla":
                    st.warning("🏔️ Este es un punto silla: la función crece en una dirección pero decrece en otra, como una silla de montar.")
                else:
                    st.info("❓ No se pudo determinar el tipo de punto crítico con certeza.")

def mostrar_info_hessiana():
    """
    Muestra información sobre la matriz Hessiana y el método de búsqueda.
    """
    st.markdown("""
    ### � Métsodo de Búsqueda
    
    **1. Resolución Simbólica (si está activada):**
    - Intenta resolver fx = 0, fy = 0 algebraicamente
    - Soluciones exactas cuando es posible
    - Rápido para funciones simples
    
    **2. Búsqueda Numérica + Refinamiento:**
    - Evalúa |∇f| en una grilla de puntos
    - Identifica candidatos (mínimos locales de |∇f|)
    - Refina cada candidato con método de Newton (nsolve)
    - Verifica que |∇f| < tolerancia (típicamente 1e-8)
    - Agrupa puntos cercanos para eliminar duplicados
    
    ### 📐 Clasificación con Matriz Hessiana
    
    La matriz Hessiana contiene las segundas derivadas:
    """)
    
    st.latex(r"H = \begin{bmatrix} f_{xx} & f_{xy} \\ f_{yx} & f_{yy} \end{bmatrix}")
    
    st.markdown("""
    **Criterio de clasificación:**
    
    Sea D = det(H) = f_xx · f_yy - f_xy²
    
    - Si D > 0 y f_xx > 0 → **Mínimo local** 🟢
    - Si D > 0 y f_xx < 0 → **Máximo local** 🔴
    - Si D < 0 → **Punto silla** 🟠
    - Si D = 0 → **Indeterminado** ⚪
    
    ### ✓ Indicadores de Calidad
    
    - **|∇f| < 1e-8:** Excelente (punto crítico válido)
    - **|∇f| < 1e-6:** Bueno (aceptable)
    - **|∇f| > 1e-6:** Revisar (puede ser falso positivo)
    """)

def mostrar_explicacion():
    """
    Muestra la explicación teórica de los conceptos.
    """
    st.markdown("""
    ### 🎓 Derivadas Parciales
    
    Las derivadas parciales miden cómo cambia la función cuando variamos una sola variable:
    - **∂f/∂x**: tasa de cambio en dirección x
    - **∂f/∂y**: tasa de cambio en dirección y
    
    ### 📐 Gradiente
    
    El gradiente es un vector que apunta en la dirección de máximo crecimiento:
    
    """)
    st.latex(r"\nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}\right)")
    
    st.markdown("""
    **Propiedades:**
    - Apunta hacia donde la función crece más rápido
    - Es perpendicular a las curvas de nivel
    - Su magnitud indica qué tan rápido crece
    
    ### 🔷 Plano Tangente
    
    El plano tangente es la mejor aproximación lineal de la superficie en un punto:
    
    """)
    st.latex(r"z = f(x_0,y_0) + f_x(x_0,y_0)(x-x_0) + f_y(x_0,y_0)(y-y_0)")
    
    st.markdown("""
    - Toca la superficie exactamente en el punto P
    - Tiene la misma pendiente que la superficie en ese punto
    - El gradiente es perpendicular a este plano
    
    ### 🎯 Interpretación Geométrica
    
    - **Superficie**: representa la función f(x,y)
    - **Punto rojo**: punto de evaluación P(x₀, y₀)
    - **Plano rojo**: plano tangente en P
    - **Flecha verde**: vector gradiente (dirección de máximo crecimiento)
    - **Flechas naranjas**: campo vectorial del gradiente en varios puntos
    """)
