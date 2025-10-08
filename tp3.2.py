import random

ECOSYSTEM_SIZE = 3

ESPECE_1 = 1
ESPECE_2 = 2
ESPECE_3 = 3

predateur = {
    ESPECE_1: ESPECE_3,
    ESPECE_2: ESPECE_1,
    ESPECE_3: ESPECE_2,
}

def init_ecosystem():
    ecosystem = []

    for _ in range(ECOSYSTEM_SIZE):
        ligne = []
        for _ in range(ECOSYSTEM_SIZE):
            ligne.append(random.randint(ESPECE_1, ESPECE_3))

        ecosystem.append(ligne)

    return ecosystem


def affichage_ecosystem(ecosystem):
    for i, ligne in enumerate(ecosystem):
        for j in range(len(ligne)):
            print(ecosystem[i][j], end=" | ")
        print("")



def maj_ecosystem(ecosystem):
    courant = ecosystem[1][1]

    predateur_courant = predateur[courant]

    compte_predateur = 0
    compte_espece = 0

    for i, ligne in enumerate(ecosystem):
        for j, cellule in enumerate(ligne):
            if i == 1 and j == 1:
                continue
            if (cellule == predateur_courant):
                compte_predateur += 1
            if (cellule == courant):
                compte_espece += 1

    if compte_predateur > compte_espece:
        ecosystem[1][1] = predateur_courant

    elif (compte_espece + compte_predateur) > 4 :
        ecosystem[1][1] = random.choice([courant, predateur_courant])

    elif compte_espece < 4 and compte_predateur > 0 :
        ecosystem[1][1] = predateur_courant

    return ecosystem

ecosystem = init_ecosystem()
affichage_ecosystem(ecosystem)
print(36*"-")
up_ecosystem = maj_ecosystem(ecosystem)
affichage_ecosystem(up_ecosystem)