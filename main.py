from db_init import *
from game import *
from utils import *

def main():
    afficher_menu()
    choix = int(input("Votre choix :\n "))

    if choix == 1:
        Equipe = selection_equipe()
        monstre = selection_monstre()
        Hp_Monstre = Attack_vague(Equipe, monstre)
        Defense_vague(Equipe, monstre, Hp_Monstre)
        Vague(Equipe, monstre, Hp_Monstre)
        

    elif choix == 2:
        print("Voila les 3 score")

    elif choix == 3:
        print("Ciaoo")

    else:
        print("Choix inexistant")

main()
