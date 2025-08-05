from transformers import pipeline

# Cargar un modelo multilingüe para análisis de sentimientos
analizador = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment")

# Texto de ejemplo
texto = "Me encanta aprender sobre inteligencia artificial. ¡Es fascinante!"
#texto = "En ocasiones siento miedo de aprender de la IA, creo que perderán muchas personas su trabajo y será triste"

# Analizar sentimientos
resultado = analizador(texto)

# Mostrar resultado
print("Texto:", texto)
print("Resultado del análisis de sentimientos:", resultado)