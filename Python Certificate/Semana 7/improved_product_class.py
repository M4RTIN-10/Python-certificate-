from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

# Tabla de productos (diccionario con ID y descripción)
productos = {
    "001": "Smartphone con cámara de 108MP y batería de 5000mAh",
    "002": "Portátil ligero 15 pulgadas 16GB RAM SSD 512GB",
    "003": "Tablet 10 pulgadas con lápiz digital y 128GB almacenamiento",
    "004": "Smartwatch con monitor de ritmo cardíaco y GPS",
    "005": "Auriculares inalámbricos con cancelación de ruido",
    "006": "Laptop con touchscreen y batería de larga duración",
    "007": "Smartwatch de lujo con conteo de pasos",
    "008": "Smartphone con Android 16 y cámara macro"
}

# Mostrar productos disponibles
print(" Productos disponibles:\n")
for codigo, descripcion in productos.items():
    print(f"{codigo} → {descripcion}")
print("\n Escribe lo que estás buscando (ejemplo: 'quiero unos auriculares con buen sonido'):")

# Entrada del usuario
busqueda = input("→ ")

# Convertir descripciones y la búsqueda a vectores TF-IDF
vectorizador = TfidfVectorizer()
vectores = vectorizador.fit_transform([busqueda] + list(productos.values()))

# Calcular similitud coseno
similitudes = cosine_similarity(vectores[0:1], vectores[1:]).flatten()

# Ordenar por similitud
indices_ordenados = similitudes.argsort()[::-1]
codigos = list(productos.keys())

# Mostrar recomendaciones
print("\n Recomendaciones basadas en tu búsqueda:\n")
for i, idx in enumerate(indices_ordenados[:3]):  # Top 3
    codigo = codigos[idx]
    similitud = similitudes[idx]
    descripcion = productos[codigo]
    print(f"{i+1}. Producto {codigo} - Similitud: {similitud:.2f}")
    print(f"    {descripcion}\n")