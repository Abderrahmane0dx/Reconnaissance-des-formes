import cv2
import matplotlib.pyplot as plt
import numpy as np

# Chargement en niveaux de gris et mise à 512 × 512
img = cv2.imread("Cameraman.jpg", cv2.IMREAD_GRAYSCALE)
img = cv2.resize(img, (512, 512))
h, w = img.shape

# 1. Translation : 80 px à droite, 40 px vers le bas
M_trans = np.float32([[1, 0, 80],
                      [0, 1, 40]])
translation = cv2.warpAffine(img, M_trans, (w, h))

# 2. Rotation de 30° autour du centre
M_rot = cv2.getRotationMatrix2D((w / 2, h / 2), 30, 1)
rotation = cv2.warpAffine(img, M_rot, (w, h))

# 3. Réduction à 128 × 128
reduite = cv2.resize(img, (128, 128))

# Affichage côte à côte
images = [img, translation, rotation, reduite]
titres = ["Originale 512×512", "Translation (80, 40)",
          "Rotation 30°", "Réduite ×0,25 (128×128)"]

plt.figure(figsize=(16, 4.5))
for i in range(4):
    plt.subplot(1, 4, i + 1)
    plt.imshow(images[i], cmap="gray", vmin=0, vmax=255)
    plt.title(titres[i], fontweight="bold")
    plt.axis("off")
plt.tight_layout()
plt.savefig("resultat_exercice5.png")
plt.show()
