import cv2
import matplotlib.pyplot as plt

# Chargement en niveaux de gris
img = cv2.imread("Cameraman.jpg", cv2.IMREAD_GRAYSCALE)

# Transformations : nouvelle valeur = a * pixel + b
sombre = cv2.convertScaleAbs(img, alpha=0.35, beta=0)        # [0, 90]
claire = cv2.convertScaleAbs(img, alpha=0.45, beta=130)      # [130, 245]
faible = cv2.convertScaleAbs(img, alpha=0.30, beta=80)       # [80, 155]

images = [img, sombre, claire, faible]
titres = ["Bien contrastée", "Sombre", "Claire", "Faible contraste"]
couleurs = ["#3b3b4f", "#4f5266", "#d9a845", "#5a9e9e"]

plt.figure(figsize=(14, 6))
for i in range(4):
    # Ligne 1 : les images
    plt.subplot(2, 4, i + 1)
    plt.imshow(images[i], cmap="gray", vmin=0, vmax=255)
    plt.title(titres[i], fontweight="bold")
    plt.axis("off")

    # Ligne 2 : les histogrammes
    plt.subplot(2, 4, i + 5)
    plt.hist(images[i].ravel(), bins=256, range=(0, 256), color=couleurs[i])
    plt.xticks([0, 128, 255])
    plt.yticks([])

plt.tight_layout()
plt.savefig("resultat_exercice4.png")
plt.show()
