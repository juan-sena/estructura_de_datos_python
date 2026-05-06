tareas = ["estudiar","ejercicio","programar","descansar"]

primera   = tareas[0]
ultima    = tareas[-1]
penultima = tareas[-2]

print(primera)
print(ultima)
print(penultima)

print(len(tareas))
print("programar" in tareas)
print(tareas.count("ejercicio"))
print(tareas.index("programar"))


numeros = [10, 20, 30, 40, 50, 60, 70]

primeros_tres = numeros[0:3]
invertida     = numeros[::-1]

print(primeros_tres)
print(invertida)

tareas = ["estudiar", "ejercicio"]
tareas.append("programar")         # añade al final
tareas.insert(0, "llamar médico")  # inserta al inicio
tareas.extend(["lavar ropa", "cocinar"])

# append vs extend — diferencia importante
a = [1, 2, 3]
a.append([4, 5])   # → [1, 2, 3, [4, 5]]  ← lista anidada
a = [1, 2, 3]
a.extend([4, 5])   # → [1, 2, 3, 4, 5]    ← elementos sueltos

colores = ["rojo", "verde", "azul", "verde"]
colores.remove("verde")  # → ["rojo", "azul", "verde"]

nums = [10, 20, 30, 40]
ultimo  = nums.pop()   # retorna 40 → nums = [10, 20, 30]
segundo = nums.pop(1)  # retorna 20 → nums = [10, 30]

mi_lista = [1, 2, 3, 4]
mi_lista.clear()         # → []

nums = [3, 1, 4, 2]
nums.sort()              # [1, 2, 3, 4] — modifica la original
nums.sort(reverse=True)  # [4, 3, 2, 1]

letras = ["c", "a", "b"]
letras.reverse()         # ["b", "a", "c"]

original = [3, 1, 4, 2]
nueva = sorted(original) # nueva = [1, 2, 3, 4]
print(original)          # [3, 1, 4, 2] — sin cambios

frutas = ["manzana", "plátano", "naranja"]
for f in frutas:
    print(f"Me gusta {f}")

for i, f in enumerate(frutas, 1):
    print(f"{i}. {f}")

nombres = ["Ana","Carlos","Elena"]
edades  = [28, 35, 23]
for nombre, edad in zip(nombres, edades):
    print(f"{nombre}: {edad} años")

cuadrados = [n**2 for n in range(5)]  # [0,1,4,9,16]

# Problema de referencia compartida
a = [1, 2, 3]
b = a        # misma referencia
b[0] = 100
print(a)     # [100, 2, 3] — ¡a también cambió!

# Solución: copy()
a = [1, 2, 3]
b = a.copy()
b[0] = 100
print(a)     # [1, 2, 3] — intacta

# Listas anidadas → deepcopy
import copy
anidada = [[1, 2], [3, 4]]
deep = copy.deepcopy(anidada)
deep[0][0] = 99
print(anidada) # [[1, 2], [3, 4]] — intacta

# Definir inventario con tres productos [nombre, cantidad, precio]
inventario = [
    ["Laptop", 10, 2500],
    ["Mouse", 50, 20],
    ["Teclado", 30, 50]
]

# Definir actualizar_precio(producto, nuevo_precio)
def actualizar_precio(producto, nuevo_precio):
    for item in inventario:
        if item[0] == producto:
            item[2] = nuevo_precio
            print(f"Precio actualizado de {producto} a {nuevo_precio}")
            return
    print("Producto no encontrado")

# Definir registrar_venta(producto, cantidad)
def registrar_venta(producto, cantidad):
    for item in inventario:
        if item[0] == producto:
            if item[1] >= cantidad:
                item[1] -= cantidad
                print(f"Venta realizada: {cantidad} de {producto}")
            else:
                print("Stock insuficiente")
            return
    print("Producto no encontrado")

# Definir anadir_producto(producto, cantidad, precio)
def anadir_producto(producto, cantidad, precio):
    for item in inventario:
        if item[0] == producto:
            item[1] += cantidad
            print(f"Stock actualizado de {producto}")
            return
    
    inventario.append([producto, cantidad, precio])
    print(f"Producto {producto} añadido")

# Definir mostrar_inventario()
def mostrar_inventario():
    print("\n--- INVENTARIO FINAL ---")
    for item in inventario:
        print(f"Producto: {item[0]} | Cantidad: {item[1]} | Precio: {item[2]}")

# Llamar a actualizar_precio con el segundo producto
actualizar_precio("Mouse", 25)

# Llamar a registrar_venta con el primer producto
registrar_venta("Laptop", 3)

# Llamar a anadir_producto con un producto nuevo
anadir_producto("Monitor", 15, 800)

# Llamar a mostrar_inventario
mostrar_inventario()