# Jeux et jouets (rubrique 84 du tableau des 100 catégories, famille Vie quotidienne) : jeux de plateau, jouets, jeux vidéo.
# Deep Blue et AlphaGo sont dans Informatique, Nintendo dans Grandes entreprises. Sources : Wikipédia en français.
# Numéros 20401 et suivants.
from urllib.parse import quote

JE = 'Jeux et jouets'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_JE = [
    (20401, JE, 'Le senet', '-3100', None, True, 2, False, "Jeu de parcours égyptien ; on en a trouvé dans la tombe de Toutânkhamon.", wp('Senet')),
    (20402, JE, "Le jeu royal d'Ur", '-2600', None, True, 2, False, "Plateau incrusté trouvé dans les tombes royales d'Ur ; ses règles ont été retrouvées sur une tablette.", wp("Jeu royal d'Ur")),
    (20403, JE, 'Le jeu de go', '-500', None, True, 2, False, "En Chine, deux joueurs posent des pierres noires et blanches pour encercler des territoires.", wp('Go (jeu)')),
    (20404, JE, 'Le cerf-volant', '-400', None, True, 1, False, "Les Chinois en fabriquent en bois puis en papier, pour jouer, signaler ou mesurer le vent.", wp('Cerf-volant')),
    (20405, JE, 'Le chaturanga', '600', None, True, 3, False, "Né en Inde, ce jeu de guerre deviendra les échecs en passant par la Perse et le monde arabe.", wp('Chaturanga')),
    (20406, JE, 'Les cartes à jouer en Europe', '1377', None, False, 2, False, "Elles apparaissent en Italie et en Suisse, venues du monde musulman ; des villes les interdisent aussitôt.", wp('Carte à jouer')),
    (20407, JE, 'La dame aux échecs', '1475', None, True, 2, False, "En Espagne, la reine devient la pièce la plus puissante : naissance des échecs modernes.", wp('Dame (échecs)')),
    (20408, JE, "Le jeu de l'oie", '1580', None, True, 1, False, "François de Médicis l'offre à Philippe II d'Espagne ; il se répand dans toute l'Europe.", wp("Jeu de l'oie")),
    (20409, JE, 'Le premier puzzle', '1766', None, False, 1, False, "John Spilsbury colle une carte de géographie sur du bois et la découpe pour l'enseigner.", wp('Puzzle')),
    (20410, JE, 'Le kaléidoscope', '1817', None, False, 1, False, "David Brewster brevète ce tube à miroirs ; il en est vendu des centaines de milliers en quelques mois.", wp('Kaléidoscope')),
    (20411, JE, 'Le Kriegsspiel', '1824', None, False, 1, False, "Jeu de guerre sur cartes utilisé par l'armée prussienne, ancêtre des jeux de stratégie.", wp('Kriegsspiel')),
    (20412, JE, 'Le mah-jong', '1870', None, True, 1, False, "Jeu de tuiles né en Chine ; il fera fureur aux États-Unis dans les années 1920.", wp('Mah-jong')),
    (20413, JE, "Premier champion du monde d'échecs", '1886', None, False, 1, False, "Wilhelm Steinitz bat Johannes Zukertort dans le premier championnat officiel.", wp('Wilhelm Steinitz')),
    (20414, JE, 'Le Meccano', '1901', None, False, 2, False, "Frank Hornby brevète des plaques métalliques à boulonner pour construire machines et ponts.", wp('Meccano')),
    (20415, JE, "L'ours en peluche", '1902', None, False, 3, False, "Steiff en Allemagne et Morris Michtom aux États-Unis lancent l'ours ; on l'appelle Teddy en souvenir de Theodore Roosevelt.", wp('Ours en peluche')),
    (20416, JE, 'Les mots croisés', '1913-12-21', None, False, 2, False, "Arthur Wynne publie la première grille dans le New York World.", wp('Mots croisés')),
    (20417, JE, 'Les jouets Fisher-Price', '1930', None, False, 1, False, "Des jouets en bois colorés pour les tout-petits, dans l'État de New York.", wp('Fisher-Price')),
    (20418, JE, 'Le Monopoly', '1935', None, False, 3, False, "Parker Brothers le vend en masse ; il reprend le jeu de Lizzie Magie, qui dénonçait les propriétaires.", wp('Monopoly')),
    (20419, JE, 'Le Scrabble', '1948', None, False, 2, False, "L'architecte Alfred Butts invente le jeu pendant la crise ; il devient un succès sous ce nom.", wp('Scrabble')),
    (20420, JE, 'Le Cluedo', '1949', None, False, 1, False, "Jeu d'enquête anglais : le colonel Moutarde, dans la bibliothèque, avec le chandelier ?", wp('Cluedo')),
    (20421, JE, 'Le Mille Bornes', '1954', None, False, 1, False, "Jeu de cartes français de course automobile, inventé par Edmond Dujardin.", wp('Mille Bornes')),
    (20422, JE, 'Le Frisbee', '1957', None, False, 1, False, "Wham-O lance le disque volant, inspiré des moules à tarte d'une boulangerie.", wp('Disque volant')),
    (20423, JE, 'La brique Lego', '1958-01-28', None, False, 3, False, "Le Danois Godtfred Kirk Christiansen brevète la brique qui s'emboîte grâce à ses tubes.", wp('Lego')),
    (20424, JE, 'Le hula hoop', '1958', None, False, 1, False, "Plus de 25 millions de cerceaux vendus en quatre mois aux États-Unis.", wp('Hula hoop')),
    (20425, JE, 'La poupée Barbie', '1959-03-09', None, False, 3, False, "Ruth Handler la présente à New York : une poupée adulte, à l'opposé des poupons.", wp('Barbie')),
    (20426, JE, 'Spacewar!', '1962', None, False, 1, False, "Des étudiants du MIT programment l'un des premiers jeux vidéo : deux vaisseaux qui s'affrontent.", wp('Spacewar!')),
    (20427, JE, 'Le Uno', '1971', None, False, 1, False, "Un coiffeur de l'Ohio invente ce jeu de cartes après une dispute avec son fils.", wp('Uno (jeu)')),
    (20428, JE, 'Pong', '1972-11-29', None, False, 3, False, "Atari lance ce jeu de tennis de table en borne d'arcade : le jeu vidéo devient populaire.", wp('Pong')),
    (20429, JE, 'Le match Fischer-Spassky', '1972-07-11', None, False, 2, False, "À Reykjavik, en pleine guerre froide, l'Américain bat le Soviétique : le « match du siècle ».", wp('Championnat du monde d\'échecs 1972')),
    (20430, JE, 'Donjons et Dragons', '1974-01', None, False, 2, False, "Premier jeu de rôle : les joueurs incarnent des héros dans un monde imaginaire.", wp('Donjons et Dragons')),
    (20431, JE, 'Les Playmobil', '1974', None, False, 2, False, "Petits personnages de 7,5 cm créés par Hans Beck en Allemagne, pendant la crise du pétrole.", wp('Playmobil')),
    (20432, JE, "L'Atari 2600", '1977', None, False, 2, False, "Console à cartouches qui amène le jeu vidéo à la maison.", wp('Atari 2600')),
    (20433, JE, 'Space Invaders', '1978', None, False, 2, False, "Le jeu de Taito est si populaire au Japon qu'on raconte qu'il a provoqué une pénurie de pièces de 100 yens.", wp('Space Invaders')),
    (20434, JE, 'Pac-Man', '1980-05-22', None, False, 3, False, "Une boule jaune qui mange des pastilles : le personnage de jeu vidéo le plus connu des années 1980.", wp('Pac-Man')),
    (20435, JE, 'Le Rubik\'s Cube', '1980', None, False, 3, False, "Inventé par Ernő Rubik en 1974 à Budapest, il est vendu dans le monde entier à partir de 1980.", wp("Rubik's Cube")),
    (20436, JE, 'Trivial Pursuit', '1981', None, False, 1, False, "Deux journalistes canadiens inventent ce jeu de questions de culture générale.", wp('Trivial Pursuit')),
    (20437, JE, 'Le Jenga', '1983', None, False, 1, False, "Une tour de blocs de bois dont on retire les pièces une à une.", wp('Jenga')),
    (20438, JE, 'Tetris', '1984-06-06', None, False, 3, False, "Alexeï Pajitnov le programme à Moscou ; il fera le tour du monde sur la Game Boy.", wp('Tetris')),
    (20439, JE, 'Super Mario Bros.', '1985-09-13', None, False, 3, False, "Le plombier de Nintendo devient le héros de jeu vidéo le plus célèbre.", wp('Super Mario Bros.')),
    (20440, JE, 'Les Kapla', '1987', None, False, 1, False, "Planchettes de pin toutes identiques, inventées par un Français pour construire sans colle.", wp('Kapla')),
    (20441, JE, 'La Game Boy', '1989-04-21', None, False, 2, False, "La console portable de Nintendo, vendue à près de 120 millions d'exemplaires.", wp('Game Boy')),
    (20442, JE, 'La PlayStation', '1994-12-03', None, False, 2, False, "Sony entre dans le jeu vidéo avec une console à CD et des jeux en 3D.", wp('PlayStation')),
    (20443, JE, 'Les Colons de Catane', '1995', None, False, 1, False, "Jeu de société allemand qui relance la mode des jeux de plateau modernes.", wp('Catan')),
    (20444, JE, 'Pokémon Rouge et Vert', '1996-02-27', None, False, 2, False, "Sur Game Boy, il faut attraper et échanger des créatures ; des cartes, un dessin animé et des films suivent.", wp('Pokémon Rouge et Vert')),
    (20445, JE, 'Le Tamagotchi', '1996-11-23', None, False, 1, False, "Un animal virtuel dans un œuf en plastique, qu'il faut nourrir et soigner.", wp('Tamagotchi')),
    (20446, JE, 'Le sudoku', '2004-11-12', None, False, 1, False, "Le Times de Londres publie des grilles ; la mode gagne tous les journaux du monde.", wp('Sudoku')),
    (20447, JE, 'La Wii', '2006-11-19', None, False, 2, False, "Nintendo fait bouger les joueurs avec une manette qui détecte les gestes.", wp('Wii')),
    (20448, JE, 'Minecraft', '2009-05-17', None, False, 2, False, "Le Suédois Markus Persson crée un monde en cubes à construire : le jeu vidéo le plus vendu.", wp('Minecraft')),
    (20449, JE, 'Pokémon Go', '2016-07-06', None, False, 2, False, "On chasse des Pokémon dans la vraie rue avec son téléphone.", wp('Pokémon Go')),
    (20450, JE, 'Fortnite', '2017-07', None, False, 2, False, "Jeu de survie en ligne gratuit, joué par des centaines de millions de personnes.", wp('Fortnite')),
]

NOUVELLES_FAMILLES_JE = {JE: 'quo'}

PAYS_JE = """
20401 EG|20402 IQ|20403 CN|20404 CN|20405 IN|20406 IT|20407 ES|20408 IT|20409 GB|20410 GB|20411 DE|20412 CN|20413 US
20414 GB|20415 DE,US|20416 US|20417 US|20418 US|20419 US|20420 GB|20421 FR|20422 US|20423 DK|20424 US|20425 US|20426 US
20427 US|20428 US|20429 IS|20430 US|20431 DE|20432 US|20433 JP|20434 JP|20435 HU|20436 CA|20437 GB|20438 RU|20439 JP
20440 FR|20441 JP|20442 JP|20443 DE|20444 JP|20445 JP|20446 GB|20447 JP|20448 SE|20449 US|20450 US
"""
