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

    for li in range(7):  # 7 lignes
        ligne = []
        for co in range(7):  # 7 colonnes
            if (li, co) == (3, 3):  # Coordonnées du centre
                ligne.append(construireBille(CONST.EMPTY))
            elif (li in range(2, 5) or co in range(2, 5)):
                # Remplissage de billes de la ligne 2 à 4 et de la colonne 2 à 4
                ligne.append(construireBille(CONST.PEG))
            else:
                ligne.append(None)
        plateau.append(ligne)

    return plateau


def construirePlateauAllemand() -> list[list[dict[str, str], str]]:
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

    for li in range(9):  # 9 lignes
        ligne = []
        for co in range(9):  # 9 colonnes
            if (li, co) == (4, 4):  # Coordonnées de la case vide
                ligne.append(construireBille(CONST.EMPTY))
            elif (li in range(3, 6) or co in range(3, 6)):
                # Remplissage de billes de la ligne 3 à 5 et de la colonne 3 à 5
                ligne.append(construireBille(CONST.PEG))
            else:
                ligne.append(None)
        plateau.append(ligne)

    return plateau


def construirePlateauEurope() -> list[list[dict[str, str], str]]:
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

    for li in range(7):  # 7 lignes
        ligne = []
        for co in range(7):  # 7 colonnes
            if li == 0 or li == 6:  # 1er et dernière lignes
                if 2 <= co <= 4:  # Colonnes 2 à 4
                    ligne.append(construireBille(CONST.PEG))
                else:
                    ligne.append(None)
            elif li == 1 or li == 5:
                if 1 <= co <= 5:
                    ligne.append(construireBille(CONST.PEG))
                else:
                    ligne.append(None)
            elif li in [2, 3, 4]:
                if li == 2 and co == 3:  # Coordonnées de la case vide
                    ligne.append(construireBille(CONST.EMPTY))
                else:
                    ligne.append(construireBille(CONST.PEG))
            else:
                ligne.append(None)
        plateau.append(ligne)

    return plateau


def construirePlateauAsymetrique() -> list[list[dict[str, str], str]]:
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

    for li in range(8):  # 8 lignes
        ligne = []
        for co in range(8):  # 8 colonnes
            if (li, co) == (4, 3):  # Coordonnées de la case vide
                ligne.append(construireBille(CONST.EMPTY))
            elif (li in range(3, 6) or co in range(2, 5)):
                ligne.append(construireBille(CONST.PEG))
            else:
                ligne.append(None)
        plateau.append(ligne)

    return plateau


def construirePlateauDiamant() -> list[list[dict[str, str], str]]:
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

    for i in range(1, hauteur + 1, 2):  # Partie supérieur du losange dont la ligne centrale
        espace = (hauteur - i) // 2
        ligne = [None] * espace + [construireBille(CONST.PEG)] * i + [None] * espace
        plateau.append(ligne)
        if i == 9:  # Placement de la case vide
            ligne[4] = construireBille(CONST.EMPTY)

    for i in range(hauteur - 2, 0, -2):  # Partie indérieur du losange
        espace = (hauteur - i) // 2
        ligne = [None] * espace + [construireBille(CONST.PEG)] * i + [None] * espace
        plateau.append(ligne)

    return plateau


def getDimensionsPlateau(plateau: list[list[dict[str, str] | None]]) -> tuple[int, int]:
    """
    Donne les dimensions du plateau

    :param plateau: Le plateau à traiter
    :return: Le tuple des dimensions (lignes, colonnes)
    """

    if type_plateau(plateau) is False:
        raise TypeError("getDimensionsPlateau : le paramètre n’est pas un plateau ")

    return (len(plateau), len(plateau[0]))


def verifierPositionPlateau(plateau: list[list[dict[str, str] | None]], position: dict) -> bool:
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

    lin = getLignePosition(position)
    col = getColonnePosition(position)

    if ((lin > -1 and lin < len(plateau)) and (col > -1 and col < len(plateau[0]))) and type_bille(plateau[lin][col]):
        res = True
    else:
        res = False

    return res


def getPropertyPlateau(plateau: list[list[dict[str, str] | None]], position: dict) -> str:
    """
    Donne la propriété de la bille (case)

    :param plateau: Le plateau à traiter
    :param position: La position à traiter
    :return: La propriété de la bille en str
    """
    # Vérifier si la position est valide
    if not verifierPositionPlateau(plateau, position):
        raise ValueError("getPropertyPlateau : La position est en dehors du plateau")

    # Récupérer la bille à la position donnée
    bille = plateau[position[CONST.NLINE]][position[CONST.NCOL]]

    # Retourner la propriété de la bille ou du vide
    return bille[CONST.PROPERTY]


def afficherPlateau(plateau: list[list[dict[str, str] | None]]) -> None:
    """
    Crée une version visuelle du plateau

    :param plateau: Plateau à représenter
    :return: Rien
    """

    alphabet = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]
    dimension = getDimensionsPlateau(plateau)

    for li in range(dimension[0]):  # Les lignes du plateau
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
    for i in range(1, dimension[0] + 1):  # La dernière lignes avec les chiffres
        ch += " " + str(i)
    print(ch)

    return None


def getBillePlateau(plateau: list[list[str, None]], position: dict[str, int]) -> dict[str, str]:
    """
    Retourne la bille à la position passée en paramètre

    :param plateau: Le plateau à traiter
    :param position: La position à traiter
    :return: La bille à la position passée en paramètre
    """

    if not (verifierPositionPlateau(plateau, position)):
        raise ValueError("getBillePlateau : La position est en dehors du plateau ")

    if getPropertyPlateau(plateau, position) == CONST.EMPTY:
        raise ValueError("getBillePlateau : Il n’y pas de bille en position donnée ")

    return plateau[position[CONST.NLINE]][position[CONST.NCOL]]


def setBillePlateau(plateau: list[list[str, None]], position: dict[str, int], bille: dict[str, str]) -> dict[str, str]:
    """
    Modifie la bille se trouvant à la position donnée en paramètre avec la bille
    donnée en paramètre

    :param plateau: Le plateau à traiter
    :param position: La position à traiter
    :param bille: La bille qu'on va placer
    :return: La bille (ou le vide) remplacée
    """

    if not (verifierPositionPlateau(plateau, position)):
        raise ValueError("setBillePlateau : La position est en dehors du plateau")

    bille_remplace = getBillePlateau(plateau, position)
    plateau[position[CONST.NLINE]][position[CONST.NCOL]] = bille

    return bille_remplace


def isBillePlateau(plateau: list[list[str, None]], position: dict[str, int]) -> bool:
    """
    Retourne si il y a une bille à la position donnée

    :param plateau: Le plateau à traiter
    :param position: La position à traiter
    :return: Un booléen attestant de la présence de la bille (True) ou non (False)
    """

    if not (type_plateau(plateau)):
        raise TypeError("isBillePlateau : Le 1er paramètre n'est pas un plateau")

    if not (type_position(position)):
        raise TypeError("isBillePlateau : Le 2nd paramètre n'est pas une position")

    emplacement = plateau[position[CONST.NLINE]][position[CONST.NCOL]]

    return emplacement != None and emplacement[CONST.PROPERTY] == CONST.PEG


def isPositionVidePlateau(plateau: list[list[str, None]], position: dict[str, int]) -> bool:
    """
    Retourne si la position passée en paramètre est vide

    :param plateau: Le plateau à traiter
    :param position: La position à traiter
    :return: Un booléen attestant d'une case vide (True) ou non (False)
    """

    if not (verifierPositionPlateau(plateau, position)):
        raise ValueError("isPositionVidePlateau : La position est en dehors du plateau")

    return getPropertyPlateau(plateau, position) == CONST.EMPTY


def viderPositionPlateau(plateau: list[list[str, None]], position: dict[str, int]) -> None:
    """
    Vide la case à la position donnée

    :param plateau: Le plateau à traiter
    :param position: La position où la bille sera vide
    :return: Rien
    """

    if not (verifierPositionPlateau(plateau, position)):
        raise ValueError("viderPositionPlateau : La position est en dehors du plateau ")

    emplacement = plateau[position[CONST.NLINE]][position[CONST.NCOL]]
    emplacement[CONST.PROPERTY] = CONST.EMPTY

    return None


def getDeplacementPlateau(plateau: list[list[str, None]], position_source: dict[str, int],
                          position: dict[str, int]) -> dict:
    """
    Renvoie le déplacement correspondant aux paramètres (source, destination)

    :param plateau: Le plateau à traiter
    :param position_source: La position de la bille source
    :param position: La position de destination
    :return: Le déplacement correspondant sous la forme d'un dictionnaire
    """

    deplacement = None
    bille_a_deplacer = getPropertyPlateau(plateau, position_source)
    dimension = getDimensionsPlateau(plateau)

    if bille_a_deplacer == CONST.PEG:  # Vérifie si la position source a bien une bille

        if getPropertyPlateau(plateau, position) == CONST.EMPTY:  # Vérifie si la position de destination est bien vide

            if position_source[CONST.NLINE] == position[CONST.NLINE]:  # Compare si les positions ont la même ligne
                difference = abs(position_source[CONST.NCOL] - position[CONST.NCOL])
                col_centre = (position_source[CONST.NCOL] + position[CONST.NCOL]) // 2
                pos_centre = construirePosition(position[CONST.NLINE], col_centre)

                if difference == 2 and getPropertyPlateau(plateau,pos_centre) in CONST.PROPERTIES:  # Vérifie s'il n'y a une case de différence et que celle-ci soit une bille
                    couple_source = construireCouple(position_source, getBillePlateau(plateau, position_source))
                    liste_bille_sup = [construireCouple(pos_centre, getBillePlateau(plateau, pos_centre))]
                    if liste_bille_sup[0][1][CONST.PROPERTY] == CONST.VERTICAL:
                        pos_bille_haute = construirePosition(position_source[CONST.NLINE] - 1, col_centre)
                        pos_bille_basse = construirePosition(position_source[CONST.NLINE] + 1, col_centre)
                        if pos_bille_haute[CONST.NLINE] >= 0:
                            liste_bille_sup.append(construireCouple(pos_bille_haute, getBillePlateau(plateau, pos_bille_haute)))
                        if pos_bille_basse[CONST.NLINE] < dimension[0]:
                            liste_bille_sup.append(construireCouple(pos_bille_basse, getBillePlateau(plateau, pos_bille_basse)))
                        deplacement = construireDeplacement(couple_source, position, liste_bille_sup)

            elif position_source[CONST.NCOL] == position[CONST.NCOL]:  # Compare si les positions ont la même colonne
                difference = abs(position_source[CONST.NLINE] - position[CONST.NLINE])
                lig_centre = (position_source[CONST.NLINE] + position[CONST.NLINE]) // 2
                pos_centre = construirePosition(lig_centre, position[CONST.NCOL])

                if difference == 2 and getPropertyPlateau(plateau, pos_centre) in CONST.PROPERTIES:  # Vérifie s'il n'y a une case de différence et que celle-ci soit une bille
                    couple_source = construireCouple(position_source, getBillePlateau(plateau, position_source))
                    liste_bille_sup = [construireCouple(pos_centre, getBillePlateau(plateau, pos_centre))]
                    deplacement = construireDeplacement(couple_source, position, liste_bille_sup)


    elif bille_a_deplacer == CONST.TWO: # Vérifie si c'est une bille '2'
        if getPropertyPlateau(plateau, position) == CONST.EMPTY:  # Vérifie si la position de destination est bien vide

            if position_source[CONST.NLINE] == position[CONST.NLINE]:  # Compare si les positions ont la même ligne
                difference = abs(position_source[CONST.NCOL] - position[CONST.NCOL])

                if difference == 3 or difference == 2:
                    couple_source = construireCouple(position_source, getBillePlateau(plateau, position_source))
                    lst_bille_sup = []
                    if position_source[CONST.NCOL] < position[CONST.NCOL]: # Compare l'emplacement des 2 positions
                        for i in range(1, difference):
                            pos = construirePosition(position_source[CONST.NLINE], position_source[CONST.NCOL] + i)
                            if getPropertyPlateau(plateau, pos) in CONST.PROPERTIES:
                                lst_bille_sup.append(construireCouple(pos, getBillePlateau(plateau, pos)))
                    else:
                        for i in range(1, difference):
                            pos = construirePosition(position_source[CONST.NLINE], position_source[CONST.NCOL] - i)
                            if getPropertyPlateau(plateau, pos) in CONST.PROPERTIES:
                                lst_bille_sup.append(construireCouple(pos, getBillePlateau(plateau, pos)))

                    if len(lst_bille_sup) > 0:
                        deplacement = construireDeplacement(couple_source, position, lst_bille_sup)

            elif position_source[CONST.NCOL] == position[CONST.NCOL]:  # Compare si les positions ont la même colonne
                difference = abs(position_source[CONST.NLINE] - position[CONST.NLINE])

                if difference == 3 or difference == 2:
                    couple_source = construireCouple(position_source, getBillePlateau(plateau, position_source))
                    lst_bille_sup = []
                    if position_source[CONST.NLINE] < position[CONST.NLINE]: # Compare l'emplacement des 2 positions
                        for i in range(1, difference):
                            pos = construirePosition(position_source[CONST.NLINE] + i, position_source[CONST.NCOL])
                            if getPropertyPlateau(plateau, pos) in CONST.PROPERTIES:
                                lst_bille_sup.append(construireCouple(pos, getBillePlateau(plateau, pos)))
                    else:
                        for i in range(1, difference):
                            pos = construirePosition(position_source[CONST.NLINE] - i, position_source[CONST.NCOL])
                            if getPropertyPlateau(plateau, pos) in CONST.PROPERTIES:
                                lst_bille_sup.append(construireCouple(pos, getBillePlateau(plateau, pos)))

                    if len(lst_bille_sup) > 0:
                        deplacement = construireDeplacement(couple_source, position, lst_bille_sup)

    elif bille_a_deplacer == CONST.THREE: # Vérifie si c'est une bille '3'
        if getPropertyPlateau(plateau, position) == CONST.EMPTY:  # Vérifie si la position de destination est bien vide

            if position_source[CONST.NLINE] == position[CONST.NLINE]:  # Compare si les positions ont la même ligne
                difference = abs(position_source[CONST.NCOL] - position[CONST.NCOL])

                if difference in [4,3,2]:
                    couple_source = construireCouple(position_source, getBillePlateau(plateau, position_source))
                    lst_bille_sup = []
                    if position_source[CONST.NCOL] < position[CONST.NCOL]: # Compare l'emplacement des 2 positions
                        for i in range(1, difference):
                            pos = construirePosition(position_source[CONST.NLINE], position_source[CONST.NCOL] + i)
                            if getPropertyPlateau(plateau, pos) in CONST.PROPERTIES:
                                lst_bille_sup.append(construireCouple(pos, getBillePlateau(plateau, pos)))
                    else:
                        for i in range(1, difference):
                            pos = construirePosition(position_source[CONST.NLINE], position_source[CONST.NCOL] - i)
                            if getPropertyPlateau(plateau, pos) in CONST.PROPERTIES:
                                lst_bille_sup.append(construireCouple(pos, getBillePlateau(plateau, pos)))
                    if len(lst_bille_sup) > 0:
                        deplacement = construireDeplacement(couple_source, position, lst_bille_sup)

            elif position_source[CONST.NCOL] == position[CONST.NCOL]:  # Compare si les positions ont la même colonne
                difference = abs(position_source[CONST.NLINE] - position[CONST.NLINE])

                if difference in [4,3,2]:
                    couple_source = construireCouple(position_source, getBillePlateau(plateau, position_source))
                    lst_bille_sup = []
                    if position_source[CONST.NLINE] < position[CONST.NLINE]: # Compare l'emplacement des 2 positions
                        for i in range(1, difference):
                            pos = construirePosition(position_source[CONST.NLINE] + i, position_source[CONST.NCOL])
                            if getPropertyPlateau(plateau, pos) in CONST.PROPERTIES:
                                lst_bille_sup.append(construireCouple(pos, getBillePlateau(plateau, pos)))
                    else:
                        for i in range(1, difference):
                            pos = construirePosition(position_source[CONST.NLINE] - i, position_source[CONST.NCOL])
                            if getPropertyPlateau(plateau, pos) in CONST.PROPERTIES:
                                lst_bille_sup.append(construireCouple(pos, getBillePlateau(plateau, pos)))

                    if len(lst_bille_sup) > 0:
                        deplacement = construireDeplacement(couple_source, position, lst_bille_sup)



    return deplacement


def appliquerDeplacementPlateau(plateau: list[list[str, None]], deplacement: dict) -> None:
    """
    Applique le déplacement passé en paramètre

    :param plateau: Le plateau à traiter
    :param deplacement: Le déplacement à exécuter
    :return: Rien
    """

    # Obtenir les différentes positions impliquées dans le déplacement
    pos_source = getSourcePositionDeplacement(deplacement)
    pos_dest = getDestinationPositionDeplacement(deplacement)
    pos_bille_sup = getListePositionsASupprimerDeplacement(deplacement)

    # Obtenir les cases correspondantes aux positions
    case_source = plateau[pos_source[CONST.NLINE]][pos_source[CONST.NCOL]]
    case_dest = plateau[pos_dest[CONST.NLINE]][pos_dest[CONST.NCOL]]

    # Fais les manipulations sur les billes des différentes positions
    case_source[CONST.PROPERTY] = CONST.EMPTY
    case_dest[CONST.PROPERTY] = CONST.PEG

    # Vide les cases des billes de la liste
    for pos in pos_bille_sup:
        case = plateau[pos[CONST.NLINE]][pos[CONST.NCOL]]
        case[CONST.PROPERTY] = CONST.EMPTY

    return None


def annulerDeplacementPlateau(plateau: list[list[str, None]], deplacement: dict) -> None:
    """
    Annule le déplacement passé en paramètre

    :param plateau: Le plateau à traiter
    :param deplacement: Le déplacement à annuler
    :return: Rien
    """

    # Identifie toutes les positions prises en compte dans le déplacement
    position_source = getSourcePositionDeplacement(deplacement)
    position = getDestinationPositionDeplacement(deplacement)
    position_bille_sup = getListePositionsASupprimerDeplacement(deplacement)

    # Rajoute les billes de la liste des positions
    for pos in position_bille_sup:
        plateau[pos[CONST.NLINE]][pos[CONST.NCOL]][CONST.PROPERTY] = CONST.PEG

    # Retire la bille de la destination du déplacement
    plateau[position[CONST.NLINE]][position[CONST.NCOL]][CONST.PROPERTY] = CONST.EMPTY

    # Rajoute la bille de la source du déplacement
    plateau[position_source[CONST.NLINE]][position_source[CONST.NCOL]][CONST.PROPERTY] = CONST.PEG

    return None


def chercherDeplacementsPlateau(plateau: list[list[str, None]]) -> list[dict] | list:
    """
    Renvoie l'ensemble des déplacements possibles

    :param plateau: Le plateau à traiter
    :return: La liste de tous les déplacements possibles (ou une liste vide)
    """

    deplacements_possibles = []

    # Récupérer la liste des positions des billes du plateau
    positions_billes = getPositionBillesPlateau(plateau)

    # Parcourir toutes les positions des billes
    for position_source in positions_billes:
        ligne, colonne = position_source
        position_source = construirePosition(ligne, colonne)
        if isBillePlateau(plateau, position_source):
            # Rechercher les déplacements possibles dans les 4 directions
            directions = [
                (0, -2),(0, 2),(-2, 0),(2, 0),  # Gauche, Droite, Haut, Bas
                (0, -3),(0, 3),(-3, 0),(3, 0),  # Gauche (3 cases), Droite (3 cases), Haut (3 cases), Bas (3 cases)
                (0, -4),(0, 4),(-4, 0),(4, 0)  # Gauche (4 cases), Droite (4 cases), Haut (4 cases), Bas (4 cases)
            ]
            for direction in directions:
                ligne_dst = ligne + direction[0]
                colonne_dst = colonne + direction[1]
                position_destination = construirePosition(ligne_dst, colonne_dst)
                if verifierPositionPlateau(plateau, position_destination):
                    deplacement = getDeplacementPlateau(plateau, position_source, position_destination)
                    if deplacement:
                        deplacements_possibles.append(deplacement)

    return deplacements_possibles


def getScorePlateau(plateau : list[list[str, None]], centre : dict[str, int]) -> int:
    """
    Renvoie le score du plateau

    :param plateau: Le plateau à traiter
    :param centre: La position du 'centre'
    :return: Le score correspondant à un entier
    """

    if not(type_plateau(plateau)): # Vérifie si le premier paramètre est un plateau
        raise TypeError("getScorePlateau : le premier paramètre n’est pas un plateau")

    if not(type_position(centre)): # Vérifie si le second paramètre est une position
        raise TypeError("getScorePlateau : le second paramètre n’est pas une position ")

    score = 0
    dimension = getDimensionsPlateau(plateau)

    for li in range(dimension[0]):
        for co in range(dimension[1]):
            case = plateau[li][co]
            if case != None:
                if case[CONST.PROPERTY] == CONST.PEG:
                    score += abs(li - centre[CONST.NLINE]) + abs(co - centre[CONST.NCOL])

    return score


def getPositionBillesPlateau(plateau : list[list[str, None]]) -> list[tuple[int, int]]:
    """
    Retourne la liste des positions des billes de ce plateau

    :param plateau: Le plateau à traiter
    :return: La liste de tuples des positions des billes présentes
    """

    # Vérifie si le paramètre est un plateau
    if not(type_plateau(plateau)):
        raise TypeError("getPositionBillesPlateau : le paramètre n’est pas un plateau")

    # Vérifie la présence d'une bille à chaque case
    lst = []
    dimension = getDimensionsPlateau(plateau)
    for li in range(dimension[0]):
        for co in range(dimension[1]):
            pos = construirePosition(li, co)
            if isBillePlateau(plateau, pos):
                lst.append(positionToTuple(pos))

    return lst


def modifierPropertyPlateau(plateau : list[list[str, None]], lst : list[tuple[int, int]], n : int, propriete : str, suppression : bool) -> None:
    """
    Modifie les propriétés du plateau

    :param plateau: Le plateau à traiter
    :param lst: La liste des positions à traiter
    :param n: Le nombre de modifications à effectuer
    :param propriete: La propriété à mettre pour les billes
    :param suppression: Le booléen qui indique si on retire les billes voisines horizontales et verticales
    :return: Rien
    """

    modif = 0
    while modif < n and len(lst) > 0:
        pos = lst[len(lst)-1-modif]
        plateau[pos[0]][pos[1]][CONST.PROPERTY] = propriete
        if suppression:
            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)] # Haut, Bas, Gauche, Droite
            for x, y in directions:
                li = pos[0] + x
                co = pos[1] + y
                if (li, co) in lst:
                    lst.remove((li, co))
        modif += 1
    return None


def setModeAvancePlateau(plateau : list[list[str, None]], mode : str, pourcentage : float) -> None:
    """
    Création du mode avancé 1

    :param plateau: Le plateau à traiter
    :param mode: Le mode à mettre en place
    :param pourcentage: Le pourcentage permettant d'obtenir le nombre de billes spéciales
    :return: Rien
    """

    if not(type_plateau(plateau)):
        raise TypeError("setModeAvancePlateau : le premier paramètre n’est pas un plateau")

    if not(0 < pourcentage < 1):
        raise ValueError("setModeAvancePlateau : le troisième paramètre doit être un pourcentage compris entre 0 et 1")

    nb_alea = random() * pourcentage
    lst_pos_bille = getPositionBillesPlateau(plateau)
    shuffle(lst_pos_bille)
    n = round(len(lst_pos_bille) * nb_alea)


    if mode == CONST.ADVANCED_1_MODE: # Positionnement aléatoire des billes selon les paramètres du mode avancé 1
        modifierPropertyPlateau(plateau, lst_pos_bille, round(n*2/3), CONST.TWO, True)
        modifierPropertyPlateau(plateau, lst_pos_bille, round(n*1/3), CONST.THREE, True)

    elif mode == CONST.ADVANCED_2_MODE: # Positionnement aléatoire des billes selon les paramètres du mode avancé 2
        modifierPropertyPlateau(plateau, lst_pos_bille, round(n*2/5), CONST.HORIZONTAL, True)
        modifierPropertyPlateau(plateau, lst_pos_bille, round(n*2/5), CONST.VERTICAL, True)
        modifierPropertyPlateau(plateau, lst_pos_bille, round(n*1/5), CONST.BOTH, True)

    return None



