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
    Crée un plateau anglais

    :return: Le plateau anglais sous la forme d'une liste de sous-listes.
    """

    plateau = []

    for li in range(7):
        ligne = []
        for co in range(7):
            if (li, co) == (3, 3):
                ligne.append(construireBille(CONST.EMPTY))
            elif (li in range(2, 5) or co in range(2, 5)):
                ligne.append(construireBille(CONST.PEG))
            else:
                ligne.append(None)
        plateau.append(ligne)

    return plateau


def construirePlateauAllemand() -> list[list[dict[str,str], str]]:
    """
    Crée un plateau allemand

    :return: Le plateau allemand sous la forme d'une liste de sous-listes
    """

    plateau = []

    for li in range(9):
        ligne = []
        for co in range(9):
            if (li, co) == (4, 4):
                ligne.append(construireBille(CONST.EMPTY))
            elif (li in range(3, 6) or co in range(3, 6)):
                ligne.append(construireBille(CONST.PEG))
            else:
                ligne.append(None)
        plateau.append(ligne)

    return plateau


def construirePlateauEurope() -> list[list[dict[str,str], str]]:
    """
    Crée un plateau européen

    :return: Le plateau européen sous la forme d'une liste de sous-listes
    """

    plateau = []

    for li in range(7):
        ligne = []
        for co in range(7):
            if li == 0 or li == 6:
                if 2 <= co <= 4:
                    ligne.append(construireBille(CONST.PEG))
                else:
                    ligne.append(None)
            elif li == 1 or li == 5:
                if 1 <= co <= 5:
                    ligne.append(construireBille(CONST.PEG))
                else:
                    ligne.append(None)
            elif li in [2, 3, 4]:
                if li == 2 and co == 3:
                    ligne.append(construireBille(CONST.EMPTY))
                else:
                    ligne.append(construireBille(CONST.PEG))
            else:
                ligne.append(None)
        plateau.append(ligne)

    return plateau


def construirePlateauAsymetrique() -> list[list[dict[str,str], str]]:
    """
    Crée un plateau asymetrique

    :return: Le plateau asymetrique sous la forme d'une liste de sous-listes
    """
    plateau = []

    for li in range(8):
        ligne = []
        for co in range(8):
            if (li, co) == (4, 3):
                ligne.append(construireBille(CONST.EMPTY))
            elif (li in range(3, 6) or co in range(2, 5)):
                ligne.append(construireBille(CONST.PEG))
            else:
                ligne.append(None)
        plateau.append(ligne)

    return plateau


def construirePlateauDiamant() -> list[list[dict[str,str], str]]:
    """
    Crée un plateau diamant

    :return: Le plateau diamant sous la forme d'une liste de sous-listes
    """

    plateau = []
    hauteur = 9

    for i in range(1, hauteur+1, 2):
        espace = (hauteur - i) // 2
        ligne = [None] * espace + [construireBille(CONST.PEG)] * i + [None] * espace
        plateau.append(ligne)
        if i == 9:
            ligne[5] = construireBille(CONST.EMPTY)
    for i in range(hauteur -2, 0, -2):
        espace = (hauteur - i) //2
        ligne = [None] * espace + [construireBille(CONST.PEG)] * i + [None] * espace
        plateau.append(ligne)

    return plateau



