import cv2
import matplotlib.pyplot as plt

# Chargement en niveaux de gris et affichage
img = cv2.imread("Cameraman.jpg", cv2.IMREAD_GRAYSCALE)
plt.imshow(img, cmap="gray")
plt.title("Image originale")
plt.axis("off")
plt.show()

tailles = [512, 128, 32, 16]
niveaux = [256, 16, 4, 2]
bits = ["8 bits", "4 bits", "2 bits", "1 bit"]

plt.figure(figsize=(14, 7))
for i in range(4):
    # Ligne 1 : échantillonnage (réduction puis agrandissement au plus proche voisin)
    petite = cv2.resize(img, (tailles[i], tailles[i]))
    grande = cv2.resize(petite, (512, 512), interpolation=cv2.INTER_NEAREST)
    plt.subplot(2, 4, i + 1)
    plt.imshow(grande, cmap="gray", vmin=0, vmax=255)
    plt.title(f"{tailles[i]}×{tailles[i]} pixels", fontweight="bold")
    plt.axis("off")

    # Ligne 2 : quantification (on garde niveaux[i] niveaux de gris)
    pas = 256 // niveaux[i]
    quantifiee = (img // pas) * pas
    plt.subplot(2, 4, i + 5)
    plt.imshow(quantifiee, cmap="gray", vmin=0, vmax=255)
    plt.title(f"{niveaux[i]} niveaux ({bits[i]})", fontweight="bold")
    plt.axis("off")

plt.tight_layout()
plt.savefig("resultat_exercice1.png")
plt.show()
