coordenadas = (10, 20)
try:
    coordenadas[0] = 15
except TypeError as e:
    print(f"Error: {e}")
# 'tuple' object does not support item assignment

# Contenido mutable dentro de tupla
config = ("config_v1", [1, 2, 3])
config[1].append(4)  # OK
print(config)         # ('config_v1', [1, 2, 3, 4])

coordenadas = (10, 20)
try:
    coordenadas[0] = 15
except TypeError as e:
    print(f"Error: {e}")
# 'tuple' object does not support item assignment

# Contenido mutable dentro de tupla
config = ("config_v1", [1, 2, 3])
config[1].append(4)  # OK
print(config)         # ('config_v1', [1, 2, 3, 4])

# Tuplas como claves de diccionario
ubicaciones = {
    (40.7128, -74.0060): "Nueva York",
    (34.0522,-118.2437): "Los Ángeles"
}
print(ubicaciones[(40.7128, -74.0060)])  # Nueva York

# Las listas NO son hashables
try:
    d = {[40.71, -74.00]: "NY"}
except TypeError as e:
    print(f"Error: {e}") 
    
numeros  = (1, 2, 3, 4, 5)
coords   = 10, 20, 30          # también es tupla
vacia    = ()
singleton = (42,)              # coma obligatoria

desde_lista = tuple([1, 2, 3])
desde_str   = tuple("Python")  # ('P','y','t','h','o','n')
desde_rango = tuple(range(5))  # (0, 1, 2, 3, 4)

print(type((42)))   # <class 'int'>   — SIN coma
print(type((42,)))  # <class 'tuple'> — CON coma # unhashable type: 'list'

datos = ("Python", 3.9, 2023, "Tuplas")
print(datos[0])    # "Python"
print(datos[-1])   # "Tuplas"

nums = (0,1,2,3,4,5,6,7,8,9)
print(nums[2:6])   # (2,3,4,5)
print(nums[::2])   # (0,2,4,6,8)
print(nums[::-1])  # (9,8,7,6,5,4,3,2,1,0)

t = (1, 2, 3, 2, 4, 2, 5)
print(t.count(2))  # 3
print(t.index(3))  # 2

producto = ("Laptop XPS", 1299.99, "Dell")
nombre, precio, fabricante = producto
print(nombre)      # Laptop XPS
print(precio)      # 1299.99

a, b = 5, 10
a, b = b, a        # swap en una línea
print(a, b)        # 10 5

numeros = (1, 2, 3, 4, 5)
primero, *resto          = numeros  # resto=[2,3,4,5]
primero, *medio, ultimo  = numeros  # medio=[2,3,4]
*iniciales, ultimo       = numeros  # iniciales=[1,2,3,4]

datos = ("Juan","Pérez",35,"Madrid","Ingeniero")
nombre, _, edad, _, prof = datos
print(f"{nombre}, {edad}, {prof}")

estudiantes = [("Ana",22,9.5),("Carlos",20,8.7)]
for nombre, edad, nota in estudiantes:
    print(f"{nombre}: {nota}")

def estadisticas(nums):
    return min(nums), max(nums), sum(nums)/len(nums)

minima, maxima, promedio = estadisticas([4,7,2,9,5])
print(f"min={minima} max={maxima} avg={promedio:.2f}")

# reto 
# 1. Definir catalogo como tupla de subtuplas
catalogo = (
    ("Inception", "Christopher Nolan", 2010, 9.0),
    ("Interstellar", "Christopher Nolan", 2014, 8.8),
    ("Parasite", "Bong Joon-ho", 2019, 9.2),
    ("The Matrix", "Wachowski", 1999, 8.7)
)

# 2. Recorrer catalogo con for desempaquetando los cuatro campos
print("--- CATÁLOGO ---")
for titulo, director, año, puntuacion in catalogo:
    print(f"{titulo} | {director} | {año} | {puntuacion}")

# 3. Usar operador * para separar primera pelicula del resto
primera, *resto = catalogo

print("\nPrimera película:")
print(primera)

print("\nResto de películas:")
print(resto)


# 4. Definir buscar_por_director(director)
def buscar_por_director(director):
    resultados = []
    for peli in catalogo:
        if peli[1] == director:
            resultados.append(peli)
    return tuple(resultados)


# 5. Definir obtener_estadisticas(peliculas)
def obtener_estadisticas(peliculas):
    puntuaciones = [p[3] for p in peliculas]
    minimo = min(puntuaciones)
    maximo = max(puntuaciones)
    promedio = sum(puntuaciones) / len(puntuaciones)
    return (minimo, maximo, promedio)


# 6. Llamar a buscar_por_director e imprimir coincidencias
print("\n--- BÚSQUEDA ---")
coincidencias = buscar_por_director("Christopher Nolan")
for peli in coincidencias:
    print(peli)


# 7. Desempaquetar retorno de obtener_estadisticas
minima, maxima, promedio = obtener_estadisticas(catalogo)

# 8. Imprimir minima, maxima y promedio
print("\n--- ESTADÍSTICAS ---")
print(f"Mínima: {minima}")
print(f"Máxima: {maxima}")
print(f"Promedio: {promedio}")


