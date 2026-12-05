# Montres célèbres, Ingénieurs et Inventeurs : 22 fiches de plus (famille Techniques).
# Sources : Wikipédia en français. Numéros 21501 et suivants.
from urllib.parse import quote

MC = 'Montres célèbres'
IG = 'Ingénieurs'
IV = 'Inventeurs'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_MI2 = [
    # Montres célèbres
    (21501, MC, 'Fondation de Patek Philippe', '1839-05-01', None, False, 2, False, "À Genève, deux immigrés polonais, Antoine Norbert de Patek et François Czapek, fondent la maison ; Adrien Philippe rejoint Patek en 1845.", wp('Patek Philippe')),
    (21502, MC, 'Seikosha, ancêtre de Seiko', '1892', None, False, 1, False, "Kintaro Hattori ouvre à Tokyo une fabrique d'horloges murales. La marque Seiko n'apparaît qu'en 1924.", wp('Seiko')),
    (21503, MC, 'La montre à un dollar', '1896', None, False, 1, False, "Ingersoll vend la Yankee un dollar : une montre de poche à la portée d'un ouvrier américain.", wp('Ingersoll Watch Company')),
    (21504, MC, 'Fondation de Rolex', '1905', None, False, 2, False, "Hans Wilsdorf et Alfred Davis fondent à Londres une maison de montres ; le nom Rolex est déposé en 1908, l'entreprise part ensuite à Genève.", wp('Rolex')),
    (21505, MC, 'La montre Mickey', '1933', None, False, 1, False, "Ingersoll la lance à l'exposition de Chicago : l'un des premiers grands produits dérivés d'un dessin animé.", wp('Montre Mickey Mouse')),
    (21506, MC, 'IWC Portugieser', '1939', None, False, 1, False, "Deux marchands portugais demandent une montre-bracelet aussi précise qu'un chronomètre de marine : IWC y loge un mouvement de montre de poche.", wp('IWC Portugieser')),
    (21507, MC, 'Rolex Explorer', '1953', None, False, 1, False, "Lancée l'année de la première ascension de l'Everest, que Rolex met en avant dans sa publicité.", wp('Rolex Explorer')),
    (21508, MC, 'Lange 1', '1994-10-24', None, False, 2, False, "Présentée à Dresde : la montre qui marque la renaissance de l'horlogerie saxonne après la réunification allemande.", wp('A. Lange & Söhne')),
    (21509, MC, 'Richard Mille RM 001', '2001', None, False, 1, False, "Premier modèle de la marque, un tourbillon en série de 17 montres, inspiré de la course automobile.", wp('Richard Mille (entreprise)')),
    (21510, MC, 'Garmin Forerunner', '2003', None, False, 1, False, "Une montre GPS pour la course à pied : distance, vitesse et parcours au poignet.", wp('Garmin Forerunner')),
    (21511, MC, 'La Pebble', '2012-04-11', None, False, 1, False, "Montre connectée financée sur Kickstarter : plus de 10 millions de dollars, un record à l'époque. Pebble ferme en 2016.", wp('Pebble (montre)')),

    # Ingénieurs
    (21512, IG, 'John Loudon McAdam', '1756-09-21', '1836-11-26', False, 2, True, "Écossais : il fait des routes en couches de pierres concassées, bombées pour que l'eau s'écoule. Son nom donne « macadam ».", wp('John Loudon McAdam')),
    (21513, IG, 'Eugène Belgrand', '1810-04-23', '1878-04-08', False, 2, True, "Ingénieur d'Haussmann : il amène l'eau de source à Paris et construit le grand réseau d'égouts.", wp('Eugène Belgrand')),
    (21514, IG, 'Joseph Bazalgette', '1819-03-28', '1891-03-15', False, 2, True, "Après la « Grande Puanteur » de 1858, il construit les égouts de Londres et les quais de la Tamise ; le choléra recule.", wp('Joseph Bazalgette')),
    (21515, IG, 'Vladimir Choukhov', '1853-08-28', '1939-02-02', False, 2, True, "Ingénieur russe : tours en treillis d'acier en forme d'hyperboloïde, dont la tour de radio de Moscou (1922).", wp('Vladimir Choukhov')),
    (21516, IG, 'Robert Maillart', '1872-02-06', '1940-04-05', False, 1, True, "Ingénieur suisse des ponts en béton armé, très fins ; le pont de Salginatobel (1930) est son chef-d'œuvre.", wp('Robert Maillart')),
    (21517, IG, 'Ove Arup', '1895-04-16', '1988-02-05', False, 2, True, "Ingénieur anglo-danois : son bureau rend possible l'Opéra de Sydney et le Centre Pompidou.", wp('Ove Arup')),

    # Inventeurs
    (21518, IV, 'Jacques de Vaucanson', '1709-02-24', '1782-11-21', False, 2, True, "Ses automates, joueur de flûte et canard qui « digère », font courir l'Europe ; il conçoit aussi un métier à tisser automatique.", wp('Jacques de Vaucanson')),
    (21519, IV, 'Samuel Crompton', '1753-12-03', '1827-06-26', False, 1, True, "Inventeur anglais de la mule-jenny (1779), qui file un coton fin et solide. Il n'en tire presque rien.", wp('Samuel Crompton')),
    (21520, IV, 'Joseph Monier', '1823-11-08', '1906-03-13', False, 2, True, "Jardinier français : il brevète des bacs à fleurs en ciment armé de fer, point de départ du béton armé.", wp('Joseph Monier')),
    (21521, IV, 'Charles Cros', '1842-10-01', '1888-08-09', False, 2, True, "Poète et inventeur : en avril 1877, il décrit un appareil pour enregistrer et rejouer les sons, quelques mois avant le phonographe d'Edison, mais ne le construit pas.", wp('Charles Cros')),
    (21522, IV, 'Mary Anderson', '1866-02-19', '1953-06-27', False, 1, True, "Américaine, elle brevète en 1903 un essuie-glace actionné de l'intérieur ; les voitures l'adoptent une fois son brevet expiré.", wp('Mary Anderson (inventrice)')),
]
