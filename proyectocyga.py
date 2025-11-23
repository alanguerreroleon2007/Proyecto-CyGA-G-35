import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

def mostrar_menu():
    """Muestra el menú principal en consola."""
    print("\n" + "="*40)
    print("   CALCULADORA DE VARIACIÓN DE FUNCIONES")
    print("="*40)
    print("1. Ingresar nueva función y analizar")
    print("2. Salir")
    print("="*40)

def analizar_y_graficar():
    """
    Función principal que cumple con:
    - Recibir variables
    - Análisis de variación paso a paso
    - Impresión de resultados
    - Gráfica con puntos críticos
    """
    
    # 1. DEFINICIÓN DE VARIABLES
    # Definimos 'x' como el símbolo matemático
    x = sp.symbols('x')
    
    # Solicitar al usuario la función
    print("\n--- Paso 1: Entrada de Datos ---")
    print("Ingresa la función en términos de x.")
    print("Ejemplos: x**3 - 3*x**2 + 2  (Nota: usa ** para potencia)")
    
    try:
        entrada = input("f(x) = ")
        # Convertimos el texto a una expresión matemática de SymPy
        f = sp.sympify(entrada)
    except Exception as e:
        print(f"Error al leer la función: {e}")
        return

    print(f"\nFunción almacenada: f(x) = {f}")

    # 2. ANÁLISIS DE VARIACIÓN (Paso a paso)
    print("\n--- Paso 2: Cálculo de la Derivada ---")
    # Calculamos la primera derivada
    f_prime = sp.diff(f, x)
    print(f"La derivada f'(x) es: {f_prime}")

    print("\n--- Paso 3: Puntos Críticos ---")
    # Igualamos la derivada a 0 para encontrar puntos críticos
    # solve devuelve una lista de valores donde f'(x) = 0
    puntos_criticos_x = sp.solve(f_prime, x)
    
    # Filtramos solo los números reales (ignoramos complejos para la gráfica)
    puntos_criticos_reales = [p for p in puntos_criticos_x if p.is_real]
    
    if not puntos_criticos_reales:
        print("No se encontraron puntos críticos reales.")
    else:
        print(f"Se encontraron puntos críticos en x = {puntos_criticos_reales}")

    # 3. CLASIFICACIÓN (Criterio de la segunda derivada)
    print("\n--- Paso 4: Clasificación (Máximos y Mínimos) ---")
    f_double_prime = sp.diff(f_prime, x) # Segunda derivada
    
    datos_para_grafica = [] # Guardaremos (x, y, tipo)
    
    for pc in puntos_criticos_reales:
        # Evaluamos la segunda derivada en el punto crítico
        val_segunda = f_double_prime.subs(x, pc)
        # Evaluamos la función original para obtener la coordenada Y
        coord_y = f.subs(x, pc)
        
        tipo = ""
        if val_segunda > 0:
            tipo = "Mínimo Local"
        elif val_segunda < 0:
            tipo = "Máximo Local"
        else:
            tipo = "Punto de Inflexión/No concluyente"
            
        print(f" -> En x = {float(pc):.2f}, y = {float(coord_y):.2f}: Es un {tipo}")
        datos_para_grafica.append((float(pc), float(coord_y), tipo))

    # 4. GRAFICACIÓN
    print("\n--- Paso 5: Generando Gráfica ---")
    try:
        # Convertimos la función simbólica a una función numérica de Python
        f_numpy = sp.lambdify(x, f, modules=['numpy'])
        
        # Definimos el rango de X para la gráfica. 
        # Usamos los puntos críticos para centrar la gráfica, o un default -10 a 10
        if datos_para_grafica:
            x_vals_list = [d[0] for d in datos_para_grafica]
            min_x, max_x = min(x_vals_list), max(x_vals_list)
            rango = max_x - min_x
            if rango == 0: rango = 5
            x_range = np.linspace(min_x - rango - 2, max_x + rango + 2, 400)
        else:
            x_range = np.linspace(-10, 10, 400)

        y_range = f_numpy(x_range)

        # Crear la figura
        plt.figure(figsize=(10, 6))
        plt.plot(x_range, y_range, label=f'f(x) = ${sp.latex(f)}$', color='blue')
        
        # Graficar los puntos críticos
        for px, py, tipo in datos_para_grafica:
            color = 'red' if 'Máximo' in tipo else 'green' if 'Mínimo' in tipo else 'orange'
            plt.scatter(px, py, color=color, zorder=5, s=100)
            plt.annotate(f'{tipo}\n({px:.1f}, {py:.1f})', (px, py), xytext=(px, py + (max(y_range)*0.05)),
                         arrowprops=dict(facecolor='black', shrink=0.05), ha='center')

        plt.title("Gráfica de Variación de Funciones")
        plt.xlabel("Eje X")
        plt.ylabel("Eje Y")
        plt.axhline(0, color='black', linewidth=0.5)
        plt.axvline(0, color='black', linewidth=0.5)
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.legend()
        print("Mostrando ventana de gráfica...")
        plt.show()
        
    except Exception as e:
        print(f"Ocurrió un error al graficar: {e}")

# --- BLOQUE PRINCIPAL DEL PROGRAMA ---
if __name__ == "__main__":
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            analizar_y_graficar()
        elif opcion == "2":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Intente de nuevo.")