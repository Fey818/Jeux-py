# Initialiser la base de données

def afficher_header(texte: str):
    print("-" * 50)
    print(texte.center(50))
    print("-" * 50)
def afficher_menu():
    #vider terminaml

    # Afficher mon en-tête
    titre = "JOUE A MON ZEU"
    afficher_header(titre)
    # Afficher les choix possibles
    print("1. Démarrer une nouvelle partie")
    print("2. Afficher les 3 meilleurs scores")
    print("3. Quitter")
    
