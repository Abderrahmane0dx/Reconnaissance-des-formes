import cv2
import matplotlib.pyplot as plt

# Chargement (OpenCV lit en BGR -> conversion en RGB)
img = cv2.cvtColor(cv2.imread("astronaute.jpg"), cv2.COLOR_BGR2RGB)

# Niveaux de gris (8 bits)
gris = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

# Binaire (1 bit) avec un seuil de 128
_, binaire = cv2.threshold(gris, 128, 255, cv2.THRESH_BINARY)

# Séparation des trois canaux
R, G, B = cv2.split(img)

# Affichage des six résultats sur une ligne (chaque canal avec sa couleur)
images = [img, gris, binaire, R, G, B]
titres = ["Couleur : 3 × 8 bits", "Gris : 8 bits", "Binaire : 1 bit",
          "Canal R", "Canal G", "Canal B"]
cmaps = [None, "gray", "gray", "Reds_r", "Greens_r", "Blues_r"]

plt.figure(figsize=(18, 4))
for i in range(6):
    plt.subplot(1, 6, i + 1)
    plt.imshow(images[i], cmap=cmaps[i])
    plt.title(titres[i], fontweight="bold")
    plt.axis("off")
plt.tight_layout()
plt.savefig("resultat_exercice2.png")
plt.show()
