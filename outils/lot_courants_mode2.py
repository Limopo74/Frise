# Courants de mode, suite : tribus et styles absents du lot 38 (numéros 7201 et suivants, trous laissés par les doublons retirés).
# Sources : Wikipédia en français. Numéros 7201 et suivants.
from urllib.parse import quote

CM = 'Courants de mode'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_CM2 = [
    (7202, CM, 'Macaronis', '1760', '1780', True, 1, False, "Jeunes Anglais revenus d'Italie, aux perruques immenses et aux habits voyants.", wp('Macaroni (mode)')),
    (7203, CM, 'Incroyables et Merveilleuses', '1794', '1799', False, 2, False, "Sous le Directoire, la jeunesse dorée de Paris s'habille de façon extravagante après la Terreur.", wp('Incroyables et Merveilleuses')),
    (7206, CM, 'Mode romantique', '1825', '1840', True, 1, False, "Manches gigot énormes, taille serrée et jupes en cloche.", wp('Mode romantique 1830')),
    (7208, CM, 'Mouvement pour la réforme vestimentaire', '1851', '1900', False, 1, False, "Des militantes, dont Amelia Bloomer, réclament des vêtements sans corset ; le pantalon bouffant prend son nom.", wp('Bloomer (vêtement)')),
    (7210, CM, 'Mode esthétique', '1870', '1900', True, 1, False, "En Angleterre, des artistes rejettent le corset pour des robes souples inspirées du Moyen Âge.", wp('Aesthetic dress')),
    (7215, CM, 'Zoot suit', '1938', '1945', True, 1, False, "Costume très large aux épaules et pantalon taille haute, porté par les jeunes Afro-Américains et Mexicains-Américains.", wp('Zoot suit')),
    (7220, CM, 'Beatniks', '1950', '1965', True, 1, False, "Cols roulés noirs, bérets et lunettes noires, autour des écrivains de la Beat Generation.", wp('Beatnik')),
    (7221, CM, 'Rockabilly', '1954', '1960', True, 1, False, "Jeans retroussés, blousons de cuir et cheveux gominés, avec Elvis Presley.", wp('Rockabilly')),
    (7222, CM, 'Blousons noirs', '1958', '1965', True, 1, False, "Bandes de jeunes en cuir noir dans les banlieues françaises.", wp('Blousons noirs')),
    (7224, CM, 'Yéyé', '1960', '1966', True, 1, False, "La mode des jeunes de Salut les copains : robes trapèze, frange, bottes.", wp('Yéyé')),
    (7228, CM, 'Skinheads', '1968', '1972', True, 1, False, "Première vague née chez les jeunes ouvriers anglais : crâne rasé, bretelles, chaussures Dr. Martens.", wp('Skinhead')),
    (7229, CM, 'Glam rock', '1971', '1975', True, 1, False, "Paillettes, maquillage et plateformes, avec David Bowie.", wp('Glam rock')),
    (7232, CM, 'Gothique', '1979', 'en cours', True, 1, False, "Noir, dentelles et maquillage pâle, né avec la musique cold wave.", wp('Mouvement gothique')),
    (7233, CM, 'New Romantics', '1979', '1984', True, 1, False, "Jeunes Londoniens aux tenues théâtrales, chemises à jabot et maquillage.", wp('New Romantic')),
    (7234, CM, 'Preppy', '1979', '1985', True, 1, False, "Le style des étudiants chics américains : polo, mocassins, pull sur les épaules.", wp('Preppy')),
    (7242, CM, 'Heroin chic', '1993', '1997', True, 1, False, "Mannequins très maigres et teint pâle dans la publicité ; la mode est critiquée.", wp('Heroin chic')),
    (7243, CM, 'Harajuku et kawaii', '1995', 'en cours', True, 1, False, "Dans le quartier de Tokyo, les jeunes mélangent les styles, souvent colorés et mignons.", wp('Mode de Harajuku')),
    (7244, CM, 'Style an 2000', '1998', '2003', True, 1, False, "Tons métallisés, taille basse et lunettes teintées, à l'arrivée du nouveau millénaire.", wp('Mode des années 2000')),
    (7245, CM, 'Emo', '2002', '2010', True, 1, False, "Mèche sur les yeux, noir et jeans serrés, liés au rock émotionnel.", wp('Emo (culture)')),
    (7246, CM, 'Bohème chic', '2003', '2007', True, 1, False, "Jupes longues, bottes et bijoux ethniques, mêlant hippie et luxe.", wp('Bohème chic')),
    (7247, CM, 'Hipster', '2005', '2015', True, 1, False, "Barbe, chemises à carreaux et objets vintage, dans les quartiers branchés.", wp('Hipster (années 2000)')),
    (7249, CM, 'Normcore', '2013', '2015', True, 1, False, "S'habiller le plus banalement possible, comme une mode.", wp('Normcore')),
    (7250, CM, 'Athleisure', '2013', 'en cours', True, 1, False, "Leggings et baskets de sport portés au quotidien.", wp('Athleisure')),
]


PAYS_CM2 = """
7202 GB|7203 FR|7208 US|7210 GB|7215 US|7220 US|7221 US|7222 FR|7224 FR|7228 GB|7229 GB|7232 GB|7233 GB|7234 US|7243 JP|7245 US|7246 GB|7247 US|7249 US|7250 US
"""
