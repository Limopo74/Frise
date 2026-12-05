# Chimie (rubrique 14 du tableau des 100 catégories) : découvertes, synthèses et accidents, en points.
# Les chimistes ont leur barre de vie dans Savantes et savants. Sources : Wikipédia en français. Numéros 9501 et suivants.
from urllib.parse import quote

CH = 'Chimie'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_CH = [
    (9501, CH, 'Premiers objets en verre', '-2500', None, True, 2, False, "En Mésopotamie, on fond du sable et de la soude pour faire des perles de verre.", wp('Histoire du verre')),
    (9502, CH, "Les quatre éléments d'Empédocle", '-450', None, True, 2, False, "Terre, eau, air et feu : cette idée domine la chimie pendant plus de 2 000 ans.", wp('Quatre éléments')),
    (9503, CH, 'Jabir ibn Hayyan et l\'alchimie', '780', None, True, 2, False, "On attribue à cet alchimiste de l'Irak abbasside des méthodes de distillation et de cristallisation.", wp('Jabir ibn Hayyan')),
    (9504, CH, 'Al-Razi classe les substances', '900', None, True, 1, False, "Le médecin persan range les matières en minérales, végétales et animales et décrit ses appareils.", wp('Rhazès')),
    (9505, CH, 'Formule de la poudre noire', '1044', None, False, 2, False, "Un traité militaire chinois donne la première recette écrite : salpêtre, soufre et charbon.", wp('Poudre noire')),
    (9506, CH, 'Paracelse et les remèdes chimiques', '1527', None, False, 1, False, "À Bâle, il brûle les livres de Galien et soigne avec des préparations de métaux.", wp('Paracelse')),
    (9507, CH, 'Le Chimiste sceptique de Boyle', '1661', None, False, 2, False, "Robert Boyle rejette les quatre éléments et défend l'expérience.", wp('Robert Boyle')),
    (9508, CH, 'Découverte du phosphore', '1669', None, False, 1, False, "Hennig Brand le tire de l'urine en cherchant de l'or : premier élément dont on connaît le découvreur.", wp('Phosphore')),
    (9509, CH, 'Le gaz carbonique', '1754', None, False, 1, False, "Joseph Black isole un « air fixe » différent de l'air ordinaire.", wp('Joseph Black')),
    (9510, CH, "Découverte de l'hydrogène", '1766', None, False, 2, False, "Henry Cavendish isole un « air inflammable » ; Lavoisier le nommera hydrogène.", wp('Hydrogène')),
    (9511, CH, "Découverte de l'oxygène", '1774-08-01', None, False, 3, False, "Joseph Priestley l'obtient en chauffant de l'oxyde de mercure ; Scheele l'avait trouvé avant sans publier.", wp('Oxygène')),
    (9512, CH, 'Méthode de nomenclature chimique', '1787', None, False, 1, False, "Lavoisier et ses collègues donnent aux corps les noms que l'on utilise encore : sulfate, oxyde…", wp('Méthode de nomenclature chimique')),
    (9513, CH, 'Traité élémentaire de chimie', '1789', None, False, 3, False, "Lavoisier y fonde la chimie moderne : la masse se conserve, l'eau n'est pas un élément.", wp('Traité élémentaire de chimie')),
    (9514, CH, 'Davy isole le sodium et le potassium', '1807', None, False, 1, False, "Grâce à la pile électrique, il sépare des métaux que personne n'avait vus.", wp('Humphry Davy')),
    (9515, CH, 'Théorie atomique de Dalton', '1808', None, False, 3, False, "Chaque élément est fait d'atomes identiques, qui s'assemblent en proportions fixes.", wp('John Dalton')),
    (9516, CH, "Hypothèse d'Avogadro", '1811', None, False, 2, False, "Un même volume de gaz contient le même nombre de molécules ; il faudra cinquante ans pour l'admettre.", wp('Loi d\'Avogadro')),
    (9517, CH, "Découverte de l'iode", '1811', None, False, 1, False, "Bernard Courtois la trouve dans les cendres d'algues en fabriquant du salpêtre.", wp('Iode')),
    (9518, CH, 'Symboles chimiques de Berzelius', '1813', None, False, 2, False, "H, O, Fe… : une ou deux lettres pour chaque élément.", wp('Jöns Jacob Berzelius')),
    (9519, CH, 'Découverte du benzène', '1825', None, False, 1, False, "Michael Faraday l'isole dans le gaz d'éclairage.", wp('Benzène')),
    (9520, CH, "Synthèse de l'urée", '1828', None, False, 2, False, "Friedrich Wöhler fabrique en laboratoire une substance du vivant : naissance de la chimie organique.", wp("Synthèse de l'urée par Wöhler")),
    (9521, CH, 'Vulcanisation du caoutchouc', '1839', None, False, 2, False, "Charles Goodyear chauffe le caoutchouc avec du soufre : il ne colle plus et ne casse plus.", wp('Vulcanisation')),
    (9522, CH, 'Liebig et les engrais', '1840', None, False, 1, False, "Justus von Liebig explique ce dont les plantes se nourrissent : naissance des engrais chimiques.", wp('Justus von Liebig')),
    (9523, CH, 'Pasteur et les molécules miroirs', '1848', None, False, 1, False, "Il découvre des cristaux qui sont l'image l'un de l'autre, comme nos deux mains.", wp('Chiralité (chimie)')),
    (9524, CH, 'La mauvéine, premier colorant de synthèse', '1856', None, False, 2, False, "William Perkin, 18 ans, cherche la quinine et obtient un violet : début de l'industrie chimique.", wp('Mauvéine')),
    (9525, CH, 'Congrès de Karlsruhe', '1860-09-03', None, False, 1, False, "Premier congrès international de chimie, pour s'accorder sur les atomes et les masses.", wp('Congrès de Karlsruhe')),
    (9526, CH, 'Structure du benzène', '1865', None, False, 1, False, "August Kekulé propose un anneau de six atomes de carbone, vu en rêve dit-il.", wp('August Kekulé')),
    (9527, CH, 'Tableau périodique de Mendeleïev', '1869-03-06', None, False, 4, False, "Il range les éléments par masse et laisse des cases vides pour ceux qui restent à découvrir.", wp('Tableau périodique des éléments')),
    (9528, CH, "Synthèse de l'indigo", '1880', None, False, 1, False, "Adolf von Baeyer fabrique le bleu des jeans, jusque-là tiré d'une plante.", wp('Indigo (colorant)')),
    (9529, CH, 'Arrhenius et les ions', '1884', None, False, 1, False, "Dans l'eau, les sels se séparent en particules chargées.", wp('Svante Arrhenius')),
    (9530, CH, "Production de l'aluminium par électrolyse", '1886', None, False, 2, False, "Héroult en France et Hall aux États-Unis trouvent le même procédé ; l'aluminium cesse d'être un métal précieux.", wp('Procédé Hall-Héroult')),
    (9531, CH, "Découverte de l'argon", '1894', None, False, 1, False, "William Ramsay et Lord Rayleigh trouvent le premier gaz rare ; néon, krypton et xénon suivent.", wp('Argon')),
    (9532, CH, 'Polonium et radium', '1898-12-26', None, False, 3, False, "Pierre et Marie Curie annoncent le radium, après le polonium en juillet.", wp('Radium')),
    (9533, CH, 'La chromatographie', '1903', None, False, 1, False, "Mikhaïl Tswett sépare les pigments des plantes en bandes de couleur.", wp('Chromatographie')),
    (9534, CH, "Synthèse de l'ammoniac", '1909', None, False, 3, False, "Fritz Haber, puis Carl Bosch, fixent l'azote de l'air : les engrais nourrissent des milliards de personnes.", wp('Procédé Haber')),
    (9535, CH, 'Échelle du pH', '1909', None, False, 1, False, "Søren Sørensen, au laboratoire de la brasserie Carlsberg, mesure l'acidité de 0 à 14.", wp('Potentiel hydrogène')),
    (9536, CH, 'Attaque au chlore à Ypres', '1915-04-22', None, False, 2, False, "L'armée allemande lâche un nuage de chlore : première grande attaque au gaz de l'histoire.", wp('Deuxième bataille d\'Ypres')),
    (9537, CH, 'La liaison chimique par paires d\'électrons', '1916', None, False, 1, False, "Gilbert Lewis explique comment les atomes se lient en partageant des électrons.", wp('Liaison covalente')),
    (9538, CH, 'Le nylon', '1935-02-28', None, False, 2, False, "Wallace Carothers, chez DuPont, crée la première fibre entièrement synthétique.", wp('Nylon')),
    (9539, CH, 'Le Téflon', '1938-04-06', None, False, 1, False, "Roy Plunkett le découvre par hasard dans une bouteille de gaz.", wp('Polytétrafluoroéthylène')),
    (9540, CH, 'La Nature de la liaison chimique', '1939', None, False, 1, False, "Le livre de Linus Pauling applique la physique quantique à la chimie.", wp('Linus Pauling')),
    (9541, CH, 'Expérience de Miller-Urey', '1953', None, False, 2, False, "Des étincelles dans un mélange de gaz produisent des acides aminés : la vie a pu naître de la chimie.", wp('Expérience de Miller-Urey')),
    (9542, CH, 'Catastrophe de Seveso', '1976-07-10', None, False, 2, False, "Un nuage de dioxine s'échappe d'une usine près de Milan ; la directive européenne Seveso en naîtra.", wp('Catastrophe de Seveso')),
    (9543, CH, "Trou dans la couche d'ozone", '1985', None, False, 2, False, "Des chercheurs britanniques mesurent sa disparition au-dessus de l'Antarctique, causée par les gaz CFC.", wp("Trou dans la couche d'ozone")),
    (9544, CH, 'Les fullerènes', '1985', None, False, 1, False, "Molécules de carbone en forme de ballon de football ; prix Nobel 1996.", wp('Fullerène')),
    (9545, CH, 'Catastrophe de Bhopal', '1984-12-03', None, False, 3, False, "Une fuite de gaz toxique dans une usine de pesticides tue des milliers d'habitants en Inde.", wp('Catastrophe de Bhopal')),
    (9546, CH, 'Protocole de Montréal', '1987-09-16', None, False, 2, False, "Le monde interdit peu à peu les CFC ; la couche d'ozone commence à se reconstituer.", wp('Protocole de Montréal')),
    (9547, CH, 'Explosion de l\'usine AZF', '2001-09-21', None, False, 2, False, "Un stock de nitrate d'ammonium explose à Toulouse : 31 morts.", wp('Explosion de l\'usine AZF de Toulouse')),
    (9548, CH, 'Le graphène', '2004', None, False, 1, False, "Une couche d'un seul atome de carbone, isolée avec du ruban adhésif à Manchester ; prix Nobel 2010.", wp('Graphène')),
    (9549, CH, 'Le tableau périodique complet', '2016-11-28', None, False, 1, False, "Les quatre derniers éléments reçoivent leur nom, dont l'oganesson : la septième ligne est pleine, 118 éléments.", wp('Oganesson')),
    (9550, CH, 'Explosion du port de Beyrouth', '2020-08-04', None, False, 2, False, "Un stock de nitrate d'ammonium oublié explose : plus de 200 morts et une partie de la ville détruite.", wp('Explosions de 2020 au port de Beyrouth')),
]

NOUVELLES_FAMILLES_CH = {CH: 'sci'}

PAYS_CH = """
9501 IQ|9502 IT|9503 IQ|9504 IR|9505 CN|9506 CH|9507 GB|9508 DE|9509 GB|9510 GB|9511 GB|9512 FR|9513 FR|9514 GB
9515 GB|9516 IT|9517 FR|9518 SE|9519 GB|9520 DE|9521 US|9522 DE|9523 FR|9524 GB|9525 DE|9526 DE|9527 RU|9528 DE
9529 SE|9530 FR,US|9531 GB|9532 FR|9533 RU|9534 DE|9535 DK|9536 BE|9537 US|9538 US|9539 US|9540 US|9541 US|9542 IT
9543 GB|9544 GB,US|9545 IN|9546 CA|9547 FR|9548 GB|9550 LB
"""
