# Fiches ajoutées pour relier des fiches restées isolées (numéros 16022 et suivants)
from urllib.parse import quote


def w(terme):
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(terme)


# (n°, rubrique, titre, début, fin, vers, importance, personne, texte, source)
LOT_CPL = [
    (16022, 'Droits et libertés', 'Émeutes de Stonewall', '1969-06-28', '1969-07-03', False, 3, False, "Une descente de police dans un bar gay de New York déclenche plusieurs nuits d'émeutes : point de départ du mouvement pour les droits des homosexuels.", w('Émeutes de Stonewall')),
]

PAYS_CPL = """
16022 US
"""
