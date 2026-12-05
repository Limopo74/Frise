# Astronomie (rubrique 12 du tableau des 100 catégories) : observations et découvertes, en points.
# Les astronomes ont leur barre de vie dans Savantes et savants et Physiciens ; les fusées et sondes sont dans Conquête spatiale.
# Sources : Wikipédia en français. Numéros 9401 et suivants.
from urllib.parse import quote

AS = 'Astronomie'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_AS = [
    (9401, AS, 'Disque céleste de Nebra', '-1600', None, True, 2, False, "Disque de bronze et d'or trouvé en Allemagne : la plus ancienne représentation concrète du ciel connue.", wp('Disque céleste de Nebra')),
    (9402, AS, 'Les Babyloniens prévoient les éclipses', '-700', None, True, 2, False, "Leurs tablettes notent les cycles de la Lune et permettent d'annoncer les éclipses.", wp('Astronomie babylonienne')),
    (9403, AS, "L'éclipse de Thalès", '-585-05-28', None, False, 1, False, "Une éclipse de Soleil interrompt une bataille entre Lydiens et Mèdes ; Thalès l'aurait prédite.", wp('Éclipse de Thalès')),
    (9404, AS, 'Aristarque : le Soleil au centre', '-270', None, True, 2, False, "Aristarque de Samos propose déjà que la Terre tourne autour du Soleil ; on ne le suit pas.", wp('Aristarque de Samos')),
    (9405, AS, 'Hipparque et le catalogue des étoiles', '-130', None, True, 1, False, "Il classe les étoiles par éclat et découvre le lent glissement des saisons, la précession.", wp('Hipparque (astronome)')),
    (9406, AS, "L'Almageste de Ptolémée", '150', None, True, 2, False, "La Terre au centre et les planètes sur des cercles : le modèle qui règne pendant 1 400 ans.", wp('Almageste')),
    (9407, AS, 'Supernova de 1054', '1054-07-04', None, False, 2, False, "Les astronomes chinois voient une étoile visible en plein jour ; ses restes forment la nébuleuse du Crabe.", wp('SN 1054')),
    (9408, AS, 'La comète de Halley sur la tapisserie de Bayeux', '1066', None, False, 1, False, "Son passage, brodé sur la tapisserie, est vu comme un présage avant la bataille d'Hastings.", wp('Comète de Halley')),
    (9409, AS, 'Observatoire de Maragha', '1259', None, False, 1, False, "Grand observatoire de Perse où travaille Nasir al-Din al-Tusi.", wp('Observatoire de Maragha')),
    (9410, AS, "Observatoire d'Ulugh Beg", '1420', None, True, 1, False, "À Samarcande, le prince astronome mesure la durée de l'année avec une grande précision.", wp("Observatoire d'Ulugh Beg")),
    (9411, AS, 'Copernic publie le système héliocentrique', '1543', None, False, 4, False, "De revolutionibus paraît l'année de sa mort : le Soleil est au centre.", wp('De revolutionibus orbium coelestium')),
    (9412, AS, 'Supernova de Tycho', '1572-11-11', None, False, 1, False, "Une étoile nouvelle prouve que le ciel n'est pas immuable.", wp('SN 1572')),
    (9413, AS, 'Lois de Kepler', '1609', None, False, 3, False, "Dans Astronomia nova, les planètes tournent en ellipses, plus vite près du Soleil.", wp('Lois de Kepler')),
    (9414, AS, 'Galilée découvre les lunes de Jupiter', '1610-01-07', None, False, 4, False, "Avec sa lunette, il voit quatre satellites tourner autour de Jupiter : tout ne tourne pas autour de la Terre.", wp('Satellites galiléens')),
    (9415, AS, 'Huygens découvre Titan', '1655-03-25', None, False, 1, False, "Il trouve la plus grosse lune de Saturne et comprend que la planète porte un anneau.", wp('Titan (lune)')),
    (9416, AS, 'Fondation de l\'Observatoire de Paris', '1667', None, False, 2, False, "Voulu par Colbert, le plus ancien observatoire encore en activité sur son site d'origine.", wp('Observatoire de Paris')),
    (9417, AS, 'Fondation de l\'Observatoire de Greenwich', '1675', None, False, 2, False, "Créé pour aider les marins à trouver la longitude ; son méridien deviendra la référence mondiale.", wp('Observatoire royal de Greenwich')),
    (9418, AS, 'Vitesse de la lumière', '1676', None, False, 2, False, "Ole Rømer, à Paris, observe les retards des lunes de Jupiter : la lumière ne voyage pas instantanément.", wp('Ole Christensen Rømer')),
    (9419, AS, 'Newton et la gravitation universelle', '1687-07-05', None, False, 4, False, "Dans les Principia, la même force fait tomber la pomme et tourner la Lune.", wp('Philosophiæ naturalis principia mathematica')),
    (9420, AS, 'Jantar Mantar de Jaipur', '1734', None, False, 1, False, "Observatoire de pierre aux instruments géants du maharaja Jai Singh II, en Inde.", wp('Jantar Mantar (Jaipur)')),
    (9421, AS, 'Retour de la comète de Halley', '1759', None, False, 2, False, "Elle revient comme Halley l'avait calculé, dix-sept ans après sa mort : la gravitation de Newton est confirmée.", wp('Comète de Halley')),
    (9422, AS, 'Catalogue de Messier', '1774', None, False, 1, False, "Charles Messier recense les objets flous du ciel pour ne pas les confondre avec des comètes.", wp('Catalogue de Messier')),
    (9423, AS, "Découverte d'Uranus", '1781-03-13', None, False, 2, False, "William Herschel trouve la première planète inconnue des Anciens.", wp('Uranus (planète)')),
    (9424, AS, 'Découverte de Cérès', '1801-01-01', None, False, 1, False, "Giuseppe Piazzi découvre le premier astéroïde, entre Mars et Jupiter.", wp('(1) Cérès')),
    (9425, AS, "Chute de météorites à L'Aigle", '1803-04-26', None, False, 1, False, "Des milliers de pierres tombent en Normandie ; Jean-Baptiste Biot prouve qu'elles viennent du ciel.", wp("Météorite de L'Aigle")),
    (9426, AS, 'Première distance d\'une étoile', '1838', None, False, 2, False, "Friedrich Bessel mesure la distance de 61 Cygni : environ dix années-lumière.", wp('Parallaxe')),
    (9427, AS, 'Découverte de Neptune', '1846-09-23', None, False, 3, False, "Le Verrier calcule sa position sur le papier ; Galle la voit le soir même où il reçoit la lettre.", wp('Neptune (planète)')),
    (9428, AS, "Première photographie d'une étoile", '1850-07-17', None, False, 1, False, "Un daguerréotype de Véga, pris à l'observatoire de Harvard.", wp('Astrophotographie')),
    (9429, AS, "Découverte de l'hélium dans le Soleil", '1868-08-18', None, False, 2, False, "Pendant une éclipse en Inde, Janssen voit une raie inconnue ; l'élément ne sera trouvé sur Terre qu'en 1895.", wp('Hélium')),
    (9430, AS, 'Explosion de la Toungouska', '1908-06-30', None, False, 2, False, "Un objet venu de l'espace explose au-dessus de la Sibérie et abat 80 millions d'arbres.", wp('Événement de la Toungouska')),
    (9431, AS, 'Henrietta Leavitt et les céphéides', '1912', None, False, 2, False, "Elle découvre des étoiles qui servent à mesurer les distances dans l'Univers.", wp('Henrietta Swan Leavitt')),
    (9432, AS, "L'éclipse d'Eddington", '1919-05-29', None, False, 2, False, "La lumière des étoiles est déviée par le Soleil, comme le prévoit Einstein : il devient célèbre.", wp("Expérience d'Eddington")),
    (9433, AS, 'Hubble : d\'autres galaxies', '1924', None, False, 3, False, "Il montre que la nébuleuse d'Andromède est une galaxie lointaine : la Voie lactée n'est pas tout l'Univers.", wp('Galaxie d\'Andromède')),
    (9434, AS, 'Cecilia Payne : de quoi sont faites les étoiles', '1925', None, False, 1, False, "Sa thèse montre qu'elles sont surtout faites d'hydrogène et d'hélium ; on ne la croit pas d'abord.", wp('Cecilia Payne-Gaposchkin')),
    (9435, AS, "Lemaître : l'Univers en expansion", '1927', None, False, 3, False, "Le prêtre et physicien belge propose que l'Univers grandit, puis qu'il est né d'un « atome primitif ».", wp('Georges Lemaître')),
    (9436, AS, 'Découverte de Pluton', '1930-02-18', None, False, 2, False, "Clyde Tombaugh, 24 ans, la trouve en comparant des photos du ciel.", wp('Pluton (planète naine)')),
    (9437, AS, 'Naissance de la radioastronomie', '1933', None, False, 1, False, "Karl Jansky capte des ondes radio venues du centre de la Voie lactée.", wp('Radioastronomie')),
    (9438, AS, 'Le mot « Big Bang »', '1949-03-28', None, False, 1, False, "Fred Hoyle l'invente à la radio de la BBC pour se moquer d'une théorie qu'il rejette.", wp('Big Bang')),
    (9439, AS, 'Le fond diffus cosmologique', '1965', None, False, 3, False, "Penzias et Wilson captent un bruit radio venu de partout : la lumière restée du Big Bang.", wp('Fond diffus cosmologique')),
    (9440, AS, 'Découverte des pulsars', '1967-11-28', None, False, 2, False, "L'étudiante Jocelyn Bell repère un signal régulier : une étoile morte qui tourne sur elle-même.", wp('Pulsar')),
    (9441, AS, 'Cygnus X-1, premier trou noir identifié', '1971', None, False, 2, False, "Une source de rayons X qui ne peut être qu'un trou noir.", wp('Cygnus X-1')),
    (9442, AS, 'Vera Rubin et la matière noire', '1980', None, False, 2, False, "Ses mesures de la rotation des galaxies montrent qu'il manque une masse invisible.", wp('Vera Rubin')),
    (9443, AS, 'Comète Shoemaker-Levy 9 sur Jupiter', '1994-07-16', None, False, 1, False, "Pour la première fois, on voit une comète percuter une planète.", wp('Shoemaker-Levy 9')),
    (9444, AS, 'Première exoplanète', '1995-10-06', None, False, 3, False, "Michel Mayor et Didier Queloz découvrent une planète autour d'une autre étoile ; prix Nobel 2019.", wp('51 Pegasi b')),
    (9445, AS, "L'énergie noire", '1998', None, False, 2, False, "L'expansion de l'Univers s'accélère, poussée par une énergie encore mystérieuse.", wp('Énergie noire')),
    (9446, AS, 'Pluton devient planète naine', '2006-08-24', None, False, 2, False, "L'Union astronomique internationale, réunie à Prague, ne compte plus que huit planètes.", wp('Planète naine')),
    (9447, AS, 'Météore de Tcheliabinsk', '2013-02-15', None, False, 1, False, "Un astéroïde explose au-dessus de l'Oural ; l'onde de choc blesse plus de 1 000 personnes.", wp('Superbolide de Tcheliabinsk')),
    (9448, AS, 'Premières ondes gravitationnelles', '2015-09-14', None, False, 3, False, "Les détecteurs LIGO captent la fusion de deux trous noirs, comme Einstein l'avait prévu un siècle plus tôt.", wp('Onde gravitationnelle')),
    (9449, AS, "Première image d'un trou noir", '2019-04-10', None, False, 3, False, "Huit radiotélescopes reliés montrent l'ombre du trou noir de la galaxie M87.", wp('Event Horizon Telescope')),
    (9450, AS, "Éclipse totale du 11 août 1999", '1999-08-11', None, False, 1, False, "La dernière éclipse totale de Soleil visible en France métropolitaine au XXe siècle.", wp('Éclipse solaire du 11 août 1999')),
]

NOUVELLES_FAMILLES_AS = {AS: 'sci'}

PAYS_AS = """
9401 DE|9402 IQ|9403 TR|9404 GR|9405 GR|9406 EG|9407 CN|9408 FR,GB|9409 IR|9410 UZ|9411 PL|9412 DK|9413 DE|9414 IT
9415 NL|9416 FR|9417 GB|9418 FR,DK|9419 GB|9420 IN|9421 GB|9422 FR|9423 GB|9424 IT|9425 FR|9426 DE|9427 FR,DE|9428 US
9429 FR,IN|9430 RU|9431 US|9432 GB|9433 US|9434 US|9435 BE|9436 US|9437 US|9438 GB|9439 US|9440 GB|9441 US|9442 US
9443 US|9444 CH|9445 US|9446 CZ|9447 RU|9448 US|9450 FR
"""
