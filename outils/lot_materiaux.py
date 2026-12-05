# Métaux et matériaux (rubrique 29 du tableau des 100 catégories) : âges des métaux en barres, découvertes et procédés en points.
# Papier, bakélite, Velcro, verre, caoutchouc, aluminium, nylon, Téflon et graphène sont déjà dans Inventions ou Chimie.
# Sources : Wikipédia en français. Numéros 19701 et suivants.
from urllib.parse import quote

MM = 'Métaux et matériaux'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_MM = [
    (19701, MM, 'Premiers objets en cuivre', '-8000', None, True, 2, False, "En Anatolie, on martèle à froid du cuivre trouvé à l'état pur pour faire des perles.", wp('Cuivre')),
    (19702, MM, 'Âge du cuivre en Europe', '-4500', '-2200', True, 2, False, "On apprend à fondre le minerai de cuivre ; les outils de pierre restent courants.", wp('Chalcolithique')),
    (19703, MM, "L'or de Varna", '-4500', None, True, 2, False, "Dans une nécropole de Bulgarie, les plus anciens bijoux en or travaillé du monde.", wp('Nécropole de Varna')),
    (19704, MM, 'La brique cuite', '-3500', None, True, 2, False, "En Mésopotamie, on cuit les briques au four : elles résistent à l'eau.", wp('Brique')),
    (19705, MM, "La hache d'Ötzi", '-3300', None, True, 1, False, "L'homme des glaces, retrouvé dans les Alpes, portait une hache à lame de cuivre.", wp('Ötzi')),
    (19706, MM, 'Âge du bronze en Europe', '-2200', '-800', True, 3, False, "Le cuivre allié à l'étain donne un métal dur ; l'étain voyage sur de longues routes commerciales.", wp('Âge du bronze')),
    (19707, MM, 'Le fer des Hittites', '-1400', None, True, 2, False, "En Anatolie, les Hittites travaillent le fer, encore rare et précieux.", wp('Âge du fer')),
    (19708, MM, 'Âge du fer en Europe', '-800', '-50', True, 3, False, "Hallstatt puis La Tène : le fer, plus abondant que le bronze, équipe paysans et guerriers celtes.", wp('Âge du fer')),
    (19709, MM, 'Les mines d\'argent du Laurion', '-483', None, False, 2, False, "Un riche filon permet à Athènes de construire la flotte qui gagne à Salamine.", wp('Mines du Laurion')),
    (19710, MM, 'La fonte en Chine', '-500', None, True, 2, False, "Les Chinois coulent le fer fondu dans des moules, 1 500 ans avant l'Europe.", wp('Fonte (métallurgie)')),
    (19711, MM, 'Le fer de la culture Nok', '-500', None, True, 1, False, "Au Nigeria, des fourneaux montrent une métallurgie du fer africaine ancienne.", wp('Culture Nok')),
    (19712, MM, "L'acier wootz", '-300', None, True, 1, False, "En Inde, un acier au creuset de grande qualité, exporté jusqu'au Moyen-Orient.", wp('Acier wootz')),
    (19713, MM, 'Le béton romain', '-200', None, True, 3, False, "Chaux et cendre volcanique de Pouzzoles : un béton qui durcit même sous l'eau ; le Panthéon en est fait.", wp('Béton romain')),
    (19714, MM, 'Le pilier de fer de Delhi', '400', None, True, 1, False, "Haut de sept mètres, il ne rouille presque pas depuis seize siècles.", wp('Pilier de fer de Delhi')),
    (19715, MM, 'La porcelaine chinoise', '620', None, True, 2, False, "Sous les Tang, une céramique blanche, fine et translucide ; l'Europe cherchera son secret mille ans.", wp('Porcelaine chinoise')),
    (19716, MM, "L'acier de Damas", '900', None, True, 1, False, "Les lames aux motifs ondulés font la réputation des forgerons du Moyen-Orient.", wp('Acier de Damas')),
    (19717, MM, 'Les hauts fourneaux en Europe', '1200', None, True, 2, False, "En Suède puis en Europe, des fourneaux plus hauts et soufflés produisent de la fonte en grande quantité.", wp('Haut fourneau')),
    (19718, MM, "L'argent de Potosí", '1545', None, False, 2, False, "Une montagne d'argent est découverte en Bolivie ; des milliers d'Amérindiens y meurent au travail forcé.", wp('Cerro Rico')),
    (19719, MM, 'La fonte au coke', '1709', None, False, 3, False, "Abraham Darby remplace le charbon de bois par le coke : le fer devient bon marché.", wp('Abraham Darby I')),
    (19720, MM, 'La porcelaine de Meissen', '1710', None, False, 1, False, "La Saxe perce le secret de la porcelaine dure : première manufacture d'Europe.", wp('Porcelaine de Meissen')),
    (19721, MM, "L'acier au creuset de Huntsman", '1740', None, True, 1, False, "À Sheffield, un horloger fond l'acier pour obtenir des ressorts de qualité.", wp('Benjamin Huntsman')),
    (19722, MM, 'Le pont de fer de Coalbrookdale', '1779', None, False, 2, False, "Premier grand pont entièrement en fonte, en Angleterre.", wp('Iron Bridge')),
    (19723, MM, 'Le puddlage', '1784', None, False, 1, False, "Henry Cort transforme la fonte en fer en la brassant dans un four.", wp('Puddlage')),
    (19724, MM, 'Le ciment Portland', '1824-10-21', None, False, 2, False, "Joseph Aspdin brevète le ciment qui sert encore à faire le béton.", wp('Ciment Portland')),
    (19725, MM, "La ruée vers l'or en Californie", '1848-01-24', None, False, 3, False, "De l'or trouvé près d'une scierie attire 300 000 chercheurs ; San Francisco explose.", wp("Ruée vers l'or en Californie")),
    (19726, MM, "La ruée vers l'or en Australie", '1851', None, False, 1, False, "La population de la colonie de Victoria est multipliée par sept en dix ans.", wp("Ruée vers l'or en Australie")),
    (19727, MM, 'Le procédé Bessemer', '1856', None, False, 3, False, "En soufflant de l'air dans la fonte, Henry Bessemer produit de l'acier en masse.", wp('Procédé Bessemer')),
    (19728, MM, 'Le linoléum', '1860', None, False, 1, False, "Frederick Walton invente un revêtement de sol à l'huile de lin.", wp('Linoléum')),
    (19729, MM, 'Le four Martin', '1865', None, False, 1, False, "Pierre-Émile Martin produit de l'acier de qualité en recyclant la ferraille.", wp('Procédé Martin-Siemens')),
    (19730, MM, 'Le béton armé', '1867-07-16', None, False, 3, False, "Le jardinier Joseph Monier brevète des bacs à fleurs en ciment renforcé de fer.", wp('Béton armé')),
    (19731, MM, 'Le celluloïd', '1870', None, False, 2, False, "John Hyatt crée un des premiers plastiques, pour remplacer l'ivoire des boules de billard ; il servira aux films.", wp('Celluloïd')),
    (19732, MM, 'Le procédé Thomas', '1877', None, False, 1, False, "Sidney Thomas rend utilisable le minerai de fer phosphoreux, comme celui de Lorraine.", wp('Procédé Thomas')),
    (19733, MM, "La ruée vers l'or du Klondike", '1896-08-16', None, False, 2, False, "Dans le Yukon canadien, 100 000 personnes partent ; un tiers seulement arrive.", wp("Ruée vers l'or du Klondike")),
    (19734, MM, 'Le duralumin', '1906', None, False, 1, False, "Alliage d'aluminium léger et dur, matériau des zeppelins puis des avions.", wp('Duralumin')),
    (19735, MM, 'Le PVC', '1912', None, False, 1, False, "Fritz Klatte brevète le polychlorure de vinyle, aujourd'hui partout dans les tuyaux et les fenêtres.", wp('Polychlorure de vinyle')),
    (19736, MM, "L'acier inoxydable", '1913-08-13', None, False, 2, False, "À Sheffield, Harry Brearley coule un acier au chrome qui ne rouille pas.", wp('Acier inoxydable')),
    (19737, MM, 'Le silicium monocristallin', '1916', None, False, 1, False, "Jan Czochralski invente la méthode qui sert aujourd'hui à fabriquer les puces.", wp('Procédé de Czochralski')),
    (19738, MM, 'Le polystyrène', '1931', None, False, 1, False, "BASF lance sa fabrication industrielle ; il deviendra emballage et isolant.", wp('Polystyrène')),
    (19739, MM, 'La fibre de verre', '1932', None, False, 1, False, "Games Slayter, chez Owens-Illinois, fabrique une laine de verre isolante.", wp('Fibre de verre')),
    (19740, MM, 'Le polyéthylène', '1933-03-27', None, False, 2, False, "Découvert par hasard chez ICI : le plastique le plus produit au monde.", wp('Polyéthylène')),
    (19741, MM, 'Le Plexiglas', '1933', None, False, 1, False, "Verre acrylique incassable, utilisé pour les cockpits d'avions.", wp('Poly(méthacrylate de méthyle)')),
    (19742, MM, 'Le polyuréthane', '1937', None, False, 1, False, "Otto Bayer invente la matière des mousses de matelas et de sièges.", wp('Polyuréthane')),
    (19743, MM, 'Le titane industriel', '1940', None, False, 1, False, "William Kroll trouve un procédé pour produire ce métal léger et solide.", wp('Procédé Kroll')),
    (19744, MM, 'La fibre de carbone', '1963', None, False, 2, False, "Des chercheurs britanniques produisent une fibre très résistante, pour les avions et les vélos de course.", wp('Fibre de carbone')),
    (19745, MM, 'Le Kevlar', '1965', None, False, 2, False, "Stephanie Kwolek, chez DuPont, invente une fibre cinq fois plus solide que l'acier à poids égal.", wp('Kevlar')),
    (19746, MM, 'Le Gore-Tex', '1969', None, False, 1, False, "Une membrane qui laisse passer la transpiration mais pas la pluie.", wp('Gore-Tex')),
    (19747, MM, 'Les terres rares chinoises', '1992', None, False, 1, False, "« Le Moyen-Orient a le pétrole, la Chine a les terres rares », dit Deng Xiaoping ; la Chine en domine la production.", wp('Terre rare')),
    (19748, MM, 'Le continent de plastique', '1997', None, False, 2, False, "Charles Moore découvre une immense zone de déchets plastiques dans le Pacifique Nord.", wp('Vortex de déchets du Pacifique nord')),
    (19749, MM, 'Fin des sacs plastiques en caisse', '2016-07-01', None, False, 1, False, "La France interdit les sacs plastiques à usage unique dans les magasins.", wp('Sac plastique')),
    (19750, MM, 'Vers un traité contre la pollution plastique', '2022-03-02', None, False, 1, False, "À Nairobi, l'ONU lance la négociation d'un traité mondial sur le plastique.", wp('Pollution plastique')),
]

NOUVELLES_FAMILLES_MM = {MM: 'tec'}

PAYS_MM = """
19701 TR|19703 BG|19704 IQ|19705 IT|19707 TR|19709 GR|19710 CN|19711 NG|19712 IN|19713 IT|19714 IN|19715 CN|19716 SY
19717 SE|19718 BO|19719 GB|19720 DE|19721 GB|19722 GB|19723 GB|19724 GB|19725 US|19726 AU|19727 GB|19728 GB|19729 FR
19730 FR|19731 US|19732 GB|19733 CA|19734 DE|19735 DE|19736 GB|19737 PL|19738 DE|19739 US|19740 GB|19741 DE|19742 DE
19743 LU|19744 GB|19745 US|19746 US|19747 CN|19748 US|19749 FR|19750 KE
"""
