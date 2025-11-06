# file_utils.py

import shutil
import os
from pathlib import Path

def cp(src: str, dest: str) -> None:
    """
    Copie un fichier ou un dossier de src vers dest.
    """
    try:
        src_path = Path(src)
        dest_path = Path(dest)

        if not src_path.exists():
            raise FileNotFoundError(f"Le chemin source '{src}' n'existe pas.")

        if src_path.is_file():
            shutil.copy2(src_path, dest_path)
        elif src_path.is_dir():
            shutil.copytree(src_path, dest_path, dirs_exist_ok=True)
        else:
            raise ValueError(f"Le chemin source '{src}' n'est ni un fichier ni un dossier.")
        
    except Exception as e:
        print(f"Erreur : {e}")

def mv(src: str, dest: str) -> None:
    """
    Déplace un fichier ou un dossier de src vers dest.
    """
    try:
        src_path = Path(src)
        dest_path = Path(dest)

        if not src_path.exists():
            raise FileNotFoundError(f"Le chemin source '{src}' n'existe pas.")

        shutil.move(str(src_path), str(dest_path))
        
    except Exception as e:
        print(f"Erreur : {e}")

def ls() -> list[str]:
    """
    Liste tous les fichiers et dossiers du répertoire courant.
    """
    return [entry.name for entry in Path.cwd().iterdir()]
