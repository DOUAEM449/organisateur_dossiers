# Organisateur de dossiers

Petit script Python pour rassembler des fichiers d'extensions spécifiées depuis un dossier source
vers un dossier de destination.

## Description

Le script `organisateur.py` parcourt récursivement un dossier source et copie (par défaut)
les fichiers dont l'extension figure dans la liste `EXTENSIONS` vers le dossier `DEST_DIR`.

Points notables :
- Les chemins source et destination sont définis par les constantes `SOURCE_DIR` et `DEST_DIR`.
- Sous Windows, utilisez un littéral brut (préfixer le chemin par `r`) pour éviter les échappements.
- Par défaut le script utilise `shutil.copy2` pour copier les fichiers. Remplacez par
  `shutil.move` si vous souhaitez déplacer (couper/coller) au lieu de copier.
- En cas de doublon de noms, le script ajoute un suffixe `_1`, `_2`, ... pour éviter
  les collisions.

## Prérequis

- Python 3.7+
- Pas de dépendances externes (utilise uniquement la bibliothèque standard).

## Utilisation

1. Ouvrez `organisateur.py` et ajustez les constantes en tête du fichier :
   - `SOURCE_DIR` : chemin du dossier à parcourir
   - `DEST_DIR` : dossier où rassembler les fichiers
   - `EXTENSIONS` : ensemble d'extensions à rassembler (ex: `.pdf`, `.docx`)

2. Exécutez le script depuis la ligne de commande :

```bash
python organisateur.py
```

Le script affichera les fichiers copiés et un résumé à la fin.

## Exemple

Modifier `SOURCE_DIR` :

```python
SOURCE_DIR = r"C:\Users\hp\Downloads\TP Machine Learning DSBD"
DEST_DIR = r"C:\Users\hp\Downloads\organisateur_dossiers\TDS"
EXTENSIONS = {'.pdf', '.doc', '.docx', '.ppt', '.pptx', '.txt', '.xls', '.xlsx'}
```

Puis lancer :

```bash
python organisateur.py
```

## Avertissement

Faites une sauvegarde si vous changez `shutil.copy2` en `shutil.move`, car les fichiers
seront réellement déplacés.

## Licence

Usage personnel. Adaptez et réutilisez à volonté.
