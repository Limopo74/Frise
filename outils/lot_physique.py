# Physique (rubrique 13 du tableau des 100 catégories) : grandes découvertes et expériences, en points.
# Les physiciens ont leur barre de vie dans Physiciens ; Volta, Faraday, Hertz, Newton et la gravitation, le laser
# et le paratonnerre sont déjà dans Énergie, Télécommunications, Astronomie et Inventions.
# Sources : Wikipédia en français. Numéros 19901 et suivants.
from urllib.parse import quote

PY = 'Physique'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_PY = [
    (19901, PY, "La poussée d'Archimède", '-250', None, True, 3, False, "Tout corps plongé dans un liquide est poussé vers le haut ; « Eurêka ! » selon la légende.", wp("Poussée d'Archimède")),
    (19902, PY, "Le Traité d'optique d'Alhazen", '1021', None, True, 2, False, "Au Caire, Ibn al-Haytham montre que la lumière entre dans l'œil, et fonde la méthode expérimentale.", wp('Ibn al-Haytham')),
    (19903, PY, 'De Magnete', '1600', None, False, 2, False, "William Gilbert montre que la Terre est un aimant géant.", wp('William Gilbert (physicien)')),
    (19904, PY, 'Galilée et la chute des corps', '1638', None, False, 3, False, "Dans ses Discours, il montre que tous les corps tombent avec la même accélération.", wp('Chute libre (physique)')),
    (19905, PY, "L'expérience du puy de Dôme", '1648-09-19', None, False, 2, False, "À la demande de Pascal, son beau-frère montre que la pression de l'air baisse en altitude.", wp('Expérience du puy de Dôme')),
    (19906, PY, 'Les hémisphères de Magdebourg', '1654', None, True, 1, False, "Deux attelages de chevaux ne peuvent séparer deux demi-sphères vidées d'air.", wp('Hémisphères de Magdebourg')),
    (19907, PY, 'La loi de Boyle', '1662', None, False, 1, False, "Plus on comprime un gaz, plus sa pression augmente.", wp('Loi de Boyle-Mariotte')),
    (19908, PY, 'Newton décompose la lumière', '1672', None, False, 3, False, "Avec un prisme, il montre que la lumière blanche contient toutes les couleurs de l'arc-en-ciel.", wp('Prisme (optique)')),
    (19909, PY, 'Le Traité de la lumière de Huygens', '1690', None, False, 2, False, "La lumière se propage comme une onde.", wp('Christian Huygens')),
    (19910, PY, 'La bouteille de Leyde', '1746', None, False, 2, False, "Premier condensateur : il garde l'électricité et donne des secousses spectaculaires.", wp('Bouteille de Leyde')),
    (19911, PY, 'La loi de Coulomb', '1785', None, False, 2, False, "Charles de Coulomb mesure la force entre deux charges électriques avec une balance de torsion.", wp('Loi de Coulomb')),
    (19912, PY, 'Cavendish pèse la Terre', '1798', None, False, 2, False, "Avec des boules de plomb, il mesure la gravitation et en déduit la masse de la Terre.", wp('Expérience de Cavendish')),
    (19913, PY, 'Les fentes de Young', '1801', None, False, 3, False, "La lumière passée par deux fentes fait des franges : c'est bien une onde.", wp('Expérience de Young')),
    (19914, PY, "L'expérience d'Ørsted", '1820-04-21', None, False, 2, False, "Un courant électrique fait dévier une boussole : électricité et magnétisme sont liés.", wp('Hans Christian Ørsted')),
    (19915, PY, "L'électrodynamique d'Ampère", '1820-09', None, False, 2, False, "Quelques semaines après Ørsted, Ampère établit les lois des courants ; l'unité porte son nom.", wp('André-Marie Ampère')),
    (19916, PY, 'La lentille de Fresnel', '1822', None, False, 1, False, "Augustin Fresnel invente une lentille à échelons qui équipe les phares du monde entier.", wp('Lentille de Fresnel')),
    (19917, PY, 'Les Réflexions de Sadi Carnot', '1824', None, False, 2, False, "En étudiant la machine à vapeur, il fonde la thermodynamique.", wp('Sadi Carnot (physicien)')),
    (19918, PY, "La loi d'Ohm", '1827', None, False, 2, False, "Le courant dépend de la tension et de la résistance.", wp("Loi d'Ohm")),
    (19919, PY, "L'effet Doppler", '1842', None, False, 1, False, "Le son d'une sirène change quand elle s'approche puis s'éloigne ; la lumière aussi.", wp('Effet Doppler')),
    (19920, PY, "L'équivalent mécanique de la chaleur", '1845', None, False, 2, False, "James Joule montre que travail et chaleur sont deux formes d'énergie.", wp('James Prescott Joule')),
    (19921, PY, "Fizeau mesure la vitesse de la lumière", '1849', None, False, 1, False, "Entre Suresnes et Montmartre, avec une roue dentée : environ 315 000 km/s.", wp('Expérience de Fizeau')),
    (19922, PY, 'Le pendule de Foucault', '1851-03-26', None, False, 3, False, "Au Panthéon, un pendule de 67 m montre au public que la Terre tourne.", wp('Pendule de Foucault')),
    (19923, PY, 'Les équations de Maxwell', '1865', None, False, 3, False, "La lumière est une onde électromagnétique : électricité, magnétisme et optique sont unifiés.", wp('Équations de Maxwell')),
    (19924, PY, "L'entropie de Boltzmann", '1877', None, False, 1, False, "Le désordre se calcule en comptant les arrangements possibles des atomes.", wp('Entropie de Boltzmann')),
    (19925, PY, "L'expérience de Michelson et Morley", '1887', None, False, 2, False, "La vitesse de la lumière ne dépend pas du mouvement de la Terre ; Einstein en tirera la relativité.", wp('Expérience de Michelson et Morley')),
    (19926, PY, 'Les rayons X', '1895-11-08', None, False, 3, False, "Wilhelm Röntgen découvre des rayons invisibles qui traversent la matière ; premier prix Nobel de physique en 1901.", wp('Rayon X')),
    (19927, PY, 'La radioactivité', '1896-03-01', None, False, 3, False, "Henri Becquerel voit qu'un sel d'uranium voile une plaque photographique dans le noir.", wp('Radioactivité')),
    (19928, PY, "L'électron", '1897-04-30', None, False, 3, False, "J. J. Thomson annonce la première particule plus petite que l'atome.", wp('Électron')),
    (19929, PY, 'Les quanta de Planck', '1900-12-14', None, False, 4, False, "Max Planck propose que l'énergie s'échange par petits paquets : naissance de la physique quantique.", wp('Constante de Planck')),
    (19930, PY, "L'année miraculeuse d'Einstein", '1905', None, False, 5, False, "Employé au bureau des brevets de Berne, il publie la relativité restreinte, E = mc² et l'explication de l'effet photoélectrique.", wp('Annus mirabilis d\'Einstein')),
    (19931, PY, 'Le noyau atomique', '1911', None, False, 3, False, "Ernest Rutherford montre que l'atome a un petit noyau, entouré de vide.", wp('Expérience de Rutherford')),
    (19932, PY, 'La supraconductivité', '1911-04-08', None, False, 1, False, "Refroidi près du zéro absolu, le mercure conduit l'électricité sans aucune perte.", wp('Supraconductivité')),
    (19933, PY, "L'atome de Bohr", '1913', None, False, 2, False, "Les électrons tournent sur des orbites fixes et sautent de l'une à l'autre.", wp('Modèle de Bohr')),
    (19934, PY, 'La relativité générale', '1915-11-25', None, False, 4, False, "Einstein décrit la gravitation comme une courbure de l'espace-temps.", wp('Relativité générale')),
    (19935, PY, 'Les ondes de matière', '1924', None, False, 2, False, "Louis de Broglie propose dans sa thèse que les particules sont aussi des ondes.", wp('Louis de Broglie')),
    (19936, PY, "Le principe d'incertitude", '1927', None, False, 2, False, "Werner Heisenberg : on ne peut connaître à la fois la position et la vitesse d'une particule.", wp("Principe d'incertitude")),
    (19937, PY, 'Le congrès Solvay de 1927', '1927-10', None, False, 2, False, "À Bruxelles, Einstein, Bohr, Marie Curie et 26 autres débattent de la physique quantique ; la photo est célèbre.", wp('Congrès Solvay')),
    (19938, PY, 'Le neutron', '1932-02', None, False, 2, False, "James Chadwick découvre la particule neutre du noyau.", wp('Neutron')),
    (19939, PY, "L'antimatière", '1932-08', None, False, 2, False, "Carl Anderson découvre le positron, l'électron positif prévu par Dirac.", wp('Positron')),
    (19940, PY, 'La radioactivité artificielle', '1934-01-15', None, False, 2, False, "Irène et Frédéric Joliot-Curie créent des éléments radioactifs ; prix Nobel 1935.", wp('Radioactivité artificielle')),
    (19941, PY, 'La fission nucléaire', '1938-12-17', None, False, 3, False, "Otto Hahn casse un noyau d'uranium ; Lise Meitner explique le phénomène.", wp('Fission nucléaire')),
    (19942, PY, 'Essai Trinity', '1945-07-16', None, False, 3, False, "Première explosion atomique, dans le désert du Nouveau-Mexique.", wp('Trinity (essai nucléaire)')),
    (19943, PY, 'Création du CERN', '1954-09-29', None, False, 2, False, "Laboratoire européen de physique des particules, près de Genève ; le Web y naîtra.", wp('Organisation européenne pour la recherche nucléaire')),
    (19944, PY, 'Les quarks', '1964', None, False, 2, False, "Murray Gell-Mann propose que protons et neutrons sont faits de quarks.", wp('Quark')),
    (19945, PY, 'Les bosons W et Z', '1983-01', None, False, 1, False, "Au CERN, l'équipe de Carlo Rubbia découvre les porteurs de la force faible.", wp('Boson W')),
    (19946, PY, 'Le condensat de Bose-Einstein', '1995-06-05', None, False, 1, False, "Des atomes refroidis à presque rien se comportent comme un seul super-atome.", wp('Condensat de Bose-Einstein')),
    (19947, PY, 'Les neutrinos ont une masse', '1998', None, False, 1, False, "Au Japon, le détecteur Super-Kamiokande montre que les neutrinos changent de nature en voyageant.", wp('Oscillation des neutrinos')),
    (19948, PY, 'Démarrage du LHC', '2008-09-10', None, False, 2, False, "Le plus grand accélérateur du monde, un anneau de 27 km sous la frontière franco-suisse.", wp('Grand collisionneur de hadrons')),
    (19949, PY, 'Le boson de Higgs', '2012-07-04', None, False, 3, False, "Le CERN annonce la particule qui donne leur masse aux autres, prédite en 1964.", wp('Boson de Higgs')),
    (19950, PY, "L'avantage quantique de Google", '2019-10-23', None, False, 1, False, "Un processeur quantique fait en quelques minutes un calcul hors de portée des ordinateurs classiques.", wp('Suprématie quantique')),
]

NOUVELLES_FAMILLES_PY = {PY: 'sci'}

PAYS_PY = """
19901 IT|19902 EG|19903 GB|19904 IT|19905 FR|19906 DE|19907 GB|19908 GB|19909 NL|19910 NL|19911 FR|19912 GB|19913 GB
19914 DK|19915 FR|19916 FR|19917 FR|19918 DE|19919 AT|19920 GB|19921 FR|19922 FR|19923 GB|19924 AT|19925 US|19926 DE
19927 FR|19928 GB|19929 DE|19930 CH|19931 GB|19932 NL|19933 DK|19934 DE|19935 FR|19936 DE|19937 BE|19938 GB|19939 US
19940 FR|19941 DE|19942 US|19943 CH|19944 US|19945 CH|19946 US|19947 JP|19948 CH,FR|19949 CH|19950 US
"""
