# Énergie (rubrique 26 du tableau des 100 catégories) : moulins, charbon, pétrole, électricité, nucléaire, renouvelables.
# L'ampoule est dans Inventions, Fukushima dans Catastrophes naturelles, les chocs pétroliers dans Grandes crises économiques.
# Sources : Wikipédia en français. Numéros 19401 et suivants.
from urllib.parse import quote

EN = 'Énergie'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_EN = [
    (19401, EN, 'Le moulin à eau', '-250', None, True, 2, False, "Les Grecs font tourner des meules avec la force d'un courant : la première énergie non musculaire.", wp('Moulin à eau')),
    (19402, EN, 'Les moulins à vent de Perse', '900', None, True, 1, False, "Dans le Sistan, des ailes tournant à l'horizontale moulent le grain.", wp('Moulin à vent')),
    (19403, EN, 'Les moulins à vent en Europe', '1180', None, True, 2, False, "Ils apparaissent en Angleterre et dans le nord de la France, puis couvrent les campagnes.", wp('Moulin à vent')),
    (19404, EN, 'Londres interdit le charbon', '1306', None, False, 1, False, "Le roi Édouard Ier interdit de brûler du charbon de mer à cause de la fumée : première loi contre la pollution de l'air.", wp('Pollution de l\'air à Londres')),
    (19405, EN, 'La machine de Newcomen', '1712', None, False, 2, False, "Première machine à vapeur utile, pour pomper l'eau des mines de charbon anglaises.", wp('Machine de Newcomen')),
    (19406, EN, 'La machine à vapeur de Watt', '1769-01-05', None, False, 4, False, "James Watt brevète un condenseur séparé qui économise le charbon : moteur de la révolution industrielle.", wp('Machine à vapeur')),
    (19407, EN, 'La pile de Volta', '1800-03-20', None, False, 3, False, "Alessandro Volta empile des disques de métal : premier courant électrique continu.", wp('Pile voltaïque')),
    (19408, EN, "L'éclairage au gaz", '1807', None, False, 2, False, "Des becs de gaz illuminent Pall Mall à Londres ; les villes s'éclairent la nuit.", wp('Éclairage au gaz')),
    (19409, EN, "L'induction électromagnétique", '1831-08-29', None, False, 3, False, "Michael Faraday produit du courant en bougeant un aimant : principe de toutes les centrales.", wp('Induction électromagnétique')),
    (19410, EN, "L'effet photovoltaïque", '1839', None, False, 2, False, "Edmond Becquerel, 19 ans, découvre que la lumière peut produire un courant.", wp('Effet photovoltaïque')),
    (19411, EN, 'Premier puits de pétrole à Bakou', '1846', None, False, 1, False, "Sur les bords de la Caspienne, on fore le pétrole pour la première fois.", wp('Pétrole à Bakou')),
    (19412, EN, 'La lampe à pétrole et la première raffinerie', '1856', None, False, 1, False, "En Pologne, Ignacy Łukasiewicz distille le pétrole pour éclairer les maisons.", wp('Ignacy Łukasiewicz')),
    (19413, EN, 'Le puits de Drake', '1859-08-27', None, False, 3, False, "En Pennsylvanie, Edwin Drake fait jaillir le pétrole : début de l'industrie pétrolière.", wp('Edwin Drake')),
    (19414, EN, 'La dynamo de Gramme', '1871', None, False, 2, False, "Zénobe Gramme construit la première génératrice électrique industrielle.", wp('Zénobe Gramme')),
    (19415, EN, "L'avenue de l'Opéra éclairée", '1878', None, False, 1, False, "Les bougies électriques de Iablotchkov font briller Paris.", wp('Bougie Jablochkoff')),
    (19416, EN, "Exposition internationale d'électricité", '1881-08-10', None, False, 1, False, "À Paris, le public découvre l'ampoule d'Edison, le téléphone et le tramway électrique.", wp("Exposition internationale d'électricité de 1881")),
    (19417, EN, 'Centrale de Pearl Street', '1882-09-04', None, False, 2, False, "Edison alimente un quartier de New York : première centrale électrique commerciale.", wp('Pearl Street Station')),
    (19418, EN, "L'éolienne de Brush", '1888', None, False, 1, False, "Aux États-Unis, une éolienne géante produit de l'électricité pour une maison.", wp('Éolienne')),
    (19419, EN, 'La centrale du Niagara', '1895-08-26', None, False, 2, False, "Le courant alternatif de Tesla et Westinghouse l'emporte sur le continu d'Edison.", wp('Guerre des courants')),
    (19420, EN, 'Le geyser de Spindletop', '1901-01-10', None, False, 2, False, "Au Texas, un puits jaillissant lance l'ère du pétrole bon marché.", wp('Spindletop')),
    (19421, EN, 'Catastrophe de Courrières', '1906-03-10', None, False, 2, False, "Un coup de grisou tue 1 099 mineurs : la pire catastrophe minière d'Europe.", wp('Catastrophe de Courrières')),
    (19422, EN, 'Le pétrole en Perse', '1908-05-26', None, False, 1, False, "À Masjed Soleyman, les Britanniques trouvent le premier grand gisement du Moyen-Orient.", wp('Anglo-Persian Oil Company')),
    (19423, EN, 'La Royal Navy passe au pétrole', '1912', None, False, 1, False, "Churchill fait abandonner le charbon pour le mazout : le pétrole devient stratégique.", wp('Royal Navy')),
    (19424, EN, 'Premier réacteur nucléaire', '1942-12-02', None, False, 3, False, "Sous un stade de Chicago, Enrico Fermi déclenche la première réaction en chaîne contrôlée.", wp('Chicago Pile-1')),
    (19425, EN, "Création d'EDF", '1946-04-08', None, False, 2, False, "L'électricité et le gaz sont nationalisés en France.", wp('Électricité de France')),
    (19426, EN, 'Première électricité nucléaire', '1951-12-20', None, False, 1, False, "Un réacteur expérimental de l'Idaho allume quatre ampoules.", wp('EBR-I')),
    (19427, EN, 'Panneau solaire de Bell', '1954-04-25', None, False, 2, False, "Premier panneau solaire au silicium utilisable, présenté aux États-Unis.", wp('Cellule photovoltaïque')),
    (19428, EN, "Centrale d'Obninsk", '1954-06-27', None, False, 1, False, "En URSS, première centrale nucléaire reliée au réseau.", wp("Centrale nucléaire d'Obninsk")),
    (19429, EN, 'Éolienne de Gedser', '1957', None, False, 1, False, "Au Danemark, ce modèle à trois pales annonce les éoliennes modernes.", wp('Éolienne de Gedser')),
    (19430, EN, "Création de l'OPEP", '1960-09-14', None, False, 2, False, "À Bagdad, cinq pays producteurs s'unissent face aux compagnies pétrolières.", wp("Organisation des pays exportateurs de pétrole")),
    (19431, EN, 'Usine marémotrice de la Rance', '1966-11-26', None, False, 1, False, "Près de Saint-Malo, la première grande centrale qui utilise les marées.", wp('Usine marémotrice de la Rance')),
    (19432, EN, 'Marée noire du Torrey Canyon', '1967-03-18', None, False, 1, False, "Le pétrolier s'échoue en Cornouailles ; le pétrole souille aussi la Bretagne.", wp('Torrey Canyon')),
    (19433, EN, 'Plan Messmer', '1974-03-06', None, False, 2, False, "Après le choc pétrolier, la France décide de construire des dizaines de réacteurs nucléaires.", wp('Plan Messmer')),
    (19434, EN, "Naufrage de l'Amoco Cadiz", '1978-03-16', None, False, 2, False, "Plus de 200 000 tonnes de pétrole sur les côtes bretonnes.", wp('Amoco Cadiz')),
    (19435, EN, 'Accident de Three Mile Island', '1979-03-28', None, False, 2, False, "Fusion partielle d'un réacteur en Pennsylvanie, sans victime directe.", wp('Accident nucléaire de Three Mile Island')),
    (19436, EN, 'Catastrophe de Tchernobyl', '1986-04-26', None, False, 4, False, "Un réacteur explose en Ukraine soviétique ; un nuage radioactif traverse l'Europe.", wp('Catastrophe nucléaire de Tchernobyl')),
    (19437, EN, "L'Italie sort du nucléaire", '1987-11-08', None, False, 1, False, "Après Tchernobyl, un référendum fait fermer les centrales italiennes.", wp('Énergie nucléaire en Italie')),
    (19438, EN, 'Marée noire de l\'Exxon Valdez', '1989-03-24', None, False, 2, False, "En Alaska, le pétrolier souille 2 000 km de côtes sauvages.", wp('Exxon Valdez')),
    (19439, EN, 'Premier parc éolien en mer', '1991', None, False, 1, False, "Onze éoliennes à Vindeby, au Danemark.", wp('Éolienne en mer')),
    (19440, EN, 'La batterie lithium-ion', '1991', None, False, 2, False, "Sony commercialise cette batterie, qui alimentera téléphones et voitures électriques.", wp('Accumulateur lithium-ion')),
    (19441, EN, "Naufrage de l'Erika", '1999-12-12', None, False, 1, False, "Le pétrolier se brise au large de la Bretagne ; la justice reconnaîtra le préjudice écologique.", wp('Erika (pétrolier)')),
    (19442, EN, 'Fin du charbon en France', '2004-04-23', None, False, 2, False, "Le puits de La Houve, en Moselle, remonte la dernière gaillette.", wp('Bassin houiller lorrain')),
    (19443, EN, 'ITER', '2007-10-24', None, False, 1, False, "35 pays s'unissent à Cadarache pour construire un réacteur expérimental à fusion.", wp('ITER')),
    (19444, EN, 'Le boom du gaz de schiste', '2008', None, True, 1, False, "La fracturation hydraulique fait des États-Unis le premier producteur de pétrole et de gaz.", wp('Gaz de schiste')),
    (19445, EN, 'Marée noire de Deepwater Horizon', '2010-04-20', None, False, 2, False, "Une plateforme explose dans le golfe du Mexique : 11 morts et la pire marée noire américaine.", wp('Explosion de Deepwater Horizon')),
    (19446, EN, 'Fermeture de Fessenheim', '2020-06-29', None, False, 1, False, "La doyenne des centrales nucléaires françaises arrête son second réacteur.", wp('Centrale nucléaire de Fessenheim')),
    (19447, EN, 'Sabotage des gazoducs Nord Stream', '2022-09-26', None, False, 1, False, "Des explosions sous la mer Baltique détruisent les tuyaux du gaz russe vers l'Allemagne.", wp('Sabotage des gazoducs Nord Stream')),
    (19448, EN, 'Fusion nucléaire : ignition', '2022-12-05', None, False, 2, False, "Aux États-Unis, une réaction de fusion produit pour la première fois plus d'énergie que les lasers n'en apportent.", wp('National Ignition Facility')),
    (19449, EN, "L'Allemagne sort du nucléaire", '2023-04-15', None, False, 1, False, "Les trois derniers réacteurs allemands sont arrêtés.", wp('Sortie du nucléaire en Allemagne')),
    (19450, EN, 'COP28 : sortir des énergies fossiles', '2023-12-13', None, False, 1, False, "À Dubaï, les pays appellent pour la première fois à s'éloigner du pétrole, du gaz et du charbon.", wp('Conférence de Dubaï de 2023 sur les changements climatiques')),
]

NOUVELLES_FAMILLES_EN = {EN: 'tec'}

PAYS_EN = """
19401 GR|19402 IR|19403 GB,FR|19404 GB|19405 GB|19406 GB|19407 IT|19408 GB|19409 GB|19410 FR|19411 AZ|19412 PL|19413 US
19414 BE|19415 FR|19416 FR|19417 US|19418 US|19419 US|19420 US|19421 FR|19422 IR|19423 GB|19424 US|19425 FR|19426 US
19427 US|19428 RU|19429 DK|19430 IQ|19431 FR|19432 GB|19433 FR|19434 FR|19435 US|19436 UA|19437 IT|19438 US|19439 DK
19440 JP|19441 FR|19442 FR|19443 FR|19444 US|19445 US|19446 FR|19447 DK|19448 US|19449 DE|19450 AE
"""
