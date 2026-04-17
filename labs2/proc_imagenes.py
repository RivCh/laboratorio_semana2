import cv2
import numpy as np
import matplotlib.pyplot as plt

# Cargar imagen
imagen = cv2.imread('LAB_SEMANA2/labs2/imagen_prueba.jpg')

# Convertir de BGR a RGB
imagen_rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)

plt.figure(figsize=(10, 5))
plt.subplot(1, 3, 1)
plt.imshow(imagen_rgb)
plt.title("Imagen Original (RGB)")
plt.axis("off")

gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

plt.subplot(1, 3, 2)
plt.imshow(gris, cmap='gray')
plt.title("Escala de Grises")
plt.axis("off")

alpha = 1.5 
beta = 50   

brillo = cv2.convertScaleAbs(gris, alpha=alpha, beta=beta)

plt.subplot(1, 3, 3)
plt.imshow(brillo, cmap='gray')
plt.title(f"Brillo (α={alpha}, β={beta})")
plt.axis("off")

plt.tight_layout()
plt.show()