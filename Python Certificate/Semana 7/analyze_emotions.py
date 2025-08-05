# !pip install textblob deep-translator

from textblob import TextBlob
from textblob.sentiments import NaiveBayesAnalyzer
from deep_translator import GoogleTranslator
import nltk

# Descargar recursos necesarios de NLTK
nltk.download('movie_reviews')
nltk.download('punkt')

def analizar_sentimiento(texto):
    # Traducir el texto al inglés
    texto_en = GoogleTranslator(source='es', target='en').translate(texto)
    print(f"Traducción al inglés: {texto_en}")

    # Análisis con PatternAnalyzer (polaridad y subjetividad)
    analisis = TextBlob(texto_en)
    polaridad = analisis.sentiment.polarity
    subjetividad = analisis.sentiment.subjectivity

    # Interpretar polaridad
    if polaridad > 0:
        sentimiento = "Positivo"
    elif polaridad < 0:
        sentimiento = "Negativo"
    else:
        sentimiento = "Neutral"

    # Análisis con NaiveBayesAnalyzer (clasificación)
    analisis_nb = TextBlob(texto_en, analyzer=NaiveBayesAnalyzer())
    clasificacion_nb = analisis_nb.sentiment.classification
    prob_pos = analisis_nb.sentiment.p_pos
    prob_neg = analisis_nb.sentiment.p_neg

    # Resultados
    print(f"\nResultados para: '{texto}'")
    print(f"Polaridad (PatternAnalyzer): {polaridad:.2f} ({sentimiento})")
    print(f"Subjetividad (PatternAnalyzer): {subjetividad:.2f}")
    print(f"Clasificación (NaiveBayesAnalyzer): {clasificacion_nb} (Pos: {prob_pos:.2f}, Neg: {prob_neg:.2f})")

# Ejemplo de uso con varias reseñas
reseñas = [
    "El producto es excelente, llegó antes de lo esperado.",
    "No es lo que solicité, aunque el envío llegó en tiempo y servicio al cliente fue muy amable.",
    "No es lo que solicité, el paquete llegó dañado y el soporte ha sido pésimo."
]

for reseña in reseñas:
    analizar_sentimiento(reseña)
    print("-" * 50)