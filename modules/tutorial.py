"""
Módulo de tutorial guiado para aprendizaje estructurado.
"""

LECCIONES = [
    {
        'titulo': 'Introducción - Funciones Simples',
        'descripcion': 'Comencemos con una función simple: un paraboloide. Observa cómo la superficie se curva hacia arriba.',
        'funcion': 'x**2 + y**2',
        'x0': 1.0,
        'y0': 1.0,
        'rango': 3,
        'mostrar_plano': False,
        'mostrar_gradiente': True,
        'mostrar_campo': False,
        'objetivos': [
            'Familiarizarte con la visualización 3D',
            'Entender qué es una función de dos variables',
            'Observar cómo cambia la altura (z) según x e y'
        ]
    },
    {
        'titulo': 'Derivadas Parciales',
        'descripcion': 'Las derivadas parciales miden cómo cambia la función en cada dirección. Mueve el punto y observa cómo cambian ∂f/∂x y ∂f/∂y.',
        'funcion': 'x**2 + y**2',
        'x0': 1.5,
        'y0': 0.5,
        'rango': 3,
        'mostrar_plano': False,
        'mostrar_gradiente': False,
        'mostrar_campo': False,
        'objetivos': [
            'Comprender qué mide cada derivada parcial',
            'Ver cómo ∂f/∂x cambia con x',
            'Ver cómo ∂f/∂y cambia con y',
            'Notar que en el origen ambas son cero'
        ]
    },
    {
        'titulo': 'El Vector Gradiente',
        'descripcion': 'El gradiente combina ambas derivadas en un vector. Apunta hacia donde la función crece más rápido.',
        'funcion': 'x**2 + y**2',
        'x0': 1.0,
        'y0': 1.0,
        'rango': 3,
        'mostrar_plano': False,
        'mostrar_gradiente': True,
        'mostrar_campo': False,
        'objetivos': [
            'Entender que ∇f = (∂f/∂x, ∂f/∂y)',
            'Ver que el gradiente apunta "cuesta arriba"',
            'Observar que su magnitud indica qué tan empinado es',
            'Notar que en el origen el gradiente es cero (punto crítico)'
        ]
    },
    {
        'titulo': 'Curvas de Nivel y Perpendicularidad',
        'descripcion': 'Las curvas de nivel son como las líneas de un mapa topográfico. El gradiente siempre es perpendicular a ellas.',
        'funcion': 'x**2 + y**2',
        'x0': 2.0,
        'y0': 1.0,
        'rango': 3,
        'mostrar_plano': False,
        'mostrar_gradiente': True,
        'mostrar_campo': False,
        'objetivos': [
            'Entender qué son las curvas de nivel',
            'Ver que el gradiente es perpendicular a las curvas',
            'Comprender por qué esto tiene sentido geométricamente',
            'Relacionar la vista 2D con la superficie 3D'
        ]
    },
    {
        'titulo': 'El Plano Tangente',
        'descripcion': 'El plano tangente es la mejor aproximación lineal de la superficie en un punto. Usa las derivadas parciales.',
        'funcion': 'x**2 + y**2',
        'x0': 1.0,
        'y0': 1.0,
        'rango': 3,
        'mostrar_plano': True,
        'mostrar_gradiente': True,
        'mostrar_campo': False,
        'objetivos': [
            'Ver cómo el plano "toca" la superficie en el punto',
            'Entender la fórmula del plano tangente',
            'Notar que el gradiente es perpendicular al plano',
            'Observar que es una buena aproximación cerca del punto'
        ]
    },
    {
        'titulo': 'Función Silla de Montar',
        'descripcion': 'No todas las funciones son simples. Esta tiene un punto silla: ni máximo ni mínimo.',
        'funcion': 'x**2 - y**2',
        'x0': 0.0,
        'y0': 0.0,
        'rango': 3,
        'mostrar_plano': True,
        'mostrar_gradiente': True,
        'mostrar_campo': False,
        'objetivos': [
            'Identificar un punto silla',
            'Ver que el gradiente es cero pero no es extremo',
            'Observar que en x crece pero en y decrece',
            'Entender la importancia de la segunda derivada'
        ]
    },
    {
        'titulo': 'Campo Vectorial del Gradiente',
        'descripcion': 'Veamos el gradiente en múltiples puntos simultáneamente. Esto muestra el "flujo" de la función.',
        'funcion': 'x**2 + y**2',
        'x0': 1.0,
        'y0': 1.0,
        'rango': 3,
        'mostrar_plano': False,
        'mostrar_gradiente': True,
        'mostrar_campo': True,
        'objetivos': [
            'Ver cómo varía el gradiente en diferentes puntos',
            'Observar que todos apuntan hacia afuera del origen',
            'Entender el concepto de campo vectorial',
            'Relacionar con flujo de calor o fluidos'
        ]
    },
    {
        'titulo': 'Funciones Trigonométricas',
        'descripcion': 'Las funciones pueden ser más complejas. Esta crea un patrón ondulado.',
        'funcion': 'sin(x)*cos(y)',
        'x0': 1.5,
        'y0': 1.5,
        'rango': 5,
        'mostrar_plano': True,
        'mostrar_gradiente': True,
        'mostrar_campo': False,
        'objetivos': [
            'Explorar funciones más complejas',
            'Ver múltiples máximos y mínimos',
            'Observar cómo el gradiente cambia de dirección',
            'Aplicar los mismos conceptos a cualquier función'
        ]
    },
    {
        'titulo': 'Búsqueda de Puntos Críticos',
        'descripcion': 'Aprende a encontrar y clasificar puntos críticos automáticamente. Activa la búsqueda en el sidebar.',
        'funcion': 'x**2 + y**2',
        'x0': 0.0,
        'y0': 0.0,
        'rango': 3,
        'mostrar_plano': False,
        'mostrar_gradiente': True,
        'mostrar_campo': False,
        'objetivos': [
            'Entender qué es un punto crítico (∇f = 0)',
            'Aprender a buscar puntos críticos numéricamente',
            'Comprender la clasificación con matriz Hessiana',
            'Distinguir entre mínimos, máximos y puntos silla'
        ]
    }
]

def inicializar_tutorial():
    """
    Inicializa el estado del tutorial.
    """
    return {
        'leccion_actual': 0,
        'completado': [False] * len(LECCIONES)
    }
