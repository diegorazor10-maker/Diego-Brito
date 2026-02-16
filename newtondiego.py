import math

# Función para procesar expresiones matemáticas de forma segura
def calcular_valor(punto_x, ecuacion):
    contexto = {
        "x": punto_x, 
        "sin": math.sin, "cos": math.cos, "tan": math.tan,
        "exp": math.exp, "log": math.log, "atan": math.atan,
        "sqrt": math.sqrt, "pi": math.pi
    }
    return eval(ecuacion, {"_builtins_": None}, contexto)

# Implementación de la derivada central (Aproximación numérica)
def obtener_pendiente(punto_x, ecuacion):
    delta = 1e-7
    superior = calcular_valor(punto_x + delta, ecuacion)
    inferior = calcular_valor(punto_x - delta, ecuacion)
    return (superior - inferior) / (2 * delta)

def ejecutar_newton_raphson():
    print("\n" + " RESOLUCIÓN DE ECUACIONES ".center(50, "="))
    
    # Captura de datos del usuario
    modelo_fx = input("Define la función f(x): ")
    manual_derivada = input("¿Tienes la derivada f'(x)? (s/n): ").strip().lower()
    
    modelo_dfx = None
    if manual_derivada == 's':
        modelo_dfx = input("Define la derivada f'(x): ")
    else:
        print(" Nota: Calculando derivada mediante aproximación numérica.")

    # Parámetros de aproximación
    estimacion = float(input("Valor inicial (x0): "))
    tolerancia = float(input("Margen de error deseado (%): "))
    
    error_relativo = 100.0
    contador_pasos = 0
    
    # Encabezado de la tabla de resultados
    print("\n{:<5} | {:<15} | {:<15} | {:<15}".format("Paso", "x_actual", "x_siguiente", "Error %"))
    print("-" * 60)

    while error_relativo > tolerancia:
        val_f = calcular_valor(estimacion, modelo_fx)
        
        # Selección del método para la derivada
        if modelo_dfx:
            val_df = calcular_valor(estimacion, modelo_dfx)
        else:
            val_df = obtener_pendiente(estimacion, modelo_fx)

        # Validación crítica: evitar división por cero
        if abs(val_df) < 1e-12:
            print("\n Error: La derivada es demasiado pequeña (división por cero).")
            return

        # Fórmula de Newton-Raphson: x_new = x - f(x)/f'(x)
        siguiente_x = estimacion - (val_f / val_df)

        if contador_pasos > 0:
            error_relativo = abs((siguiente_x - estimacion) / siguiente_x) * 100

        print(f"{contador_pasos:<5} | {estimacion:<15.8f} | {siguiente_x:<15.8f} | {error_relativo:<15.6f}")

        # Preparación para la siguiente vuelta
        estimacion = siguiente_x
        contador_pasos += 1
        
        # Límite de seguridad para evitar bucles infinitos
        if contador_pasos > 100:
            print("\n Alerta: Se alcanzó el límite de 100 iteraciones.")
            break

    print("\n" + "-" * 60)
    print(f"✅ CONVERGENCIA ALCANZADA")
    print(f"Raíz hallada: {estimacion:.10f}")
    print(f"Iteraciones totales: {contador_pasos}")

if __name__ == "__main__":
    ejecutar_newton_raphson()