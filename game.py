import random
from db_init import *

def selection_equipe():
    for nom, stats in Personnage.items():
        print("-", nom, stats)

    Equipe = []
    i = 0

    while len(Equipe) < 3:
        print("choisis perso")
        perso = input()

        if perso in Equipe:
            print("Il a deja ete selectionner")
        elif perso not in Personnage:
            print("N'est pas dans la liste")
        else:
            Equipe.append(perso)
            print(Equipe[i])
            i = i + 1

    print("Ok voici les persos\n")
    print(Equipe)
    return Equipe


def selection_monstre():
    nom, stats = random.choice(list(Monstre.items()))

    print("Choix du monstre aleatoirement")
    print("-", nom, stats)

    return nom, stats
    
    

def Attack_vague(Equipe, monstre):
    Hp_Monstre = monstre[1]["HP"]
    for nom in Equipe:
        attaque = Personnage[nom]["Attack"]
        defense = monstre[1]["Defense"]
                #faut calculer tout les degats reunni et enlever tant de Hp_Monstre
        
        degats = attaque - (defense // 3)


        if degats < 0:
            degats = 0
            
        Hp_Monstre = Hp_Monstre - degats
        #faut sauvegarder la premeire attack et enlever sur la deuxiemment

        print(nom, "attaque", monstre[0], "et fait", degats, "degats", "Et il reste", Hp_Monstre)

        if Hp_Monstre <= 0:
            
            print("Mort")
            new_mon = selection_monstre()
            
        else :
            
            print("Tour Du Monstre" )
    
    return(Hp_Monstre)
                #voire si le monstre est mort 
        #si pas mort lancer attack aleatoire du monstre sur un perso
        #sinon on 
        

def Defense_vague(Equipe, monstre, Hp_Monstre):
        Hp_Monstre
         
        if Hp_Monstre <=0:
            return Hp_Monstre

        Choix_perso_random =random.choice(Equipe)
        Hp_Perssonage = Personnage[Choix_perso_random]["HP"]       
        attaque = monstre[1]["Attack"]
        defense = Personnage[Choix_perso_random] ["Defense"]

        degats = attaque - (defense // 3)
        if degats < 0:
            degats = 0
        Hp_Perssonage = Hp_Perssonage - degats
        print(monstre[0], "attaque", Choix_perso_random, "et fait", degats, "degats", "Et il reste", Hp_Perssonage)
        if Hp_Perssonage <=0:
        #faire en sorte qu'il n'attaque plus
            Equipe.remove(Choix_perso_random)
            print (Choix_perso_random, "Est mort")

        return(Hp_Perssonage)

def Vague(Equipe, monstre, Hp_Monstre):
    while len(Equipe) > 0:
        print("Nouvelle Vague")
        Attack_vague(Equipe, monstre)
        Defense_vague(Equipe, monstre, Hp_Monstre)
    print("Tu a perdu")
    return

    
    


