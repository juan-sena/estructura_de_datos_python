colores = {"rojo","verde","azul","rojo"}
print(colores)  # {'verde','azul','rojo'} — sin "rojo" duplicado

numeros = set([1, 2, 3, 2, 1])
print(numeros)  # {1, 2, 3}

# Búsqueda eficiente
frutas = {"manzana","naranja","plátano"}
print("manzana" in frutas)  # True — O(1)

# Conjunto vacío
vacio = set()
print(type({}))   # <class 'dict'>   — NO es un set
print(type(set())) # <class 'set'>   — correcto

tecnologias = {"Python","JavaScript","SQL"}
tecnologias.add("Java")
tecnologias.update(["Go","Rust"])

frutas = {"manzana","naranja","platano"}
frutas.remove("naranja")    # OK
frutas.discard("kiwi")      # silencioso — kiwi no existe
elem = frutas.pop()         # aleatorio
frutas.clear()              # set()

# issubset / issuperset
pares = {2,4,6,8}
nums  = {1,2,3,4,5,6,7,8,9}
print(pares.issubset(nums))   # True
print(nums.issuperset(pares)) # True

grupo_a = {"Ana","Carlos","Elena","David"}
grupo_b = {"Carlos","Elena","Fernando"}

comunes     = grupo_a.intersection(grupo_b)  # {'Carlos','Elena'}
todos       = grupo_a.union(grupo_b)
solo_en_a   = grupo_a.difference(grupo_b)    # {'Ana','David'}
exclusivos  = grupo_a.symmetric_difference(grupo_b)

vegetales = {"zanahoria","pepino"}
frutas    = {"manzana","platano"}
print(vegetales.isdisjoint(frutas))  # True — sin elementos comunes

# Encadenamiento
resultado = grupo_a.intersection(grupo_b).difference({"Elena"})
# → {'Carlos'}

u1 = {"acción","comedia","ciencia ficción","aventura"}
u2 = {"drama","comedia","romance","documental"}
u3 = {"acción","aventura","fantasía","ciencia ficción"}

comunes_1_3  = u1 & u3   # {'acción','ciencia ficción','aventura'}
todos_1_2    = u1 | u2
solo_u1      = u1 - u2   # excluye lo de u2
excl_2_3     = u2 ^ u3   # en uno pero no en ambos

# Operadores de comparación
print(u3 <= u1)  # False — u3 NO es subconjunto de u1
print({2,4} <= {1,2,3,4,5})  # True


#reto 

# 1. Definir tiendas como sets
tienda_centro = {"Laptop", "Mouse", "Teclado", "Monitor"}
tienda_norte  = {"Mouse", "Teclado", "Audifonos", "Tablet"}
tienda_sur    = {"Laptop", "Tablet", "Impresora", "Camara"}

# 2. Catálogo completo y productos comunes
catalogo_completo = tienda_centro.union(tienda_norte).union(tienda_sur)
productos_comunes = tienda_centro.intersection(tienda_norte, tienda_sur)

# 3. Exclusivos de cada tienda
exclusivos_centro = tienda_centro.difference(tienda_norte.union(tienda_sur))
exclusivos_norte  = tienda_norte.difference(tienda_centro.union(tienda_sur))
exclusivos_sur    = tienda_sur.difference(tienda_centro.union(tienda_norte))

# Verificar solapamientos
centro_norte_disjuntos = tienda_centro.isdisjoint(tienda_norte)
centro_sur_disjuntos   = tienda_centro.isdisjoint(tienda_sur)
norte_sur_disjuntos    = tienda_norte.isdisjoint(tienda_sur)

# 4. Usuarios con géneros
usuario1 = {"Accion", "Drama", "Ciencia Ficcion"}
usuario2 = {"Drama", "Romance", "Comedia"}
usuario3 = {"Accion", "Comedia", "Terror"}

# 5. Operaciones de conjuntos
comunes_12 = usuario1 & usuario2
universo   = usuario1 | usuario2 | usuario3
exclusivos_1 = usuario1 - usuario2
diferencia_12 = usuario1 ^ usuario2

# 6. Subconjunto
es_subconjunto = comunes_12 <= usuario1

# 🔥 REPORTE FINAL
print("\n--- TIENDAS ---")
print("Catálogo completo:", catalogo_completo)
print("Productos comunes:", productos_comunes)

print("\nExclusivos Centro:", exclusivos_centro)
print("Exclusivos Norte:", exclusivos_norte)
print("Exclusivos Sur:", exclusivos_sur)

print("\n¿Centro y Norte sin elementos en común?", centro_norte_disjuntos)
print("¿Centro y Sur sin elementos en común?", centro_sur_disjuntos)
print("¿Norte y Sur sin elementos en común?", norte_sur_disjuntos)

print("\n--- USUARIOS ---")
print("Géneros comunes (U1 & U2):", comunes_12)
print("Universo total:", universo)
print("Exclusivos de U1:", exclusivos_1)
print("Diferencia simétrica U1 ^ U2:", diferencia_12)
print("¿Comunes es subconjunto de U1?:", es_subconjunto)