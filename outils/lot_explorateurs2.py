# Explorateurs, suite : huit absents du lot 5701. Sources : Wikipédia en français.
from urllib.parse import quote

EXP = 'Explorateurs'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_EXP2 = [
    (7420, EXP, 'Jeanne Barret', '1740-07-27', '1807-08-05', False, 1, True, "Déguisée en homme sur l'expédition de Bougainville : première femme à faire le tour du monde.", wp('Jeanne Barret')),
    (7422, EXP, 'Mungo Park', '1771-09-11', '1806', False, 1, True, "Écossais qui explore le fleuve Niger et s'y noie.", wp('Mungo Park')),
    (7428, EXP, 'Isabella Bird', '1831-10-15', '1904-10-07', False, 1, True, "Voyageuse anglaise qui parcourt seule les Rocheuses, le Japon et le Tibet.", wp('Isabella Bird')),
    (7433, EXP, 'Matthew Henson', '1866-08-08', '1955-03-09', False, 1, True, "Compagnon afro-américain de Peary vers le pôle Nord, longtemps oublié.", wp('Matthew Henson')),
    (7441, EXP, 'Ella Maillart', '1903-02-20', '1997-03-27', False, 1, True, "Voyageuse suisse en Asie centrale, avec Peter Fleming puis Annemarie Schwarzenbach.", wp('Ella Maillart')),
    (7445, EXP, 'Tenzing Norgay', '1914-05-29', '1986-05-09', False, 2, True, "Sherpa népalais, au sommet de l'Everest avec Hillary le 29 mai 1953.", wp('Tenzing Norgay')),
    (7446, EXP, 'Thor Heyerdahl', '1914-10-06', '2002-04-18', False, 1, True, "Il traverse le Pacifique sur le radeau Kon-Tiki en 1947.", wp('Thor Heyerdahl')),
    (7447, EXP, 'Edmund Hillary', '1919-07-20', '2008-01-11', False, 2, True, "Néo-Zélandais, premier au sommet de l'Everest avec Tenzing Norgay.", wp('Edmund Hillary')),
]


PAYS_EXP2 = """
7420 FR|7422 GB|7428 GB|7433 US|7441 CH|7445 NP|7446 NO|7447 NZ
"""
