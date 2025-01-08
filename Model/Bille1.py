# Model/Bille.py
#


from Model.Consts import CONST
from Model.debug import debug
from Model.Consts import CONST

#
# La bille
#
# L'objet bille va représenter à la fois la bille du jeu et le "trou" sans bille !
#
# La bille sera représentée par un dictionnaire.
# Une bille pourra être :
#   - vide (absence de bille) : CONST.EMPTY
#   - normale : CONST.PEG
#   - bille pouvant passer par-dessus au plus deux billes : CONST.TWO
#   - bille pouvant passer par-dessus au plus trois billes : CONST.THREE
#   - bille entraînant ses voisines de gauche et droite dans la suppression : CONST.HORIZONTAL
#   - bille entraînant ses voisines de bas et haut dans la suppression : CONST.VERTICAL
#   - bille entraînant toutes ses voisines (gauche, droite, bas et haut) dans la suppression : CONST.BOTH
# Cet état est sauvegardé dans la clé :
#   - CONST.PROPERTY
#
# Toutes les propriétés possibles sont énumérées dans l'ensemble' CONST.PROPERTIES
#


def type_bille(bille: dict) -> bool:
    """
    Permet de vérifier si l'argument peut correspondre ou non à une bille

    :param bille: Objet dont on veut tester le type
    :return: True s'il s'agit d'une bille, False sinon.
    """
    if type(bille) is not dict:
        debug(f"La bille {bille} n'est pas un dictionnaire")
        return False
    if CONST.PROPERTY not in bille:
        debug("La clé const.PROPERTY n'est pas dans le dictionnaire")
        return False
    if bille[CONST.PROPERTY] not in CONST.PROPERTIES:
        debug(f"La valeur {bille[CONST.PROPERTY]} ne fait pas partie des propriétés {CONST.PROPERTIES}")
        return False
    return True


def construireBille(propriete: str = CONST.PEG) -> dict[str, str]:
    """
    Constuit le dictionnaire correpondant à la bille

    :param propriete: Chaine de caractère permettant de créer une certaine bille
    :return: Un dictionnaire correpsondant à cette bille
    """

    if type(propriete) != str:
        raise TypeError("constuireBille : Le paramètre n'est pas une chaîne de caractères")

    if propriete not in CONST.PROPERTIES:
        raise ValueError(f"constuireBille : la proprété ({propriete}) n'est pas reconnue")

    return {CONST.PROPERTY: propriete}


def construireVide() -> dict:
    """
    Crée une case vide

    :param: Aucun
    :return: Un dictionnaire avec pour valeur CONST.EMPTY (case sans bille)
    """

    return construireBille(CONST.EMPTY)


def getPropertyBille(bille: dict[str, str]) -> str:
    """
    Retourne la propriété de la bille passé en paramètre

    :param bille: Un dictionnaire correspondant à la bille
    :return: La propriété de la bille
    """

    if type_bille(bille) != dict:
        raise TypeError("getPropertyBille : Le paramètre n'est pas une bille")

    return bille[CONST.PROPERTIES]


def setPropertyBille(bille: dict[str, str], propriete: str) -> None:
    """
    Modifie la propriété de la bille passée en paramètre par la propriété également passé en paramètre

    :param bille: La bille passée en paramètre
    :param propriete: La propriété à mettre dans la bille
    :return: Rien
    """

    if type_bille(bille) is False:
        raise TypeError("setPropertyBille : Le premier paramètre n’est pas une bille ")
    if type(propriete) != str:
        raise TypeError("setPropertyBille : Le second paramètre n’est pas une chaîne de caractères.")
    if bille[CONST.PROPERTY] not in CONST.PROPERTIES:
        raise ValueError(f"setPropertyBille : Le second paramètre {propriete} n’est pas une propriété ")

    bille[CONST.PROPERTIES] = propriete

    return None
