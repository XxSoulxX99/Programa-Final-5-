#Nombre estudiante: Cristian Andrés Hernández Galindo
#Grupo: 213022A_2202
#Programa: Fundamentos de programación
#Codigo fuente: Autoría propia

def contar_titulos_criterio(matriz, umbral_calificacion, anio_limite):
    """
    Módulo (función) para contar cuántos títulos cumplen con los criterios:
    - Calificación >= umbral_calificacion
    - Año de Lanzamiento >= anio_limite

    Args:
        matriz (list): Lista de listas con datos de películas
        umbral_calificacion (float): Calificación mínima requerida
        anio_limite (int): Año mínimo de lanzamiento

    Returns:
        int: Cantidad de títulos que cumplen ambos criterios

    Raises:
        TypeError: Si los argumentos no son del tipo esperado
        ValueError: Si umbral_calificacion o anio_limite son inválidos
    """
    # Validación de tipos de entrada
    if not isinstance(matriz, list):
        raise TypeError("La matriz debe ser una lista")
    if not isinstance(umbral_calificacion, (int, float)):
        raise TypeError("umbral_calificacion debe ser un número")
    if not isinstance(anio_limite, int):
        raise TypeError("anio_limite debe ser un entero")

    # Validación de rangos lógicos
    if not (0 <= umbral_calificacion <= 10):
        raise ValueError("umbral_calificacion debe estar entre 0 y 10")
    if anio_limite < 1800:
        raise ValueError("anio_limite debe ser un año válido (>= 1800)")

    # Matriz vacía
    if not matriz:
        return 0

    conteo = 0

    for indice, pelicula in enumerate(matriz):
        # Verificar que la estructura de datos sea válida
        if not isinstance(pelicula, (list, tuple)):
            print(f"⚠️ Advertencia: Fila {indice} no es una lista/tupla, se omite")
            continue

        if len(pelicula) < 3:
            print(f"⚠️ Advertencia: Fila {indice} tiene menos de 3 elementos, se omite")
            continue

        try:
            # Extraer los datos de la fila
            titulo = pelicula[0]
            anio = int(pelicula[1])
            calificacion = float(pelicula[2])

            # Validar que el título sea string
            if not isinstance(titulo, str) or not titulo.strip():
                print(f"⚠️ Advertencia: Fila {indice} tiene título inválido, se omite")
                continue

            # Aplicar la lógica de negocio (Filtro AND)
            if calificacion >= umbral_calificacion and anio >= anio_limite:
                conteo += 1

        except (ValueError, TypeError) as e:
            print(f"⚠️ Advertencia: Error en fila {indice}: {e}, se omite")
            continue

    return conteo


def filtrar_y_mostrar_peliculas(matriz, umbral_calificacion, anio_limite):
    """
    Filtra y muestra detalladamente las películas que cumplen criterios.

    Args:
        matriz (list): Lista de películas
        umbral_calificacion (float): Calificación mínima
        anio_limite (int): Año mínimo

    Returns:
        list: Lista de películas que cumplen criterios
    """
    peliculas_filtradas = []

    for pelicula in matriz:
        if len(pelicula) >= 3:
            try:
                titulo = pelicula[0]
                anio = int(pelicula[1])
                calificacion = float(pelicula[2])
                genero = pelicula[3] if len(pelicula) > 3 else "N/A"

                if calificacion >= umbral_calificacion and anio >= anio_limite:
                    peliculas_filtradas.append({
                        'titulo': titulo,
                        'anio': anio,
                        'calificacion': calificacion,
                        'genero': genero
                    })
            except (ValueError, TypeError):
                continue

    return peliculas_filtradas


def mostrar_resultados(peliculas_filtradas, umbral_calif, anio_lim):
    """
    Muestra los resultados de forma formateada y profesional.

    Args:
        peliculas_filtradas (list): Películas que cumplen criterios
        umbral_calif (float): Umbral de calificación
        anio_lim (int): Año límite
    """
    print("\n" + "="*70)
    print("RESULTADO DE LA BÚSQUEDA DE PELÍCULAS".center(70))
    print("="*70)

    print(f"\n📊 CRITERIOS DE BÚSQUEDA:")
    print(f"   • Calificación mínima: {umbral_calif}/10")
    print(f"   • Año de lanzamiento mínimo: {anio_lim}")

    total = len(peliculas_filtradas)
    print(f"\n✅ RESULTADOS: {total} película(s) encontrada(s)")

    if total == 0:
        print("\n   ℹ️ No hay películas que cumplan los criterios.")
    else:
        print("\n" + "-"*70)
        print(f"{'No.':<4} {'Título':<35} {'Año':<6} {'Cal.':<6} {'Género':<15}")
        print("-"*70)

        for idx, pelicula in enumerate(peliculas_filtradas, 1):
            titulo_truncado = pelicula['titulo'][:33] + "..." if len(pelicula['titulo']) > 35 else pelicula['titulo']
            print(f"{idx:<4} {titulo_truncado:<35} {pelicula['anio']:<6} "
                  f"{pelicula['calificacion']:<6} {pelicula['genero']:<15}")

        print("-"*70)

        # Estadísticas adicionales
        promedio_calif = sum(p['calificacion'] for p in peliculas_filtradas) / total
        print(f"\n📈 ESTADÍSTICAS:")
        print(f"   • Calificación promedio: {promedio_calif:.2f}/10")
        print(f"   • Película más reciente: {max(p['anio'] for p in peliculas_filtradas)}")
        print(f"   • Película más antigua: {min(p['anio'] for p in peliculas_filtradas)}")

    print("="*70 + "\n")


# --- PROGRAMA PRINCIPAL ---

if __name__ == "__main__":
    # 1. Crear la matriz con 7 títulos (Audiovisuales)
    videoteca = [
        ["Inception", 2010, 8.8, "Ciencia Ficción"],
        ["Everything Everywhere All at Once", 2022, 8.7, "Acción/Sci-Fi"],
        ["Dune: Part Two", 2024, 8.9, "Ciencia Ficción"],
        ["Interstellar", 2014, 8.6, "Ciencia Ficción"],
        ["Spider-Man: Across the Spider-Verse", 2023, 8.6, "Animación"],
        ["The Matrix", 1999, 8.7, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.4, "Drama/Biografía"]
    ]

    # 2. Definir parámetros de búsqueda
    umbral_calif = 8.5
    anio_lim = 2020

    try:
        # 3. Contar títulos que cumplen criterios
        total_cumplen = contar_titulos_criterio(videoteca, umbral_calif, anio_lim)

        # 4. Obtener películas filtradas con detalles
        peliculas_resultado = filtrar_y_mostrar_peliculas(videoteca, umbral_calif, anio_lim)

        # 5. Mostrar resultados de forma profesional
        mostrar_resultados(peliculas_resultado, umbral_calif, anio_lim)

    except (TypeError, ValueError) as e:
        print(f"❌ Error: {e}")
