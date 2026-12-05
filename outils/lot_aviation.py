# Aviation (rubrique 24 du tableau des 100 catégories) : ballons, pionniers, records, institutions et accidents, en points.
# Les avions eux-mêmes (Wright, Blériot, Lindbergh, Concorde…) sont dans Avions civils et Avions militaires.
# Sources : Wikipédia en français. Numéros 19301 et suivants.
from urllib.parse import quote

AV = 'Aviation'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_AV = [
    (19301, AV, 'Le vol plané d\'Abbas ibn Firnas', '875', None, True, 1, False, "À Cordoue, ce savant se lance d'une hauteur avec des ailes ; il plane, mais se blesse à l'atterrissage.", wp('Abbas ibn Firnas')),
    (19302, AV, 'Les machines volantes de Léonard de Vinci', '1490', None, True, 2, False, "Il dessine des ailes battantes, un parachute et une vis aérienne, ancêtre de l'hélicoptère.", wp('Léonard de Vinci')),
    (19303, AV, 'Première montgolfière', '1783-06-04', None, False, 3, False, "À Annonay, les frères Montgolfier font monter un ballon d'air chaud devant la foule.", wp('Montgolfière')),
    (19304, AV, 'Premier vol humain', '1783-11-21', None, False, 3, False, "Pilâtre de Rozier et le marquis d'Arlandes survolent Paris en montgolfière pendant 25 minutes.", wp('Jean-François Pilâtre de Rozier')),
    (19305, AV, "Le ballon à hydrogène de Charles", '1783-12-01', None, False, 1, False, "Le physicien Jacques Charles s'élève des Tuileries devant 400 000 spectateurs.", wp('Jacques Charles')),
    (19306, AV, 'La Manche en ballon', '1785-01-07', None, False, 1, False, "Jean-Pierre Blanchard traverse de Douvres à Calais, en jetant tout par-dessus bord pour ne pas tomber.", wp('Jean-Pierre Blanchard')),
    (19307, AV, 'Premier saut en parachute', '1797-10-22', None, False, 2, False, "André-Jacques Garnerin saute d'un ballon au-dessus du parc Monceau.", wp('André-Jacques Garnerin')),
    (19308, AV, 'Le dirigeable de Giffard', '1852-09-24', None, False, 1, False, "Premier ballon dirigé par un moteur, à vapeur, de Paris à Trappes.", wp('Henri Giffard')),
    (19309, AV, 'Le planeur de Cayley', '1853', None, True, 1, False, "Le cocher de George Cayley traverse une vallée en planeur ; Cayley a posé les principes de l'aile.", wp('George Cayley')),
    (19310, AV, 'Les planeurs de Lilienthal', '1891', None, False, 2, False, "Otto Lilienthal fait plus de 2 000 vols planés ; il meurt dans une chute en 1896.", wp('Otto Lilienthal')),
    (19311, AV, 'Premier Zeppelin', '1900-07-02', None, False, 2, False, "Le LZ 1 du comte von Zeppelin vole au-dessus du lac de Constance.", wp('Zeppelin')),
    (19312, AV, 'Premier vol en hélicoptère', '1907-11-13', None, False, 2, False, "Paul Cornu s'élève de quelques dizaines de centimètres pendant 20 secondes, près de Lisieux.", wp('Paul Cornu')),
    (19313, AV, 'La Grande Semaine de Reims', '1909-08-22', None, False, 1, False, "Premier grand meeting aérien du monde : records de vitesse et de hauteur devant des foules énormes.", wp("Grande Semaine d'aviation de la Champagne")),
    (19314, AV, "Premier salon de l'aéronautique", '1909-09-25', None, False, 1, False, "Au Grand Palais à Paris ; il deviendra le salon du Bourget.", wp('Salon international de l\'aéronautique et de l\'espace de Paris-Le Bourget')),
    (19315, AV, 'Raymonde de Laroche, première pilote brevetée', '1910-03-08', None, False, 2, False, "Première femme au monde à obtenir un brevet de pilote.", wp('Raymonde de Laroche')),
    (19316, AV, 'Premier bombardement aérien', '1911-11-01', None, False, 1, False, "Pendant la guerre italo-turque, un pilote italien lance des grenades à la main sur des troupes en Libye.", wp('Giulio Gavotti')),
    (19317, AV, 'Roland Garros traverse la Méditerranée', '1913-09-23', None, False, 2, False, "De Fréjus à Bizerte en près de huit heures, sans escale.", wp('Roland Garros (aviateur)')),
    (19318, AV, "Alcock et Brown traversent l'Atlantique", '1919-06-14', None, False, 2, False, "Première traversée sans escale, de Terre-Neuve à l'Irlande, huit ans avant Lindbergh en solitaire.", wp('John Alcock et Arthur Whitten Brown')),
    (19319, AV, 'Bessie Coleman, pilote', '1921-06-15', None, False, 1, False, "Refusée aux États-Unis, l'Afro-Américaine passe son brevet en France : première pilote noire.", wp('Bessie Coleman')),
    (19320, AV, "Disparition de L'Oiseau blanc", '1927-05-08', None, False, 2, False, "Nungesser et Coli partent du Bourget pour New York et disparaissent, deux semaines avant Lindbergh.", wp("L'Oiseau blanc")),
    (19321, AV, 'Première traversée du Pacifique', '1928-06-09', None, False, 1, False, "Charles Kingsford Smith relie la Californie à l'Australie, avec deux escales.", wp('Charles Kingsford Smith')),
    (19322, AV, "Catastrophe du Hindenburg", '1937-05-06', None, False, 3, False, "Le dirigeable géant prend feu en arrivant près de New York : fin des dirigeables de voyageurs.", wp('Catastrophe du Hindenburg')),
    (19323, AV, 'Premier avion à réaction', '1939-08-27', None, False, 2, False, "Le Heinkel He 178 vole en Allemagne, quelques jours avant la guerre.", wp('Heinkel He 178')),
    (19324, AV, "L'hélicoptère de Sikorsky", '1939-09-14', None, False, 2, False, "Le VS-300 d'Igor Sikorsky fixe la forme des hélicoptères modernes, avec un petit rotor à l'arrière.", wp('Vought-Sikorsky VS-300')),
    (19325, AV, 'Convention de Chicago', '1944-12-07', None, False, 1, False, "52 pays fixent les règles de l'aviation civile internationale et créent l'OACI.", wp("Convention relative à l'aviation civile internationale")),
    (19326, AV, 'Une femme passe le mur du son', '1953-05-18', None, False, 1, False, "L'Américaine Jacqueline Cochran est la première ; la Française Jacqueline Auriol suit quelques mois plus tard.", wp('Jacqueline Cochran')),
    (19327, AV, "Ouverture de l'aéroport Charles-de-Gaulle", '1974-03-08', None, False, 1, False, "À Roissy, son terminal rond aux tubes de verre devient le grand aéroport de Paris.", wp('Aéroport de Paris-Charles-de-Gaulle')),
    (19328, AV, 'Catastrophe de Tenerife', '1977-03-27', None, False, 2, False, "Deux Boeing 747 se percutent sur une piste dans le brouillard : 583 morts, le pire accident de l'aviation.", wp('Catastrophe de Tenerife')),
    (19329, AV, 'Déréglementation du transport aérien', '1978-10-24', None, False, 1, False, "Les États-Unis libèrent les prix et les lignes : début des compagnies à bas coût.", wp('Airline Deregulation Act')),
    (19330, AV, 'Tour du monde sans escale', '1986-12-23', None, False, 1, False, "L'avion Voyager boucle le tour de la Terre en neuf jours sans se poser ni se ravitailler.", wp('Rutan Voyager')),
    (19331, AV, 'Attentat de Lockerbie', '1988-12-21', None, False, 2, False, "Une bombe détruit un Boeing 747 au-dessus de l'Écosse : 270 morts.", wp('Attentat de Lockerbie')),
    (19332, AV, 'Tour du monde en ballon', '1999-03-21', None, False, 1, False, "Bertrand Piccard et Brian Jones réussissent le premier tour du monde en ballon sans escale.", wp('Breitling Orbiter 3')),
    (19333, AV, 'Vol Rio–Paris AF447', '2009-06-01', None, False, 2, False, "L'Airbus d'Air France s'abîme dans l'Atlantique : 228 morts.", wp("Vol Air France 447")),
    (19334, AV, 'Disparition du vol MH370', '2014-03-08', None, False, 2, False, "Un Boeing de Malaysia Airlines disparaît avec 239 personnes ; l'épave n'a jamais été trouvée.", wp('Vol Malaysia Airlines 370')),
    (19335, AV, 'Le Boeing 737 MAX cloué au sol', '2019-03-13', None, False, 1, False, "Après deux accidents dus à un logiciel, 346 morts, l'avion est interdit de vol dans le monde pendant près de deux ans.", wp('Boeing 737 MAX')),
]

NOUVELLES_FAMILLES_AV = {AV: 'tec'}

PAYS_AV = """
19301 ES|19302 IT|19303 FR|19304 FR|19305 FR|19306 FR,GB|19307 FR|19308 FR|19309 GB|19310 DE|19311 DE|19312 FR|19313 FR
19314 FR|19315 FR|19316 IT|19317 FR|19318 GB|19319 US,FR|19320 FR|19321 AU|19322 US,DE|19323 DE|19324 US|19325 US
19326 US|19327 FR|19328 ES|19329 US|19330 US|19331 GB|19332 CH|19333 FR|19334 MY|19335 US
"""
