# Courants d'architecture (lot 40)
CAR = "Courants d'architecture"

NOUVELLES_FAMILLES_CAR = {CAR: 'art'}

LOT_CAR = [
    (5501, CAR, "L'architecture de l'Égypte pharaonique", '-2700', '-30', True, 2, False, 'Pyramides et temples de pierre, des premières dynasties à Cléopâtre.', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20de%20l%27%C3%89gypte%20antique'),
    (5502, CAR, "L'architecture grecque classique", '-600', '-100', True, 3, False, 'Temples à colonnes et les trois ordres : dorique, ionique, corinthien.', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20grecque%20antique'),
    (5503, CAR, "L'architecture romaine", '-200', '400', True, 3, False, 'Arc, voûte, coupole et béton : aqueducs, thermes, Panthéon.', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20romaine'),
    (5504, CAR, "L'architecture byzantine", '500', '1453', True, 2, False, "Coupoles sur plan centré et mosaïques d'or, autour de Sainte-Sophie.", 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20byzantine'),
    (5505, CAR, "L'architecture islamique classique", '700', '1500', True, 2, False, 'Mosquées à cour, arcs outrepassés, décors géométriques, de Cordoue à Samarcande.', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20islamique'),
    (5506, CAR, "L'art roman", '1000', '1150', True, 2, False, 'Églises aux murs épais et voûtes en berceau, sur les routes de pèlerinage.', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20romane'),
    (5507, CAR, 'Le gothique', '1140', '1500', True, 3, False, "Croisées d'ogives, arcs-boutants et vitraux, depuis la basilique de Saint-Denis.", 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20gothique'),
    (5508, CAR, "L'architecture de la Renaissance", '1420', '1600', True, 3, False, 'Proportions antiques retrouvées : la coupole de Brunelleschi à Florence, Saint-Pierre de Rome.', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20de%20la%20Renaissance'),
    (5509, CAR, "L'architecture moghole", '1526', '1700', True, 1, False, 'Synthèse persane et indienne : le Taj Mahal.', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20moghole'),
    (5510, CAR, "L'architecture baroque", '1600', '1750', True, 2, False, 'Façades courbes et effets de théâtre : le Bernin, Borromini.', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20baroque'),
    (5511, CAR, 'Le classicisme français en architecture', '1650', '1750', True, 2, False, 'Ordre et symétrie au service du roi : Versailles, les Invalides.', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20classique'),
    (5512, CAR, 'Le palladianisme', '1715', '1780', True, 1, False, "Villas inspirées de Palladio, en Angleterre et jusqu'aux États-Unis.", 'u:https://fr.wikipedia.org/w/index.php?search=Palladianisme'),
    (5513, CAR, "L'architecture néoclassique", '1750', '1850', True, 2, False, 'Retour aux temples antiques : le Panthéon de Paris, la Madeleine.', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20n%C3%A9oclassique'),
    (5514, CAR, 'Le néogothique', '1830', '1900', True, 1, False, 'Retour au Moyen Âge : le Parlement de Londres, Viollet-le-Duc en France.', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20n%C3%A9o-gothique'),
    (5515, CAR, "L'architecture du fer et du verre", '1850', '1900', True, 2, False, 'Gares, halles et le Crystal Palace de Londres (1851).', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20m%C3%A9tallique'),
    (5516, CAR, 'Les travaux haussmanniens', '1853', '1870', False, 2, False, 'Le préfet Haussmann transforme Paris : grands boulevards et immeubles de pierre.', 'u:https://fr.wikipedia.org/w/index.php?search=Transformations%20de%20Paris%20sous%20le%20Second%20Empire'),
    (5517, CAR, "L'école de Chicago", '1880', '1910', True, 2, False, "Naissance du gratte-ciel à ossature d'acier.", 'u:https://fr.wikipedia.org/w/index.php?search=%C3%89cole%20de%20Chicago%20%28architecture%29'),
    (5518, CAR, "L'Art nouveau", '1890', '1914', True, 3, False, 'Lignes courbes inspirées des plantes : Horta, Guimard, Gaudí.', 'u:https://fr.wikipedia.org/w/index.php?search=Art%20nouveau'),
    (5519, CAR, "L'architecture organique", '1900', '1960', True, 1, False, 'Frank Lloyd Wright fond les maisons dans le paysage.', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20organique'),
    (5520, CAR, 'Le Bauhaus', '1919', '1933', False, 3, False, 'École allemande qui unit art, artisanat et industrie, fermée sous la pression nazie.', 'u:https://fr.wikipedia.org/w/index.php?search=Bauhaus'),
    (5521, CAR, 'Le constructivisme', '1920', '1932', True, 1, False, "Architecture d'avant-garde de la jeune Union soviétique.", 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20constructiviste'),
    (5522, CAR, "L'Art déco", '1920', '1939', True, 3, False, "Géométrie et luxe ; consacré par l'exposition de Paris en 1925.", 'u:https://fr.wikipedia.org/w/index.php?search=Art%20d%C3%A9co'),
    (5523, CAR, 'Le Mouvement moderne', '1920', '1970', True, 3, False, 'Béton, pilotis, plan libre et fenêtres en bandeau : Le Corbusier, Mies van der Rohe.', 'u:https://fr.wikipedia.org/w/index.php?search=Mouvement%20moderne%20%28architecture%29'),
    (5524, CAR, 'Le brutalisme', '1950', '1975', True, 2, False, "Béton brut laissé visible, depuis l'Unité d'habitation de Marseille.", 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20brutaliste'),
    (5525, CAR, 'Les grands ensembles', '1955', '1975', True, 2, False, 'Barres et tours construites vite pour loger des millions de Français.', 'u:https://fr.wikipedia.org/w/index.php?search=Grand%20ensemble'),
    (5526, CAR, "L'architecture high-tech", '1970', '2000', True, 2, False, "Structure et tuyaux montrés à l'extérieur : le Centre Pompidou (1977).", 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20high-tech'),
    (5527, CAR, 'Le postmodernisme', '1975', '1990', True, 1, False, "Retour de l'ornement et des citations du passé, avec humour.", 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20postmoderne'),
    (5528, CAR, 'Le déconstructivisme', '1988', '2010', True, 2, False, 'Formes brisées ou fluides : Gehry, Hadid ; le musée Guggenheim de Bilbao (1997).', 'u:https://fr.wikipedia.org/w/index.php?search=D%C3%A9constructivisme'),
    (5529, CAR, "L'architecture durable", '2000', 'en cours', True, 2, False, 'Bâtiments sobres en énergie, matériaux biosourcés, bois.', 'u:https://fr.wikipedia.org/w/index.php?search=Architecture%20durable'),
]

PAYS_CAR = """
5501 EG|5502 GR|5503 IT|5504 TR|5505 ES,SY,IR|5506 FR|5507 FR|5508 IT,FR|5509 IN|5510 IT,DE,AT|5511 FR|5512 GB,US|5513 FR,GB,US|5514 GB,FR|5515 GB,FR|5516 FR|5517 US|5518 BE,FR,ES|5519 US|5520 DE|5521 RU|5522 FR,US|5523 FR,DE,US|5524 FR,GB|5525 FR|5526 FR,GB|5527 US|5528 ES,US,GB
"""
