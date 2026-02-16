"""
PROYECTO DE ANÁLISIS NUMÉRICO
Técnica de Sumas de Riemann (Rectángulos por la Izquierda)
"""

import numpy as np
import math
from math import *
import sympy as sp

def procesar_func(punto, ecuacion_txt):
    """
    Obtiene el valor numérico de la expresión en un punto dado.
    """
    return eval(ecuacion_txt, {"x": punto, "np": np, "math": math, **globals()})

def calcular_suma_riemann(inf, sup, divisiones, ecuacion_txt):
    """
    Ejecuta el algoritmo de rectángulos para aproximar la integral.
    """
    limite_a = float(inf)
    limite_b = float(sup)
    m_sub = int(divisiones)

    # Cálculo de la amplitud de cada base (paso)
    ancho_base = (limite_b - limite_a) / m_sub

    # Determinación de los nodos de evaluación Xi
    nodos_x = [limite_a + k * ancho_base for k in range(m_sub)]

    # Acumulación del área de los rectángulos
    estimacion_area = 0
    for punto_actual in nodos_x:
        estimacion_area += ancho_base * procesar_func(punto_actual, ecuacion_txt)

    return estimacion_area, ancho_base, nodos_x

def obtener_valor_exacto(inf, sup, ecuacion_txt):
    """
    Resuelve la integral definida de forma simbólica.
    """
    variable_x = sp.symbols('x')

    # Adaptación de la cadena para compatibilidad con SymPy
    mapeo_sympy = {
        "sqrt": "sp.sqrt",
        "sin": "sp.sin",
        "cos": "sp.cos",
        "tan": "sp.tan",
        "exp": "sp.exp",
        "log": "sp.log"
    }
    
    expr_simbolica = ecuacion_txt
    for original, reemplazo in mapeo_sympy.items():
        expr_simbolica = expr_simbolica.replace(original, reemplazo)

    formula = eval(expr_simbolica)
    resultado_itg = sp.integrate(formula, (variable_x, inf, sup))
    return float(resultado_itg)

def inicio():
    """
    Interfaz de usuario y despliegue de datos.
    """
    print("--- CÁLCULO DE ÁREA POR RECTÁNGULOS ---")
    
    # Captura de parámetros
    formula_usuario = input("Introduce la función f(x): ")
    inicio_intervalo = float(input("Límite inicial (a): "))
    fin_intervalo = float(input("Límite final (b): "))
    cantidad_n = int(input("Cantidad de rectángulos (n): "))

    # Ejecución del cálculo numérico
    area_calc, delta_x, lista_puntos = calcular_suma_riemann(
        inicio_intervalo, fin_intervalo, cantidad_n, formula_usuario
    )

    # Obtención del valor de referencia (Real)
    area_teorica = obtener_valor_exacto(inicio_intervalo, fin_intervalo, formula_usuario)

    # Cálculo de la desviación (Error)
    diferencia_relativa = abs(area_teorica - area_calc) / abs(area_teorica)

    # Salida de datos formateada
    print("\n>>> REPORTE DE CÁLCULO <<<")
    print(f"Valor de delta (h) = {delta_x}")
    print(f"Nodos generados = {lista_puntos}")
    print(f"Resultado aproximado = {area_calc}")
    print(f"Resultado real = {area_teorica}")
    print(f"Margen de error relativo = {diferencia_relativa}")

    print("\nProceso finalizado con éxito.")

if _name_ == "_main_":
    inicio()