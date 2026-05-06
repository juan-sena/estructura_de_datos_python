# Cuadrados (forma tradicional)
cuadrados = []
for n in range(10):
    cuadrados.append(n**2)

print("Cuadrados (for):", cuadrados)

# List comprehension
cuadrados = [n**2 for n in range(10)]
print("Cuadrados (comprehension):", cuadrados)

# Con filtro
pares = [n for n in range(10) if n % 2 == 0]
print("Pares:", pares)

# Transformación
celsius = [0, 10, 20, 30, 40]
fahr = [(9/5)*t + 32 for t in celsius]
print("Fahrenheit:", fahr)

# Extraer datos
usuarios = [{"nombre":"Ana","edad":28},{"nombre":"Carlos","edad":35}]
nombres = [u["nombre"] for u in usuarios]
print("Nombres:", nombres)

# Cuadrados como diccionario
cuadrados_dict = {n: n**2 for n in range(5)}
print("Dict cuadrados:", cuadrados_dict)

# Filtrar stock disponible
stock = {"manzanas":10,"platanos":3,"naranjas":25,"peras":0}
disponibles = {f:c for f,c in stock.items() if c > 0}
print("Disponibles:", disponibles)

# Invertir diccionario
original  = {"a":1, "b":2, "c":3}
invertido = {v:k for k,v in original.items()}
print("Invertido:", invertido)

# Desde lista de dicts
estudiantes = [{"id":1,"nombre":"Ana"},{"id":2,"nombre":"Carlos"}]
id_nombre = {e["id"]: e["nombre"] for e in estudiantes}
print("ID -> Nombre:", id_nombre)

# Eliminar duplicados
numeros = [1,2,2,3,4,3,5,5,1]
unicos = {n for n in numeros}
print("Únicos:", unicos)

# Iniciales únicas
palabras = ["manzana","banana","mango","mora","naranja"]
iniciales = {p[0] for p in palabras}
print("Iniciales:", iniciales)

# Vocales únicas
texto = "python es un lenguaje versátil"
vocales = {l for l in texto.lower() if l in "aeiou"}
print("Vocales:", vocales)

# Cuadrados de pares
pares_cuad = {n**2 for n in range(10) if n % 2 == 0}
print("Pares cuadrados:", pares_cuad)

ventas = [
    {"producto":"laptop",  "unidades":20, "precio":800},
    {"producto":"teclado", "unidades":50, "precio":25},
    {"producto":"mouse",   "unidades":30, "precio":15},
    {"producto":"monitor", "unidades":10, "precio":200}
]

# Valor por producto
valor_por_producto = [i["unidades"] * i["precio"] for i in ventas]
print("Valor por producto:", valor_por_producto)

# Productos de alto valor
alto_valor = [i["producto"] for i in ventas if i["unidades"] * i["precio"] > 1000]
print("Alto valor:", alto_valor)

# Diccionario resumen
resumen = {i["producto"]: i["unidades"] * i["precio"] for i in ventas}
print("Resumen:", resumen)

# Total
gran_total = sum(valor_por_producto)
print("Gran total:", gran_total)

gen = (n**2 for n in range(1000000))
print("Primer valor del generador:", next(gen))

datos = [
    {"activo": True, "valor": 10},
    {"activo": False, "valor": 5},
    {"activo": True, "valor": 20}
]

umbral = 15

def calcular(item):
    return item["valor"] * 2

def transformar(valor):
    return valor + 5

resultados = []
for item in datos:
    if item["activo"]:
        valor = calcular(item)
        if valor > umbral:
            resultados.append(transformar(valor))

print("Resultados:", resultados)

#reto 

# Definir ventas con 6 productos
ventas = [
    {"producto": "laptop",   "unidades": 20, "precio": 800, "categoria": "tecnologia"},
    {"producto": "teclado",  "unidades": 50, "precio": 25,  "categoria": "accesorios"},
    {"producto": "mouse",    "unidades": 30, "precio": 15,  "categoria": "accesorios"},
    {"producto": "monitor",  "unidades": 10, "precio": 200, "categoria": "tecnologia"},
    {"producto": "silla",    "unidades": 5,  "precio": 120, "categoria": "muebles"},
    {"producto": "usb",      "unidades": 100,"precio": 10,  "categoria": "accesorios"}
]

# 1. List comp: valor_total
valor_total = [p["unidades"] * p["precio"] for p in ventas]
print("Valor total por producto:", valor_total)

# 2. List comp con filtro
productos_destacados = [
    p["producto"] for p in ventas
    if p["unidades"] * p["precio"] > 1000
]
print("Productos destacados:", productos_destacados)

# 3. Dict comp: producto_info
producto_info = {
    p["producto"]: {
        "valor": p["unidades"] * p["precio"],
        "unidades": p["unidades"]
    }
    for p in ventas
}
print("Producto info:", producto_info)

# 4. Dict comp con filtro + ordenado
ranking_premium = dict(sorted(
    {
        p["producto"]: p["unidades"] * p["precio"]
        for p in ventas if p["precio"] > 50
    }.items(),
    key=lambda x: x[1],
    reverse=True
))
print("Ranking premium:", ranking_premium)

# 5. Set comp
categorias_unicas = {p["categoria"] for p in ventas}
productos_baratos = {p["producto"] for p in ventas if p["precio"] <= 50}

print("Categorías únicas:", categorias_unicas)
print("Productos baratos:", productos_baratos)

# 6. Combinar: resumen + total
resumen_formateado = {
    p["producto"]: f"${p['unidades'] * p['precio']}"
    for p in ventas
    if p["unidades"] * p["precio"] > 500
}

gran_total = sum(valor_total)

print("\nResumen formateado:", resumen_formateado)
print("Gran total:", gran_total)