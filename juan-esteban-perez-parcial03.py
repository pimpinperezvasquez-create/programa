"""
ModelMetrics - Evaluación de Modelos de IA
IPRO 69 | Profesora: Zuly Valentina Vargas
Sin uso de funciones predefinidas: min, max, index, sum, etc.
"""
PUNTUACIONES = [
    [85, 90, 78, 92, 88],
    [60, 55, 70, 65, 58],
    [95, 98, 100, 97, 99],
    [72, 68, 74, 80, 76],
    [100, 88, 91, 95, 87],
    [45, 50, 40, 55, 48],
    [88, 92, 85, 90, 93],
    [70, 73, 68, 75, 71],
]
NOMBRES = ["VisionNet", "AudioLite", "LangPro", "SoundAI", "EyeBot", "VoiceX", "TextMind", "SpeakNet"]
CATEGORIAS = ["visión", "audio", "lenguaje", "audio", "visión", "audio", "lenguaje", "audio"]
CATEGORIAS_VALIDAS = ["visión", "lenguaje", "audio"]
def calcular_promedio_fila(fila):
    """Retorna el promedio de los valores de una lista. Retorna 0.0 si está vacía."""
    if len(fila) == 0:
        return 0.0
    total = 0
    for valor in fila:
        total = total + valor
    return total / len(fila)
def calcular_promedio_columna(matriz, col):
    """Retorna el promedio de una columna de la matriz. Retorna 0.0 si la matriz está vacía."""
    if len(matriz) == 0:
        return 0.0
    total = 0
    for fila in matriz:
        total = total + fila[col]
    return total / len(matriz)
def tiene_puntaje_perfecto(fila):
    """Retorna True si la fila contiene al menos un valor igual a 100."""
    for puntaje in fila:
        if puntaje == 100:
            return True
    return False
def obtener_nivel(promedio):
    """Clasifica un promedio en Élite (>=90), Estándar (>=70) o Crítico (<70)."""
    if promedio >= 90:
        return "Élite"
    elif promedio >= 70:
        return "Estándar"
    else:
        return "Crítico"
def normalizar_categoria(texto):
    """Convierte texto a minúsculas para comparación insensible a mayúsculas."""
    return texto.lower()
def construir_lista_promedios():
    """Construye y retorna la lista de promedios de cada modelo."""
    lista_promedios = []
    for fila in PUNTUACIONES:
        lista_promedios.append(calcular_promedio_fila(fila))
    return lista_promedios
def opcion_1_promedios_y_estado(lista_promedios):
    """Muestra el promedio de cada modelo e indica si está aprobado (>=70) o reprobado (<70)."""
    print("\n" + "=" * 55)
    print("  OPCIÓN 1: Promedios y Estado de Modelos")
    print("=" * 55)
    print(f"{'Modelo':<12} {'Promedio':>10} {'Estado':>12}")
    print("-" * 55)
    i = 0
    while i < len(NOMBRES):
        promedio = lista_promedios[i]
        estado = "Aprobado" if promedio >= 70 else "Reprobado"
        print(f"{NOMBRES[i]:<12} {promedio:>10.2f} {estado:>12}")
        i = i + 1
    print("=" * 55)
def opcion_2_mejor_modelo_por_categoria(lista_promedios):
    """Pide una categoría al usuario (5 intentos) y muestra el modelo con mayor promedio en ella."""
    print("\n" + "=" * 55)
    print("  OPCIÓN 2: Mejor Modelo por Categoría")
    print("=" * 55)
    print(f"Categorías válidas: {', '.join(CATEGORIAS_VALIDAS)}")
    MAX_INTENTOS = 5
    intentos = 0
    categoria_ingresada = None
    while intentos < MAX_INTENTOS:
        entrada = input(f"\n  Intento {intentos + 1}/{MAX_INTENTOS} - Ingrese la categoría: ")
        entrada_normalizada = normalizar_categoria(entrada)
        es_valida = False
        for cat in CATEGORIAS_VALIDAS:
            if entrada_normalizada == cat:
                es_valida = True
                break
        if es_valida:
            categoria_ingresada = entrada_normalizada
            break
        else:
            intentos = intentos + 1
            restantes = MAX_INTENTOS - intentos
            if restantes > 0:
                print(f"  ✗ Categoría inválida. Le quedan {restantes} intento(s).")
            else:
                print("  ✗ Se agotaron los intentos. Regresando al menú.")
    if categoria_ingresada is None:
        return
    mejor_indice = -1
    mejor_promedio = -1.0
    i = 0
    while i < len(NOMBRES):
        if normalizar_categoria(CATEGORIAS[i]) == categoria_ingresada:
            if lista_promedios[i] > mejor_promedio:
                mejor_promedio = lista_promedios[i]
                mejor_indice = i
        i = i + 1
    if mejor_indice == -1:
        print(f"\n  No se encontraron modelos en la categoría '{categoria_ingresada}'.")
    else:
        print(f"\n  Mejor modelo en categoría '{categoria_ingresada}':")
        print(f"  → Nombre:   {NOMBRES[mejor_indice]}")
        print(f"  → Promedio: {mejor_promedio:.2f}")
    print("=" * 55)
def opcion_3_puntajes_perfectos():
    """Muestra cuántos modelos tienen al menos un puntaje de 100 e imprime sus nombres."""
    print("\n" + "=" * 55)
    print("  OPCIÓN 3: Modelos con Puntaje Perfecto (100)")
    print("=" * 55)
    nombres_perfectos = []
    i = 0
    while i < len(PUNTUACIONES):
        if tiene_puntaje_perfecto(PUNTUACIONES[i]):
            nombres_perfectos.append(NOMBRES[i])
        i = i + 1
    print(f"\n  Total: {len(nombres_perfectos)} modelo(s) con puntaje perfecto.")
    if len(nombres_perfectos) == 0:
        print("  Ningún modelo obtuvo puntaje perfecto.")
    else:
        for nombre in nombres_perfectos:
            print(f"    • {nombre}")
    print("=" * 55)
def opcion_4_prueba_mas_dificil():
    """Muestra la prueba (columna) con el promedio más bajo entre todos los modelos."""
    print("\n" + "=" * 55)
    print("  OPCIÓN 4: Prueba Más Difícil")
    print("=" * 55)
    if len(PUNTUACIONES) == 0:
        print("  No hay datos disponibles.")
        print("=" * 55)
        return
    num_pruebas = len(PUNTUACIONES[0])
    menor_promedio = -1.0
    indice_dificil = 0
    col = 0
    while col < num_pruebas:
        prom_col = calcular_promedio_columna(PUNTUACIONES, col)
        if col == 0 or prom_col < menor_promedio:
            menor_promedio = prom_col
            indice_dificil = col
        col = col + 1
    print(f"\n  Prueba más difícil: Prueba #{indice_dificil + 1}")
    print(f"  Promedio: {menor_promedio:.2f}")
    print("=" * 55)
def opcion_5_clasificacion_niveles(lista_promedios):
    """Clasifica cada modelo en Élite (>=90), Estándar (>=70) o Crítico (<70)."""
    print("\n" + "=" * 55)
    print("  OPCIÓN 5: Clasificación por Niveles")
    print("=" * 55)
    print(f"{'Modelo':<12} {'Promedio':>10} {'Nivel':>12}")
    print("-" * 55)
    i = 0
    while i < len(NOMBRES):
        promedio = lista_promedios[i]
        print(f"{NOMBRES[i]:<12} {promedio:>10.2f} {obtener_nivel(promedio):>12}")
        i = i + 1
    print("=" * 55)
def mostrar_menu():
    """Imprime las opciones del menú principal."""
    print("\n" + "=" * 55)
    print("       ModelMetrics - Sistema de Evaluación IA")
    print("=" * 55)
    print("  1. Promedios y estado de modelos")
    print("  2. Mejor modelo por categoría")
    print("  3. Modelos con puntaje perfecto (100)")
    print("  4. Prueba más difícil")
    print("  5. Clasificación por niveles")
    print("  6. Salir")
    print("=" * 55)
def obtener_opcion():
    """Solicita una opción al usuario y la retorna como entero. Retorna -1 si es inválida."""
    entrada = input("  Seleccione una opción (1-6): ")
    try:
        return int(entrada)
    except ValueError:
        return -1
def ejecutar_menu():
    """Controla el ciclo principal del menú hasta que el usuario elija salir."""
    print("\n  Bienvenido al sistema ModelMetrics.")
    lista_promedios = construir_lista_promedios()
    continuar = True
    while continuar:
        mostrar_menu()
        opcion = obtener_opcion()
        if opcion == 1:
            opcion_1_promedios_y_estado(lista_promedios)
        elif opcion == 2:
            opcion_2_mejor_modelo_por_categoria(lista_promedios)
        elif opcion == 3:
            opcion_3_puntajes_perfectos()
        elif opcion == 4:
            opcion_4_prueba_mas_dificil()
        elif opcion == 5:
            opcion_5_clasificacion_niveles(lista_promedios)
        elif opcion == 6:
            print("\n  Gracias por usar ModelMetrics. ¡Hasta luego!")
            continuar = False
        else:
            print("\n  ✗ Opción inválida. Ingrese un número entre 1 y 6.")
if __name__ == "__main__":
    ejecutar_menu()