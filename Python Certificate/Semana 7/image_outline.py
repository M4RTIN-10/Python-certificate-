import cv2
import numpy as np
import matplotlib.pyplot as plt
import urllib.request
import os

# Descargar imagen desde una URL y guardarla localmente si no existe
def download_image(url, filename):
    if not os.path.exists(filename):
        urllib.request.urlretrieve(url, filename)
        print(f"Imagen descargada: {filename}")
    else:
        print(f"Imagen ya existente: {filename}")

# Demostración de procesamiento de imágenes: Detección de bordes con Canny
def image_recognition_demo():
    images = [
        {
            "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/dd/Big_%26_Small_Pumkins.JPG/640px-Big_%26_Small_Pumkins.JPG",
            "filename": "pumpkins.jpg",
            "canny_params": (80, 200),
            "title": "Calabazas - Bordes estándar"
        },
        {
            "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e0/Clouds_over_the_Atlantic_Ocean.jpg/640px-Clouds_over_the_Atlantic_Ocean.jpg",
            "filename": "clouds.jpg",
            "canny_params": (50, 150),
            "title": "Nubes - Bordes suaves"
        },
        {
            "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/24/Wolf_gray_mammal.jpg/640px-Wolf_gray_mammal.jpg",
            "filename": "wolf.jpg",
            "canny_params": (120, 250),
            "title": "Lobo - Bordes marcados"
        }
    ]

    plt.figure(figsize=(15, 12))

    for i, img in enumerate(images, 1):
        download_image(img["url"], img["filename"])

        # Leer imagen y convertir a escala de grises
        image = cv2.imread(img["filename"], cv2.IMREAD_GRAYSCALE)
        edges = cv2.Canny(image, img["canny_params"][0], img["canny_params"][1])

        # Mostrar imagen original
        plt.subplot(len(images), 2, 2*i-1)
        plt.imshow(image, cmap='gray')
        plt.title(f"Original: {img['title']}")
        plt.axis('off')

        # Mostrar imagen con bordes detectados
        plt.subplot(len(images), 2, 2*i)
        plt.imshow(edges, cmap='gray')
        plt.title(f"Bordes: {img['title']}")
        plt.axis('off')

    plt.tight_layout()
    plt.show()
    print(" Detección de bordes completada en tres imágenes.")

if _name_ == "_main_":
    image_recognition_demo()