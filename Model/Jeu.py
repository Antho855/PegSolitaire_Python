# Model/Jeu.py

from Model.Consts import CONST
from Model.Plateau import *
from Model.Position import *

#
# Stockage du jeu consistant en :
# - Un plateau stocké dans la clé const.BOARD
# - Une position désignant la bille à retirer dans la clé const.CENTER
# - Les éventuels axes de symétrie dans la clé const.SYMMETRIES
#


def type_jeu(jeu: dict) -> bool:
    """
    Détermine si le paramètre peut être un jeu ou non

    :param jeu: paramètre à tester
    :return: True si le paramètre est un jeu, False sinon
    """
    if type(jeu) is not dict:
        return False
    if len(jeu) < 4  or CONST.BOARD not in jeu or CONST.CENTER not in jeu or CONST.SYMMETRIES not in jeu\
            or CONST.NAME not in jeu:
        return False
    if jeu[CONST.NAME] not in CONST.CONFIGURATIONS:
        return False
    if not type_plateau(jeu[CONST.BOARD]):
        return False
    if not type_position(jeu[CONST.CENTER]):
        return False
    if jeu[CONST.SYMMETRIES] not in CONST.SYMMETRY_VALUES:
        return False
    return True


def construireJeu(nom : str) -> dict:
    """
    Donne la représentation du jeu selon son nom

    :param nom: La configuration du plateau
    :return: Le dictionnaire correspondant au jeu
    """

    if type(nom) != str:
        raise TypeError("construireJeu : le paramètre n’est pas une chaîne de caractères")

    if nom not in CONST.CONFIGURATIONS:
        raise ValueError(f"construireJeu : La configuration {nom} n’est pas reconnue. ")

    symetrie = CONST.ALL # Valeur de la symétrie par défaut


    # Recherche du plateau en fonction du nom
    if nom == CONST.ENGLISH:
        plateau = construirePlateauAnglais()
    elif nom == CONST.GERMAN:
        plateau : construirePlateauAllemand()
    elif nom == CONST.EUROPE:
        plateau = construirePlateauEurope()
    elif nom == CONST.ASYMMETRIC:
        plateau = construirePlateauAsymetrique()
        symetrie = CONST.NONE
    else:
        plateau = construirePlateauDiamant()

    # Recherche de la position où la bille est retirée
    centre_trouve = False
    ligne = 0
    dimension = getDimensionsPlateau(plateau)

    while centre_trouve is False and ligne < dimension: # Les lignes
        for col in range(dimension[0]): # Les colonnes
            if getPropertyPlateau(plateau, construirePosition(ligne, col)) == CONST.EMPTY:
                pos_centre = construirePosition(ligne,col)
                centre_trouve = True
        ligne += 1

    return {CONST.NAME : nom, CONST.BOARD : plateau, CONST.CENTER : pos_centre, CONST.SYMMETRIES : symetrie}

