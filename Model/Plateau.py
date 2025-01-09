from random import random, shuffle

from Model.Deplacement import *
from Model.Position import *
from Model.debug import debug


#
# Le plateau représente la grille où sont placées les billes (pegs).
# Il constitue le coeur du jeu car c'est dans ce fichier
# où vont être programmées toutes les règles du jeu.
#
# Un plateau sera simplement une liste de liste.
#
# Pour simplifier l'implémentation, on imposera que toutes les lignes possèdent
# le même nombre de cases (tableau 2D régulier).
#
# Les cases du plateau ne pourront contenir que None pour indiquer une case qui n'existe pas
# ou une "bille".
#
# Un emplacement vide est une bille contenant la propriété const.EMPTY ! (Se rappeler que None ne
# désigne pas une case vide mais une "case inexistante").
#

def type_plateau(plateau: list[list[dict[str, str] | None]]) -> bool:
    """
    Permet de vérifier que le paramètre correspond à un plateau.
    Renvoie True si c'est le cas, False sinon.

    :param plateau: Objet qu'on veut tester
    :return: True s'il correspond à un plateau, False sinon
    """
    if type(plateau) is not list:
        return False
    wrong = "Erreur !"
    if len(plateau) == 0:
        return False
    if type(plateau[0]) is not list:
        return False
    n_c = len(plateau[0])
    if next((wrong for line in plateau if type(line) is not list or len(line) != n_c), True) == wrong:
        return False
    if next((wrong for line in plateau for c in line if c is not None and not type_bille(c)), True) == wrong:
        return False
    return True


def construirePlateauAnglais() -> list[list[dict[str, str], str]]:
    """
    Crée un plateau anglais:
        #  . . 0 0 0 . .
        #  . . 0 0 0 . .
        #  0 0 0 0 0 0 0
        #  0 0 0 _ 0 0 0
        #  0 0 0 0 0 0 0
        #  . . 0 0 0 . .
        #  . . 0 0 0 . .

    :return: Le plateau anglais sous la forme d'une liste de sous-listes.
    """

    plateau = []

    for li in range(7): # 7 lignes
        ligne = []
        for co in range(7): # 7 colonnes
            if (li, co) == (3, 3):  # Coordonnées du centre
                ligne.append(construireBille(CONST.EMPTY))
            elif (li in range(2, 5) or co in range(2, 5)):
                # Remplissage de billes de la ligne 2 à 4 et de la colonne 2 à 4
                ligne.append(construireBille(CONST.PEG))
            else:
                ligne.append(None)
        plateau.append(ligne)

    return plateau


def construirePlateauAllemand() -> list[list[dict[str,str], str]]:
    """
    Crée un plateau allemand
        #  . . . 0 0 0 . . .
        #  . . . 0 0 0 . . .
        #  . . . 0 0 0 . . .
        #  0 0 0 0 0 0 0 0 0
        #  0 0 0 0 _ 0 0 0 0
        #  0 0 0 0 0 0 0 0 0
        #  . . . 0 0 0 . . .
        #  . . . 0 0 0 . . .
        #  . . . 0 0 0 . . .
    :return: Le plateau allemand sous la forme d'une liste de sous-listes
    """

    plateau = []

    for li in range(9): # 9 lignes
        ligne = []
        for co in range(9): # 9 colonnes
            if (li, co) == (4, 4): # Coordonnées de la case vide
                ligne.append(construireBille(CONST.EMPTY))
            elif (li in range(3, 6) or co in range(3, 6)):
                # Remplissage de billes de la ligne 3 à 5 et de la colonne 3 à 5
                ligne.append(construireBille(CONST.PEG))
            else:
                ligne.append(None)
        plateau.append(ligne)

    return plateau


def construirePlateauEurope() -> list[list[dict[str,str], str]]:
    """
    Crée un plateau européen:
        #  . . 0 0 0 . .
        #  . 0 0 0 0 0 .
        #  0 0 0 _ 0 0 0
        #  0 0 0 0 0 0 0
        #  0 0 0 0 0 0 0
        #  . 0 0 0 0 0 .
        #  . . 0 0 0 . .

    :return: Le plateau européen sous la forme d'une liste de sous-listes
    """

    plateau = []

    for li in range(7): # 7 lignes
        ligne = []
        for co in range(7): # 7 colonnes
            if li == 0 or li == 6:  # 1er et dernière lignes
                if 2 <= co <= 4: # Colonnes 2 à 4
                    ligne.append(construireBille(CONST.PEG))
                else:
                    ligne.append(None)
            elif li == 1 or li == 5:
                if 1 <= co <= 5:
                    ligne.append(construireBille(CONST.PEG))
                else:
                    ligne.append(None)
            elif li in [2, 3, 4]:
                if li == 2 and co == 3: # Coordonnées de la case vide
                    ligne.append(construireBille(CONST.EMPTY))
                else:
                    ligne.append(construireBille(CONST.PEG))
            else:
                ligne.append(None)
        plateau.append(ligne)

    return plateau


def construirePlateauAsymetrique() -> list[list[dict[str,str], str]]:
    """
    Crée un plateau asymetrique:
        #  . . 0 0 0 . . .
        #  . . 0 0 0 . . .
        #  . . 0 0 0 . . .
        #  0 0 0 0 0 0 0 0
        #  0 0 0 _ 0 0 0 0
        #  0 0 0 0 0 0 0 0
        #  . . 0 0 0 . . .
        #  . . 0 0 0 . . .

    :return: Le plateau asymetrique sous la forme d'une liste de sous-listes
    """
    plateau = []

    for li in range(8): # 8 lignes
        ligne = []
        for co in range(8): # 8 colonnes
            if (li, co) == (4, 3): # Coordonnées de la case vide
                ligne.append(construireBille(CONST.EMPTY))
            elif (li in range(3, 6) or co in range(2, 5)):
                ligne.append(construireBille(CONST.PEG))
            else:
                ligne.append(None)
        plateau.append(ligne)

    return plateau


def construirePlateauDiamant() -> list[list[dict[str,str], str]]:
    """
    Crée un plateau diamant:
        #  . . . . 0 . . . .
        #  . . . 0 0 0 . . .
        #  . . 0 0 0 0 0 . .
        #  . 0 0 0 0 0 0 0 .
        #  0 0 0 0 _ 0 0 0 0
        #  . 0 0 0 0 0 0 0 .
        #  . . 0 0 0 0 0 . .
        #  . . . 0 0 0 . . .
        #  . . . . 0 . . . .

    :return: Le plateau diamant sous la forme d'une liste de sous-listes
    """

    plateau = []
    hauteur = 9

    for i in range(1, hauteur+1, 2): # Partie supérieur du losange dont la ligne centrale
        espace = (hauteur - i) // 2
        ligne = [None] * espace + [construireBille(CONST.PEG)] * i + [None] * espace
        plateau.append(ligne)
        if i == 9: # Placement de la case vide
            ligne[5] = construireBille(CONST.EMPTY)

    for i in range(hauteur -2, 0, -2): # Partie indérieur du losange
        espace = (hauteur - i) //2
        ligne = [None] * espace + [construireBille(CONST.PEG)] * i + [None] * espace
        plateau.append(ligne)


    return plateau


def getDimensionsPlateau(plateau : list[list[dict[str,str] | None]]) -> tuple[int, int]:
    """
    Donne les dimensions du plateau

    :param plateau: Le plateau à traiter
    :return: Le tuple des dimensions (lignes, colonnes)
    """

    if type_plateau(plateau) is False:
        raise TypeError("getDimensionsPlateau : le paramètre n’est pas un plateau ")

    return (len(plateau), len(plateau[0]))


def verifierPositionPlateau(plateau : list[list[dict[str,str] | None]], position : dict) -> bool:
    """
    Verifie si la position donnée est bien une case jouable

    :param plateau: Le plateau à traiter
    :param position: La position à vérifier
    :return: Un booléen correpondant à la présence d'une case ou non à cette position
    """

    if type_plateau(plateau) is False:
        raise TypeError("verifierPositionPlateau : le premier paramètre n’est pas un plateau")

    if type_position(position) is False:
        raise TypeError("verifierPositionPlateau : le second paramètre n’est pas une position ")

    return plateau[position[CONST.NLINE]][position[CONST.NCOL]] != None


def getPropertyPlateau(plateau : list[list[dict[str,str] | None]], position : dict) -> str:
    """
    Donne la propriété de la bille (case)

    :param plateau: Le plateau à traiter
    :param position: La position à traiter
    :return: La propriété de la bille en str
    """
    dimension = getDimensionsPlateau(plateau)

    if position[CONST.NLINE] < 0 or position[CONST.NLINE] > dimension[0] or position[CONST.NCOL] < 0 or position[CONST.NCOL] > dimension[1]:
        raise ValueError("getPropertyPlateau : La position est en dehors du plateau")


    if verifierPositionPlateau(plateau, position) is False:
        raise TypeError("Ce n'est pas une emplacement jouable")

    return plateau[position[CONST.NLINE]][position[CONST.NCOL]][CONST.PROPERTY]


def afficherPlateau(plateau : list[list[dict[str,str] | None]]) -> None:
    """
    Crée une version visuelle du plateau

    :param plateau: Plateau à représenter
    :return: Rien
    """

    alphabet = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]
    dimension = getDimensionsPlateau(plateau)

    for li in range(dimension[0]): # Les lignes du plateau
        ch = alphabet[li]
        for co in range(dimension[1]):
            if verifierPositionPlateau(plateau, construirePosition(li, co)) is False:
                ch += "  "
            elif getPropertyPlateau(plateau, construirePosition(li, co)) == CONST.PEG:
                ch += " O"
            else:
                ch += " ."
        print(ch)

    ch = " "
    for i in range(1, dimension[0] +1): # La dernière lignes avec les chiffres
        ch += " " + str(i)
    print(ch)


    return None