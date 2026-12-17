from huggingface_hub import hf_hub_download
from zipfile import ZipFile
from pathlib import PurePosixPath
from collections import Counter

REPO_ID = "gfermoto/birds-eu-merged"
FILENAME = "merged_cls.zip"

# 1. Télécharger l'archive dans le cache Hugging Face
zip_path = hf_hub_download(
    repo_id=REPO_ID,
    filename=FILENAME,
    repo_type="dataset"
)

print("Archive récupérée :", zip_path)

# 2. Lire les noms des dossiers sans extraire les images
species_by_split = {
    "train": set(),
    "val": set()
}

with ZipFile(zip_path, "r") as archive:

    for filename in archive.namelist():

        path = PurePosixPath(filename)
        parts = path.parts

        # Structure : merged_cls/train/Nom espèce/image.jpg
        if len(parts) >= 4 and parts[1] in species_by_split:
            split = parts[1]
            species = parts[2]

            # Vérifier qu'il s'agit bien d'un fichier image
            if path.suffix.lower() in (
                ".jpg", ".jpeg", ".png", ".webp"
            ):
                species_by_split[split].add(species)

# 3. Afficher les espèces
train_species = species_by_split["train"]
val_species = species_by_split["val"]

print("\nNombre d'espèces train :", len(train_species))
print("Nombre d'espèces val :", len(val_species))

print("\n===== LISTE DES ESPECES =====")

for i, species in enumerate(sorted(train_species), start=1):
    print(f"{i:03d} - {species}")

# 4. Vérifier les différences entre les splits
print("\nEspèces uniquement dans train :")
print(sorted(train_species - val_species))

print("\nEspèces uniquement dans val :")
print(sorted(val_species - train_species))

# 5. Exporter la liste dans un fichier texte
with open("liste_especes.txt", "w", encoding="utf-8") as f:
    for species in sorted(train_species):
        f.write(species + "\n")

print("\nListe exportée dans liste_especes.txt")
