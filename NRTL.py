# ======================================================================
# IMPORTATION DES BIBLIOTHÈQUES
# ======================================================================

import numpy as np
# NumPy permet la manipulation de tableaux (arrays),
# le calcul vectorisé et l'utilisation de fonctions mathématiques
# telles que exp(), log(), etc.

import matplotlib.pyplot as plt
# Matplotlib est utilisée pour la visualisation graphique des résultats


# ======================================================================
# DÉFINITION DE LA FONCTION NRTL (NON-RANDOM TWO-LIQUID)
# ======================================================================
def nrtl_binary(x1, T, a12, a21, alpha):
    """
    Calcul des coefficients d’activité selon le modèle NRTL
    pour un mélange binaire.

    Le modèle NRTL est basé sur le concept de compositions locales,
    introduisant une non-randomness dans la distribution moléculaire.

    PARAMÈTRES
    ----------
    x1 : float ou numpy.ndarray
        Fraction molaire du composant 1 (éthanol)
    T : float
        Température absolue (Kelvin)
    a12, a21 : float
        Paramètres énergétiques d’interaction (en Kelvin)
        liés aux énergies d’interaction moléculaire
    alpha : float
        Paramètre de non-randomness (sans dimension)
        0.2 ≤ alpha ≤ 0.47 en pratique

    RETOUR
    ------
    gamma1, gamma2 : float ou numpy.ndarray
        Coefficients d’activité des composants 1 et 2
    """

    # ==================================================================
    # FRACTIONS MOLAIRES
    # ==================================================================

    # Calcul de la fraction molaire du composant 2 (eau)
    # Hypothèse : mélange binaire → x1 + x2 = 1
    x2 = 1 - x1

    # ==================================================================
    # PARAMÈTRES τ (TAU)
    # ==================================================================
    # Les paramètres τ_ij représentent_
