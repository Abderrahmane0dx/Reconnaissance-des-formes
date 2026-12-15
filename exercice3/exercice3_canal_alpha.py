import cv2
import matplotlib.pyplot as plt
import numpy as np

# 1. Chargement et conversion en RGB
img = cv2.cvtColor(cv2.imread("astronaute.jpg"), cv2.COLOR_BGR2RGB)
h, w = img.shape[:2]

# 2. Canal alpha artificiel : de 0 (gauche) à 255 (droite)
alpha = np.tile(np.linspace(0, 255, w), (h, 1)).astype(np.uint8)

# 3. Combinaison R, G, B + alpha -> image RGBA
R, G, B = cv2.split(img)
rgba = cv2.merge([R, G, B, alpha])

# 4. Image RGBA sur un fond vert / 5. Canal alpha en niveaux de gris
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.gca().set_facecolor("green")   # fond visible là où l'image est transparente
plt.imshow(rgba)
plt.title("Image RGBA composée sur fond vert")
plt.xticks([]), plt.yticks([])

plt.subplot(1, 2, 2)
plt.imshow(alpha, cmap="gray", vmin=0, vmax=255)
plt.title("Canal alpha : 0 = transparent, 255 = opaque")
plt.axis("off")

plt.tight_layout()
plt.savefig("resultat_exercice3.png")
plt.show()
