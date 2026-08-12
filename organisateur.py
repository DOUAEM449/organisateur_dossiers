import os
import shutil
from pathlib import Path

# 1. Spécifier le chemin du dossier source (ML)
# N'oublie pas d'ajouter 'r' avant le chemin sous Windows
SOURCE_DIR = r"C:\Users\hp\Downloads\TP Machine Learning DSBD"

# 2. Le dossier فين غايتجمّعو les fichiers
DEST_DIR = r"C:\Users\hp\Downloads\organisateur_dossiers\TDS"

# 3. Les extensions dial les fichiers li bghiti t-rassembler
EXTENSIONS = {'.pdf', '.doc', '.docx', '.ppt', '.pptx', '.txt', '.xls', '.xlsx'}

def organiser_fichiers(source, destination, extensions):
    source_path = Path(source)
    dest_path = Path(destination)
    
    # Création du dossier destination s'il n'existe pas
    dest_path.mkdir(parents=True, exist_ok=True)
    
    compteur = 0
    
    # Parcours récursif de tous les sous-dossiers
    for file_path in source_path.rglob('*'):
        # Éviter de lire dans le dossier destination s'il est à l'intérieur de source
        if dest_path in file_path.parents or file_path.parent == dest_path:
            continue
            
        if file_path.is_file() and file_path.suffix.lower() in extensions:
            target_file = dest_path / file_path.name
            
            # Gestion des doublons (si 2 fichiers ont le même nom f des sous-dossiers différents)
            idx = 1
            while target_file.exists():
                stem = file_path.stem
                suffix = file_path.suffix
                target_file = dest_path / f"{stem}_{idx}{suffix}"
                idx += 1
            
            # Copie du fichier (utilisez shutil.move au lieu de shutil.copy2 si vous voulez les déplacer)
            shutil.copy2(file_path, target_file)
            print(f"[OK] Copié : {file_path.name} -> {target_file.name}")
            compteur += 1
            
    print(f"\nOpération terminée ! {compteur} fichier(s) rassemblé(s) dans :\n{dest_path}")

if __name__ == "__main__":
    organiser_fichiers(SOURCE_DIR, DEST_DIR, EXTENSIONS)