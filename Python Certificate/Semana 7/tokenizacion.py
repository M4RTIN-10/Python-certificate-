#pip3 install nltk

import nltk
nltk.download('punkt')         # Descarga el modelo principal
nltk.download('punkt_tab')     # Forzar descarga de la tabla que te falta


from nltk.tokenize import word_tokenize, sent_tokenize

# Texto de ejemplo
texto = "Hola Fernando. Bienvenido al mundo de la inteligencia artificial. ¡Vamos a aprender!"

# Tokenización por oración
oraciones = sent_tokenize(texto)
print(" Oraciones:")
print(oraciones)

# Tokenización por palabra
palabras = word_tokenize(texto)
print("\n Palabras:")
print(palabras)