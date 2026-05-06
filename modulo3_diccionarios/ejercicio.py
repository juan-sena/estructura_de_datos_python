contactos = {
    "Ana":    "612345678",
    "Carlos": "698765432"
}
print(contactos["Ana"])                    # 612345678
print(contactos.get("Elena", "No encontrado"))  # No encontrado

# Claves válidas (inmutables)
valido = {"nombre":"Juan", 42:"respuesta", (1,2):"coord"}

# INVÁLIDAS
# invalido = {[1,2]: "x"}  # TypeError: unhashable type: 'list'

colores = dict(rojo="#FF0000", verde="#00FF00", azul="#0000FF")

claves  = ["nombre", "edad", "ciudad"]
valores = ["Ana", 28, "Madrid"]
persona = {k: v for k, v in zip(claves, valores)}

# Diccionario anidado
usuario = {
    "nombre": "Miguel", "edad": 30,
    "direccion": {"calle":"Calle Mayor","ciudad":"Madrid"}
}
ciudad = usuario["direccion"]["ciudad"]  # "Madrid"

califs = {"Mates": 85, "Historia": 72}
califs.update({"Inglés": 88, "Mates": 87, "Arte": 95})

vendido = califs.pop("Inglés")      # retorna 88
par_final = califs.popitem()        # último par insertado

contador = {}
contador.setdefault("hola", 0)
contador["hola"] += 1               # → {"hola": 1}

materias = ["Mates","Historia","Arte"]
notas = dict.fromkeys(materias, 0)  # → {"Mates":0, ...}

d1 = {"nombre":"Carlos","edad":28}
d2 = {"email":"c@e.com"}
unido = d1 | d2                     # fusión Python 3.9+

califs = {"Mates":85, "Historia":72, "Ciencias":90}

for asig, nota in califs.items():
    print(f"{asig}: {nota}")

# Orden alfabético de claves
for asig in sorted(califs):
    print(f"{asig}: {califs[asig]}")

# Iteración segura: eliminar mientras recorres
d = {"a":1, "b":2, "c":3}
for k in list(d.keys()):
    if k == "b": del d[k]   # OK — iterando copia
print(d)  # {"a":1, "c":3}

precios = {"laptop":899, "tablet":349}

# Aplicar descuento del 10%
rebaja = {p: round(v*0.9, 2) for p,v in precios.items()}

# Filtrar productos disponibles
stock = {"manzanas":10, "peras":0, "naranjas":25}
disponibles = {f:c for f,c in stock.items() if c > 0}

# Invertir clave-valor
original  = {"a":1, "b":2, "c":3}
invertido = {v:k for k,v in original.items()}

# Porcentaje del total
gran_total = sum(precios.values())
pct = {p: round(v/gran_total*100,1) for p,v in precios.items()}

#reto 
# 1. Definir ventas_por_region
ventas_por_region = {
    "Norte": {"Q1": 15000, "Q2": 18000, "Q3": 20000, "Q4": 22000},
    "Sur": {"Q1": 12000, "Q2": 14000, "Q3": 16000, "Q4": 17000},
    "Este": {"Q1": 10000, "Q2": 13000, "Q3": 15000, "Q4": 18000},
    "Oeste": {"Q1": 20000, "Q2": 21000, "Q3": 23000, "Q4": 25000}
}

# 2. Calcular ventas totales por región
totales_por_region = {}
for region, trimestres in ventas_por_region.items():
    totales_por_region[region] = sum(trimestres.values())

# 3. Encontrar región con mayores ventas
mejor_region = max(totales_por_region, key=lambda r: totales_por_region[r])

# 4. Inicializar totales por trimestre
totales_por_trimestre = {"Q1": 0, "Q2": 0, "Q3": 0, "Q4": 0}

# 5. Acumular con iteración anidada
for trimestres in ventas_por_region.values():
    for trimestre, valor in trimestres.items():
        totales_por_trimestre[trimestre] += valor

# 6. Calcular gran total
gran_total = sum(totales_por_region.values())

# 7. Generar porcentajes por región
porcentajes = {
    region: (total / gran_total) * 100
    for region, total in totales_por_region.items()
}

# 8. Imprimir reporte ordenado de mayor a menor
print("\n--- REPORTE DE VENTAS ---")

for region, total in sorted(totales_por_region.items(), key=lambda x: x[1], reverse=True):
    print(f"{region}: ${total} ({porcentajes[region]:.2f}%)")

print("\nMejor región:", mejor_region)

print("\nVentas por trimestre:")
for t, v in totales_por_trimestre.items():
    print(f"{t}: ${v}")