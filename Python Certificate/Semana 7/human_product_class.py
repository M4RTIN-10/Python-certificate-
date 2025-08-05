#!pip install -q sentence-transformers
from sentence_transformers import SentenceTransformer, util

# Modelo semántico multilingüe
modelo = SentenceTransformer('distiluse-base-multilingual-cased-v1')

# Descripciones de productos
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

# Mostrar productos
print(" Productos disponibles:\n")
for codigo, descripcion in productos.items():
    print(f"{codigo} → {descripcion}")

# Entrada del usuario
busqueda = input("\n Escribe lo que estás buscando:\n→ ")

# Codificar descripciones y búsqueda
descripciones = list(productos.values())
codigos = list(productos.keys())

embeddings_productos = modelo.encode(descripciones)
embedding_busqueda = modelo.encode(busqueda)

# Calcular similitudes
similitudes = util.cos_sim(embedding_busqueda, embeddings_productos).squeeze()

# Ordenar por similitud
indices_ordenados = similitudes.argsort(descending=True)

# Mostrar recomendaciones
print("\n Recomendaciones basadas en tu búsqueda:\n")
for i in range(3):
    idx = indices_ordenados[i]
    print(f"{i+1}. Producto {codigos[idx]} - Similitud: {similitudes[idx]:.2f}")
    print(f"    {descripciones[idx]}\n")