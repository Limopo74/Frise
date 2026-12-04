# Photographes, suite : six absents du lot 5601. Sources : Wikipédia en français.
from urllib.parse import quote

PG = 'Photographes'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_PG2 = [
    (7306, PG, 'Gustave Le Gray', '1820-08-30', '1884-07', False, 1, True, "Ses marines combinent deux négatifs, l'un pour le ciel, l'autre pour la mer.", wp('Gustave Le Gray')),
    (7312, PG, 'August Sander', '1876-11-17', '1964-04-20', False, 1, True, "Il fait le portrait de toute la société allemande, métier par métier.", wp('August Sander')),
    (7320, PG, 'Weegee', '1899-06-12', '1968-12-26', False, 1, True, "Il arrive souvent avant la police sur les crimes de New York, grâce à sa radio.", wp('Weegee')),
    (7339, PG, 'Elliott Erwitt', '1928-07-26', '2023-11-29', False, 1, True, "Photographe de Magnum à l'humour tendre, grand amateur de chiens.", wp('Elliott Erwitt')),
    (7340, PG, 'Malick Sidibé', '1935', '2016-04-14', True, 2, True, "Photographe de Bamako : la jeunesse malienne qui danse dans les années 1960.", wp('Malick Sidibé')),
    (7342, PG, 'Daidō Moriyama', '1938-10-10', 'en cours', False, 1, True, "Photographe japonais des rues de Tokyo en noir et blanc très contrasté.", wp('Daidō Moriyama')),
]


PAYS_PG2 = """
7306 FR|7312 DE|7320 US|7339 US|7340 ML|7342 JP
"""
