# Model/Deplacement.py

from Model.Consts import CONST
from Model.Couple import *

#
# Codage du déplacement
#
# Pour coder le déplacement, il faut repérer les pions qui se déplacent.
#
# Les déplacements ne doivent pas être modifiés.
# On n'écrira donc pas de setter
# Ils utilisent des couples quand c'est nécessaire
#
# On a besoin de connaître :
# - Le pion qui va se déplacer : Couple (position, bille) --> clé const.SRC
# - La position destination du pion qui va se déplacer : Tuple(ligne, colonne) --> clé const.DST
# - La liste des pions qui vont disparaître : liste de couples (position, bille)
#   Normalement, un seul pion disparaît à chaque déplacement. Mais dans la suite, on permettra aux pions
#   de pouvoir supprimer 2 ou 3 autres pions à la fois, et les pions qui disparaissent pourront "entraîner"
#   d'autres pions dans leur voisinage.
#


def type_deplacement(dep: dict) -> bool:
    """
    Permet de tester si le paramètre peut correspondre ou non à un déplacement.
    Retourne True si le paramètre est un déplacement, False sinon.

    :param dep: Paramètre à tester
    :return: True si c'est un déplacement, False sinon
    """
    if type(dep) is not dict:
        debug(f"Le paramètre {dep} n'est pas un dictionnaire")
        return False
    if CONST.SRC not in dep or CONST.DST not in dep or CONST.RM_LST not in dep:
        debug(f"Le dictionnaire {dep} ne contient pas une des clés {CONST.SRC}, {CONST.DST} ou {CONST.RM_LST}")
        return False
    if not type_couple(dep[CONST.SRC]) or not type_tuple_position(dep[CONST.DST]):
        debug(f"La source {dep[CONST.SRC]} n'est pas un couple ou la destination {dep[CONST.DST]} n'est pas un tuple de position")
        return False
    wrong = "Erreur !"
    if type(dep[CONST.RM_LST]) is not list:
        debug(f"L'élément {dep[CONST.RM_LST]} n'est pas une liste")
        return False
    if next((wrong for p in dep[CONST.RM_LST] if not type_couple(p)), True) == wrong:
        debug(f"Un des éléments de la liste {dep[CONST.RM_LST]} n'est pas un couple")
        return False
    return True


def construireDeplacement(couple : tuple[tuple[int, int], str], position : dict[str, int], liste_couple : list[tuple]) -> dict:
    """
    Renvoie le déplacement

    :param couple: Le couple correspondant à la bille à déplacer
    :param position: La position de déstination
    :param liste_couple: La liste des billes à supprimer
    :return: Le dictionnaire correspondant au déplacement
    """

    if not(type_couple(couple)): # Vérifie si le premier paramètre est un couple (tuple)
        raise TypeError("construireDeplacement : le premier paramètre n’est pas un couple.")

    if not(type_position(position)): # Vérifie si le deuxième paramètre est un tuple de position
        raise TypeError("construireDeplacement : le second paramètre n’est pas une position")

    if type(liste_couple) != list: # Vérifie si le type du 3ème paramètre (si c'est une liste)
        raise TypeError("construireDeplacement : le troisième paramètre n’est pas une liste de couples. ")

    for element in liste_couple:
        if not(type_couple(element)): # Vérifie si les éléments de la liste sont tous des couples "corrects"
            raise TypeError("construireDeplacement : le troisième paramètre n’est pas une liste de couples. ")

    return {CONST.SRC : couple, CONST.DST : positionToTuple(position), CONST.RM_LST : liste_couple}


def getSourcePositionDeplacement(deplacement : dict) -> dict[str, int]:
    """
    Donne la position de la source du déplacement

    :param deplacement: Le déplacement à traiter
    :return: Le dictionnaire correspondant à la position de la source
    """

    if not(type_deplacement(deplacement)): # Vérifie si c'est un déplacement 'correct'
        raise TypeError(" getSourcePositionDeplacement : le paramètre n’est pas un déplacemen")

    return tupleToPosition(deplacement[CONST.SRC][0]) # Transforme en dictionnaire la position de la source


def getDestinationPositionDeplacement(deplacement : dict) -> dict[str, int]:
    """
    Donne la position de la destination

    :param deplacement: Le déplacement à traiter
    :return: Le dictionnaire correspondant à la position de destination
    """

    if not(type_deplacement(deplacement)): # Vérifie si c'est un déplacement 'correct'
        raise TypeError("getDestinationPositionDeplacement : le paramètre n’est pas un déplacement")

    return tupleToPosition(deplacement[CONST.DST]) # Transforme en dictionnaire la position de la destination


def getListePositionsASupprimerDeplacement(deplacement : dict) -> dict[str, int]:
    """
    Donne la liste des positions des bille à supprimer

    :param deplacement: Le déplacement à traiter
    :return: La liste des positions à supprimer
    """

    if not(type_deplacement(deplacement)): # Vérifie si c'est un déplacement 'correct'
        raise TypeError("getListePositionsASupprimerDeplacement : le paramètre n’est pas un déplacement")

    return [tupleToPosition(element[0]) for element in deplacement[CONST.RM_LST]] # Liste des positions à supprimer transformées en dictionnaire