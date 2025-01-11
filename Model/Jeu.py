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


def construireJeu(nom_configuration):
    """
    Construit un dictionnaire représentant le jeu en fonction de la configuration du plateau.
    :param nom_configuration: Nom de la configuration du plateau (str)
    Une vérification est faite, si la chaine de caractère ne correspond à aucune configuration, une ValueError
    s'affichera.

    :return: Dictionnaire représentant le jeu (dict)
    :raise TypeError: Si le paramètre n'est pas une chaîne de caractères
    :raise ValueError: Si le nom de la configuration n'est pas reconnu
    """
    if not isinstance(nom_configuration, str):
        raise TypeError("construireJeu : le paramètre n'est pas une chaîne de caractères")

    if nom_configuration not in CONST.CONFIGURATIONS:
        raise ValueError(f"construireJeu : La configuration {nom_configuration} n'est pas reconnue.")

    # Initialisation des valeurs par défaut :
    jeu = {
        CONST.NAME: nom_configuration,
        CONST.BOARD: None,
        CONST.CENTER: None,
        CONST.SYMMETRIES: CONST.NONE
    }
    #Plateau Anglais
    if nom_configuration == CONST.ENGLISH:
        jeu[CONST.BOARD] = construirePlateauAnglais()
        jeu[CONST.CENTER] = construirePosition(3, 3)
        jeu[CONST.SYMMETRIES] = CONST.ALL
    #Plateau Allemand
    elif nom_configuration == CONST.GERMAN:
        jeu[CONST.BOARD] = construirePlateauAllemand()
        jeu[CONST.CENTER] = construirePosition(4, 4)
        jeu[CONST.SYMMETRIES] = CONST.ALL
    #Plateau Européen
    elif nom_configuration == CONST.EUROPE:
        jeu[CONST.BOARD] = construirePlateauEurope()
        jeu[CONST.CENTER] = construirePosition(2, 3)
        jeu[CONST.SYMMETRIES] = CONST.ALL
    #Plateau Diamant
    elif nom_configuration == CONST.DIAMOND:
        jeu[CONST.BOARD] = construirePlateauDiamant()
        jeu[CONST.CENTER] = construirePosition(4, 4)
        jeu[CONST.SYMMETRIES] = CONST.ALL
    #Plateau Asymetrique
    elif nom_configuration == CONST.ASYMMETRIC:
        jeu[CONST.BOARD] = construirePlateauAsymetrique()
        jeu[CONST.CENTER] = construirePosition(4, 3)
        jeu[CONST.SYMMETRIES] = CONST.NONE

    return jeu



def getNomJeu(jeu : dict) -> str:
    """
    Renvoie le nom du jeu

    :param jeu: Le jeu à traiter
    :return: Le nom du jeu en str
    """

    return jeu[CONST.NAME]


def getCentreJeu(jeu : dict) -> dict[str, int]:
    """
    Renvoie la position de la bille à retirer

    :param jeu: Le jeu à traiter
    :return: La position de la billa à retirer sous la forme d'un dictionnaire
    """

    return jeu[CONST.CENTER]


def getPlateauJeu(jeu: dict) -> list[list[dict[str,str] | None]]:
    """
    Renvoie le plateau de jeu

    :param jeu: Le jeu à traiter
    :return: Le plateau de jeu sous la forme de liste en 2D
    """

    return jeu[CONST.BOARD]


def getSymetriesJeu(jeu : dict) -> str:
    """
    Renvoie toutes les symétries du plateau

    :param jeu: Le jeu à traiter
    :return: Les symétries du jeu en str
    """

    return jeu[CONST.SYMMETRIES]


def getScoreJeu(jeu : dict) -> int:
    """
    Retourne le score du jeu

    :param jeu: Le jeu à traiter
    :return: Le score sous la forme d'un entier
    """

    if not(type_jeu(jeu)):
        raise TypeError("getScoreJeu : le paramètre n’est pas un jeu ")

    return getScorePlateau(jeu[CONST.BOARD], jeu[CONST.CENTER])


