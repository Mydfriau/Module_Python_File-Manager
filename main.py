# main.py

import file_utils as module

def menu():
    """
        Afficher le menu
    """
    print("\n=== MENU ===")
    print("1. Copier un fichier/dossier")
    print("2. Déplacer un fichier/dossier")
    print("3. Lister le répertoire courant")
    print("q. Quitter")

def cp():
    """
        Copier le fichier/dossier choisie
    """
    src, dest = input("source_path dest_path: ").split()
    try:
        module.cp(src, dest)
        print("Copie réussie.")
    except Exception as e:
        print(f"Erreur : {e}")

def mv():
    """
        Déplacer le fichier/dossier choisie
    """
    src, dest = input("source_path dest_path: ").split()
    try:
        module.mv(src, dest)
        print("Déplacement réussi.")
    except Exception as e:
        print(f"Erreur : {e}")

def ls():
    """
        Lister le contenue actuelle du repertoire
    """
    print("Contenu du répertoire courant :")
    for item in module.ls():
        print(f" - {item}")

if __name__ == "__main__":
    menu()
    while True:
        choix = input("Choisissez une option : ")

        if choix == "1":
            cp()

        elif choix == "2":
            mv()

        elif choix == "3":
            ls()

        elif choix == "q":
            print("Au revoir !")
            break

        else:
            print("Option invalide. Veuillez réessayer.")
