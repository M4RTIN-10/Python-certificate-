import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
import ipywidgets as widgets
from IPython.display import display, Markdown

# Cargar el dataset Iris
iris = load_iris()
X = iris.data
y = iris.target
model = RandomForestClassifier()
model.fit(X, y)

# Crear sliders para entrada de datos
sepal_length = widgets.FloatSlider(value=5.1, min=4.0, max=8.0, step=0.1, description='Sépalo largo')
sepal_width = widgets.FloatSlider(value=3.5, min=2.0, max=4.5, step=0.1, description='Sépalo ancho')
petal_length = widgets.FloatSlider(value=1.4, min=1.0, max=7.0, step=0.1, description='Pétalo largo')
petal_width = widgets.FloatSlider(value=0.2, min=0.1, max=2.5, step=0.1, description='Pétalo ancho')

# Función para mostrar la predicción
def predecir_flor(change=None):
    entrada = [[sepal_length.value, sepal_width.value, petal_length.value, petal_width.value]]
    prediccion = model.predict(entrada)[0]
    especie = iris.target_names[prediccion]
    display(Markdown(f"### La flor es de la especie: *{especie.capitalize()}*"))

# Mostrar widgets
display(Markdown("## Clasificador de Flores Iris"))
display(sepal_length, sepal_width, petal_length, petal_width)

# Botón para ejecutar la predicción
boton = widgets.Button(description="Predecir especie")
boton.on_click(predecir_flor)
display(boton)