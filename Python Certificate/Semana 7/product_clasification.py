from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

# Datos de entrenamiento: productos conocidos y sus categorías
productos = [
    "Smartphone iPhone 13", 
    "Portátil Dell XPS 15",
    "Camiseta algodón manga corta",
    "Pantalón vaquero slim fit",
    "Tablet Samsung Galaxy Tab",
    "Zapatillas running Nike Air",
    "Balón Wilson de Basketball",
    "Pelota de beisbol con costura"
]

categorias = [
    "electrónica", 
    "electrónica", 
    "ropa", 
    "ropa", 
    "electrónica", 
    "ropa",
    "deportes",
    "deportes"
]

# Crear y entrenar el modelo
modelo = make_pipeline(
    TfidfVectorizer(),
    MultinomialNB()
)
modelo.fit(productos, categorias)

# Solicitar al usuario productos nuevos para clasificar
entrada = input("Ingresa productos separados por comas:\n→ ")

# Procesar la entrada en lista
nuevos_productos = [p.strip() for p in entrada.split(",") if p.strip()]

# Predecir las categorías
predicciones = modelo.predict(nuevos_productos)

# Mostrar resultados
print("\nClasificación de productos:")
for producto, categoria in zip(nuevos_productos, predicciones):
    print(f" Producto: '{producto}' →  Categoría: {categoria}")