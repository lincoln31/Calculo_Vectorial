# 📐 Plataforma Interactiva de Cálculo Vectorial

Herramienta educativa interactiva para visualizar y comprender conceptos de cálculo vectorial en 3D.

## 🎯 Características

### Visualización
- ✅ Visualización 3D interactiva de funciones f(x,y)
- ✅ Curvas de nivel 2D con gradiente superpuesto
- ✅ Representación del vector gradiente
- ✅ Plano tangente en tiempo real
- ✅ Campo vectorial opcional
- ✅ **Búsqueda y visualización de puntos críticos** 🆕

### Aprendizaje
- ✅ **Modo Tutorial Guiado** con 9 lecciones progresivas
- ✅ **Feedback contextual dinámico** en tiempo real
- ✅ **Clasificación automática de puntos críticos** con Hessiana 🆕
- ✅ Explicaciones teóricas integradas
- ✅ Objetivos claros por lección
- ✅ Sistema de progreso y seguimiento

### Análisis Avanzado
- ✅ Búsqueda numérica de puntos críticos
- ✅ Clasificación con matriz Hessiana (mínimos, máximos, puntos silla)
- ✅ Marcadores de colores por tipo de punto
- ✅ Panel detallado con coordenadas y valores

### Interacción
- ✅ Interfaz intuitiva con sliders
- ✅ Dos modos: Tutorial y Exploración Libre
- ✅ Cálculo automático de derivadas parciales
- ✅ Parámetros ajustables de búsqueda

## 🚀 Instalación

1. Clona o descarga el proyecto
2. Instala las dependencias:

```bash
pip install -r requirements.txt
```

## ▶️ Ejecución

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

## 📚 Uso

### Modo Tutorial Guiado (Recomendado para principiantes)

1. **Selecciona "🎓 Tutorial Guiado"** en el sidebar
2. **Sigue las 8 lecciones** en orden progresivo:
   - Introducción a funciones 3D
   - Derivadas parciales
   - Vector gradiente
   - Curvas de nivel y perpendicularidad
   - Plano tangente
   - Puntos silla
   - Campos vectoriales
   - Funciones trigonométricas
3. **Lee los objetivos** de cada lección
4. **Observa el feedback en tiempo real** que explica lo que estás viendo
5. **Marca como completada** y avanza a la siguiente

### Modo Exploración Libre

1. **Selecciona "🔬 Exploración Libre"** en el sidebar
2. **Ingresa una función** personalizada (ej: `x**2 + y**2`, `sin(x)*cos(y)`)
3. **Ajusta el punto** de evaluación con los sliders x₀ y y₀
4. **Activa/desactiva** visualizaciones (plano tangente, gradiente, campo vectorial, curvas de nivel)
5. **Explora** la superficie rotando y haciendo zoom en el gráfico 3D
6. **Lee el análisis contextual** que se actualiza automáticamente
7. **Consulta la teoría** en la sección expandible

## 🧮 Ejemplos de Funciones

- Paraboloide: `x**2 + y**2` (1 mínimo en el origen)
- Silla de montar: `x**2 - y**2` (1 punto silla en el origen)
- Ondas: `sin(x)*cos(y)` (múltiples extremos)
- Gaussiana: `exp(-(x**2 + y**2))` (1 máximo en el origen)
- Producto: `x*y` (1 punto silla en el origen)
- Compleja: `x**2 + 2*y**2 - x*y` (1 mínimo)

## 📁 Estructura del Proyecto

```
/project
├── app.py                      # Aplicación principal
├── requirements.txt            # Dependencias
├── README.md                   # Documentación
├── /modules
│   ├── __init__.py
│   ├── calculus.py            # Cálculos matemáticos
│   ├── visualization.py       # Gráficos 3D
│   └── ui_components.py       # Componentes de interfaz
└── /assets
    └── /images
```

## 🛠 Tecnologías

- **Python 3.10+**
- **Streamlit**: Interfaz web interactiva
- **Plotly**: Visualización 3D
- **SymPy**: Cálculo simbólico
- **NumPy**: Operaciones numéricas

## 📖 Conceptos Cubiertos

### Conceptos Matemáticos
- Derivadas parciales (∂f/∂x, ∂f/∂y)
- Vector gradiente (∇f)
- Plano tangente
- Curvas de nivel
- Campo vectorial
- Puntos críticos (máximos, mínimos, puntos silla)

### Interpretación Geométrica
- Perpendicularidad del gradiente a curvas de nivel
- Dirección de máximo crecimiento
- Aproximación lineal con plano tangente
- Visualización de cambios en múltiples direcciones

### Feedback Contextual Incluye
- Detección de puntos críticos
- Análisis de magnitud del gradiente
- Interpretación de signos de derivadas
- Identificación de comportamientos especiales

## 👨‍💻 Autor

Proyecto desarrollado para Cálculo Vectorial

## 📄 Licencia

Libre para uso educativo
