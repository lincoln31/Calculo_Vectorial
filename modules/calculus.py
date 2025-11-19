import sympy as sp
import numpy as np

def calcular_derivadas(funcion_str, x0, y0):
    """
    Calcula las derivadas parciales y el gradiente en un punto.
    """
    try:
        x, y = sp.symbols('x y')
        f = sp.sympify(funcion_str)
        
        # Derivadas parciales
        fx = sp.diff(f, x)
        fy = sp.diff(f, y)
        
        # Evaluar en el punto
        fx_val = float(fx.subs([(x, x0), (y, y0)]))
        fy_val = float(fy.subs([(x, x0), (y, y0)]))
        
        # Magnitud del gradiente
        magnitud = np.sqrt(fx_val**2 + fy_val**2)
        
        return {
            'f': f,
            'fx': fx_val,
            'fy': fy_val,
            'fx_sym': fx,
            'fy_sym': fy,
            'magnitud': magnitud,
            'gradiente': (fx_val, fy_val)
        }
    except Exception as e:
        return {
            'f': None,
            'fx': None,
            'fy': None,
            'fx_sym': None,
            'fy_sym': None,
            'magnitud': 0,
            'gradiente': (0, 0)
        }

def encontrar_puntos_criticos(funcion_str, rango, resolucion=101, tol_root=1e-8, 
                             tol_cluster=1e-6, try_symbolic=True):
    """
    Encuentra puntos críticos de forma robusta:
    1. Intenta resolución simbólica exacta
    2. Si falla, usa búsqueda numérica + refinamiento con nsolve
    3. Filtra por norma del gradiente < tol_root
    4. Agrupa puntos cercanos para eliminar duplicados
    
    Args:
        funcion_str: Función como string
        rango: Rango de búsqueda [-rango, rango]
        resolucion: Número de puntos en la grilla (default 101)
        tol_root: Tolerancia para considerar gradiente = 0 (default 1e-8)
        tol_cluster: Distancia para agrupar puntos duplicados (default 1e-6)
        try_symbolic: Intentar resolución simbólica primero (default True)
    
    Returns:
        Lista de puntos críticos encontrados
    """
    x, y = sp.symbols('x y')
    f = sp.sympify(funcion_str)
    fx = sp.diff(f, x)
    fy = sp.diff(f, y)
    
    puntos = []
    
    # 1) INTENTO SIMBÓLICO (rápido y exacto)
    if try_symbolic:
        try:
            sol = sp.solve([fx, fy], [x, y], dict=True)
            for s in sol:
                sx = s.get(x)
                sy = s.get(y)
                if sx is None or sy is None:
                    continue
                # Convertir a float si es posible
                try:
                    sx_f = float(sx)
                    sy_f = float(sy)
                    # Verificar que esté en el rango
                    if abs(sx_f) <= rango and abs(sy_f) <= rango:
                        puntos.append((sx_f, sy_f))
                except (TypeError, ValueError):
                    # Solución simbólica compleja, ignorar
                    pass
        except Exception:
            # solve falló, continuamos con método numérico
            pass
    
    # 2) BÚSQUEDA NUMÉRICA (si no encontramos puntos simbólicamente)
    if len(puntos) == 0:
        # Crear grilla
        xs = np.linspace(-rango, rango, resolucion)
        ys = np.linspace(-rango, rango, resolucion)
        X, Y = np.meshgrid(xs, ys)
        
        # Lambdify para evaluación rápida
        fx_np = sp.lambdify((x, y), fx, 'numpy')
        fy_np = sp.lambdify((x, y), fy, 'numpy')
        
        # Calcular magnitud del gradiente en toda la grilla
        try:
            Fx = fx_np(X, Y)
            Fy = fy_np(X, Y)
            G = np.sqrt(Fx**2 + Fy**2)
        except Exception:
            return []
        
        # Encontrar los N puntos con menor |∇f| como semillas
        N_seeds = min(200, resolucion * resolucion // 10)
        idx_flat = np.argsort(G.ravel())[:N_seeds]
        seeds = [(X.ravel()[i], Y.ravel()[i]) for i in idx_flat]
        
        # Refinar cada semilla con nsolve
        for sx, sy in seeds:
            try:
                # nsolve resuelve el sistema fx=0, fy=0 numéricamente
                sol = sp.nsolve([fx, fy], [x, y], [sx, sy], tol=1e-14, maxsteps=50)
                sx_r = float(sol[0])
                sy_r = float(sol[1])
                
                # Verificar que esté en el rango
                if abs(sx_r) > rango or abs(sy_r) > rango:
                    continue
                
                # CRÍTICO: Verificar que el gradiente sea realmente pequeño
                fxv = float(fx.subs({x: sx_r, y: sy_r}))
                fyv = float(fy.subs({x: sx_r, y: sy_r}))
                normg = np.hypot(fxv, fyv)
                
                if normg < tol_root:
                    puntos.append((sx_r, sy_r))
            except Exception:
                # nsolve puede fallar para semillas malas
                continue
    
    # 3) AGRUPAR PUNTOS CERCANOS (eliminar duplicados)
    if len(puntos) == 0:
        return []
    
    pts = np.array(puntos)
    clusters = []
    used = np.zeros(len(pts), dtype=bool)
    
    for i in range(len(pts)):
        if used[i]:
            continue
        group = [pts[i]]
        used[i] = True
        
        for j in range(i + 1, len(pts)):
            if used[j]:
                continue
            if np.linalg.norm(pts[i] - pts[j]) < tol_cluster:
                group.append(pts[j])
                used[j] = True
        
        group = np.array(group)
        clusters.append(group.mean(axis=0))
    
    # 4) CREAR LISTA DE RESULTADOS CON CLASIFICACIÓN
    puntos_criticos = []
    for punto in clusters:
        xi, yi = float(punto[0]), float(punto[1])
        
        try:
            z_val = evaluar_funcion(funcion_str, xi, yi)
            tipo, color = clasificar_punto_critico(funcion_str, xi, yi)
            
            # Calcular magnitud real del gradiente
            fxv = float(fx.subs({x: xi, y: yi}))
            fyv = float(fy.subs({x: xi, y: yi}))
            magnitud = np.hypot(fxv, fyv)
            
            puntos_criticos.append({
                'x': xi,
                'y': yi,
                'z': z_val,
                'tipo': tipo,
                'color': color,
                'magnitud': magnitud
            })
        except Exception:
            continue
    
    return puntos_criticos

def clasificar_punto_critico(funcion_str, x0, y0):
    """
    Clasifica un punto crítico usando la matriz Hessiana.
    
    Criterio:
    - Det(H) > 0 y fxx > 0 → Mínimo local
    - Det(H) > 0 y fxx < 0 → Máximo local
    - Det(H) < 0 → Punto silla
    - Det(H) = 0 → Indeterminado
    
    Returns:
        (tipo, color) donde tipo es string y color es para visualización
    """
    try:
        x, y = sp.symbols('x y')
        f = sp.sympify(funcion_str)
        
        # Segundas derivadas (Matriz Hessiana)
        fxx = sp.diff(f, x, 2)
        fyy = sp.diff(f, y, 2)
        fxy = sp.diff(f, x, y)
        
        # Evaluar en el punto
        fxx_val = float(fxx.subs([(x, x0), (y, y0)]))
        fyy_val = float(fyy.subs([(x, x0), (y, y0)]))
        fxy_val = float(fxy.subs([(x, x0), (y, y0)]))
        
        # Determinante de la Hessiana
        det_H = fxx_val * fyy_val - fxy_val**2
        
        # Clasificación
        if abs(det_H) < 0.01:
            return "Indeterminado", "gray"
        elif det_H > 0:
            if fxx_val > 0:
                return "Mínimo Local", "green"
            else:
                return "Máximo Local", "red"
        else:  # det_H < 0
            return "Punto Silla", "orange"
            
    except Exception as e:
        return "No clasificado", "gray"

def evaluar_funcion(funcion_str, x_vals, y_vals):
    """
    Evalúa la función en valores dados de x e y.
    """
    x, y = sp.symbols('x y')
    f = sp.sympify(funcion_str)
    f_numpy = sp.lambdify((x, y), f, 'numpy')
    return f_numpy(x_vals, y_vals)

def calcular_plano_tangente(x0, y0, z0, fx, fy, x_range, y_range):
    """
    Calcula el plano tangente en el punto (x0, y0, z0).
    Fórmula: z = z0 + fx*(x-x0) + fy*(y-y0)
    """
    X, Y = np.meshgrid(x_range, y_range)
    Z = z0 + fx * (X - x0) + fy * (Y - y0)
    return X, Y, Z
