import tensorflow as tf
from tensorflow.keras import layers, models
import numpy as np
import matplotlib.pyplot as plt

# 1. Cargar y preparar los datos (dataset MNIST)
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()

# Normalizar los datos (los píxeles de las imágenes están entre 0 y 255, los pasamos a 0-1)
x_train = x_train.astype('float32') / 255
x_test = x_test.astype('float32') / 255

# 2. Crear el modelo de red neuronal
model = models.Sequential([
    layers.Flatten(input_shape=(28, 28)),  # Aplana la imagen 28x28 a un vector
    layers.Dense(128, activation='relu'),  # Capa oculta con 128 neuronas
    layers.Dense(10, activation='softmax') # Capa de salida con 10 clases (dígitos 0-9)
])

# 3. Compilar el modelo
model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# 4. Entrenar el modelo
model.fit(x_train, y_train, epochs=5, batch_size=32, validation_split=0.2)

# 5. Evaluar el modelo con datos de prueba
test_loss, test_accuracy = model.evaluate(x_test, y_test)
print(f'\nPrecisión en datos de prueba: {test_accuracy:.4f}')

# 6. Hacer una predicción con la primera imagen de prueba
prediccion = model.predict(x_test[:1])
predicho = np.argmax(prediccion[0])
real = y_test[0]

# 7. Visualizar la imagen de prueba con la predicción y la etiqueta real
plt.figure(figsize=(5, 5))
plt.imshow(x_test[0], cmap='gray')
plt.title(f'Predicción: {predicho}, Etiqueta real: {real}')
plt.axis('off')
plt.show()