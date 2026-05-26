# Trabajo Final 
matriz = [
        ["Titanic", 1997, 9.0, "Romance/Drama"],
    ["Avatar", 2009, 8.5, "Ciencia ficción"],
    ["Avengers: Endgame", 2019, 9.2, "Acción"],
    ["The Dark Knight", 2008, 9.0, "Acción"],
    ["Jurassic World", 2015, 7.8, "Aventura"],
    ["Frozen II", 2019, 7.5, "Animación"],
    ["Avatar: The Way of Water", 2022, 8.2, "Ciencia ficción"],
    ["Inception", 2010, 8.8, "Ciencia ficción"],
    ["Interstellar", 2014, 8.7, "Ciencia ficción"],
    ["Top Gun: Maverick", 2022, 8.5, "Acción"],
    ["Spider-Man: No Way Home", 2021, 8.3, "Acción"]
]

def contar_populares_recientes(matriz, umbral, anio_limite):
    contador = 0
    
    for titulo in matriz:
        calificacion = titulo[2]
        anio = titulo[1]
        
        if calificacion >= umbral and anio >= anio_limite:
            contador += 1
    
    return contador


# Valores definidos
umbral = 8.0
anio_limite = 2010

resultado = contar_populares_recientes(matriz, umbral, anio_limite)

print("Cantidad de peliculas populares y recientes:", resultado)


def mostrar_titulos(matriz, umbral, anio_limite):
    print("\nPeliculas que cumplen los criterios:")
    for titulo in matriz:
        if titulo[2] >= umbral and titulo[1] >= anio_limite:
            print("-", titulo[0])

mostrar_titulos(matriz, umbral, anio_limite)
