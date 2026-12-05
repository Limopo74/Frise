# Logement (rubrique 80 du tableau des 100 catégories, famille Vie quotidienne) : habitats, confort, lois et crises du logement.
# Les travaux d'Haussmann et les grands ensembles sont dans Courants d'architecture. Sources : Wikipédia en français.
# Numéros 20101 et suivants.
from urllib.parse import quote

LO = 'Logement'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_LO = [
    (20101, LO, 'Les huttes en os de mammouth', '-15000', None, True, 2, False, "À Mejyritch, en Ukraine, des chasseurs bâtissent des abris avec des os et des défenses de mammouth.", wp('Mejyritch')),
    (20102, LO, 'Les maisons rondes de Jéricho', '-9000', None, True, 2, False, "Parmi les premières maisons en dur, en briques crues, d'un des plus anciens villages permanents.", wp('Jéricho')),
    (20103, LO, 'Çatal Höyük', '-7400', None, True, 3, False, "En Anatolie, des maisons collées les unes aux autres, sans rues : on entre par le toit.", wp('Çatal Höyük')),
    (20104, LO, 'Les maisons sur pilotis', '-3800', None, True, 1, False, "Autour des lacs alpins, des villages sont bâtis sur des pieux de bois.", wp('Sites palafittiques préhistoriques autour des Alpes')),
    (20105, LO, 'Skara Brae', '-3100', None, True, 2, False, "Village des Orcades aux maisons de pierre, avec lits, étagères et foyers en pierre.", wp('Skara Brae')),
    (20106, LO, 'Les immeubles romains', '-100', None, True, 2, False, "À Rome, les insulae entassent les familles pauvres sur plusieurs étages, souvent mal bâtis.", wp('Insula (Rome antique)')),
    (20107, LO, "L'hypocauste", '-80', None, True, 1, False, "Les Romains chauffent sols et bains avec de l'air chaud qui circule sous le plancher.", wp('Hypocauste')),
    (20108, LO, 'La cheminée murale', '1200', None, True, 2, False, "En Europe, la cheminée contre le mur remplace le feu au milieu de la pièce : on peut chauffer des étages.", wp('Cheminée')),
    (20109, LO, 'Les maisons de falaise de Mesa Verde', '1200', None, True, 1, False, "Les Pueblos ancestraux bâtissent des villages sous les surplombs rocheux du Colorado.", wp('Parc national de Mesa Verde')),
    (20110, LO, 'La place Royale', '1612', None, False, 1, False, "Future place des Vosges : premières façades identiques autour d'une place à Paris.", wp('Place des Vosges')),
    (20111, LO, 'Reconstruire Londres en brique', '1667', None, False, 1, False, "Après le grand incendie, une loi impose la brique et la pierre à la place du bois.", wp('Rebuilding of London Act 1666')),
    (20112, LO, 'Le chauffage central', '1831', None, False, 1, False, "Angier Perkins brevète un chauffage à eau chaude circulant dans des tuyaux.", wp('Chauffage central')),
    (20113, LO, 'Loi sur les logements insalubres', '1850-04-13', None, False, 1, False, "Première loi française sur l'insalubrité des logements loués.", wp('Logement insalubre')),
    (20114, LO, 'La cité Napoléon', '1851', None, False, 1, False, "Première cité ouvrière de Paris, voulue par le futur Napoléon III.", wp('Cité Napoléon')),
    (20115, LO, 'La cité ouvrière de Mulhouse', '1853', None, False, 1, False, "Des petites maisons avec jardin, que les ouvriers peuvent acheter peu à peu.", wp('Cité ouvrière de Mulhouse')),
    (20116, LO, "L'ascenseur pour passagers", '1857-03-23', None, False, 2, False, "Elisha Otis en installe un dans un magasin de New York : les immeubles pourront monter haut.", wp('Ascenseur')),
    (20117, LO, 'Le familistère de Guise', '1859', None, False, 2, False, "L'industriel Godin loge ses ouvriers dans un palais avec écoles, piscine et théâtre.", wp('Familistère de Guise')),
    (20118, LO, 'Le Peabody Trust', '1862', None, False, 1, False, "Un banquier américain finance des logements sains pour les pauvres de Londres.", wp('Peabody Trust')),
    (20119, LO, 'How the Other Half Lives', '1890', None, False, 1, False, "Les photos de Jacob Riis révèlent la misère des taudis de New York.", wp('Jacob Riis')),
    (20120, LO, 'Loi Siegfried', '1894-11-30', None, False, 2, False, "Elle crée les habitations à bon marché, ancêtres des HLM.", wp('Habitation à bon marché')),
    (20121, LO, 'Tenement Act de New York', '1901', None, False, 1, False, "Les immeubles doivent avoir fenêtres, cours et toilettes à chaque étage.", wp('Tenement')),
    (20122, LO, 'La cité-jardin de Letchworth', '1903', None, False, 1, False, "Première cité-jardin, au nord de Londres, entre ville et campagne.", wp('Letchworth Garden City')),
    (20123, LO, 'Loi Loucheur', '1928-07-13', None, False, 1, False, "L'État aide à construire des logements et à devenir propriétaire d'un pavillon.", wp('Loi Loucheur')),
    (20124, LO, 'Le Karl-Marx-Hof', '1930', None, False, 1, False, "À Vienne la rouge, un immeuble d'un kilomètre de long pour 5 000 personnes.", wp('Karl-Marx-Hof')),
    (20125, LO, 'Ministère de la Reconstruction', '1944-11-16', None, False, 1, False, "La France doit reloger des millions de sinistrés de la guerre.", wp("Ministère de la Reconstruction et de l'Urbanisme")),
    (20126, LO, 'Levittown', '1947', None, False, 2, False, "Près de New York, des milliers de maisons identiques construites à la chaîne : naissance de la banlieue pavillonnaire.", wp('Levittown (New York)')),
    (20127, LO, 'La loi de 1948', '1948-09-01', None, False, 2, False, "Elle encadre les loyers anciens et crée l'allocation logement.", wp('Loi de 1948')),
    (20128, LO, 'Les Castors', '1948', None, True, 1, False, "Des ouvriers construisent eux-mêmes leurs maisons, le soir et le week-end.", wp('Mouvement des Castors')),
    (20129, LO, 'Les HLM', '1950-07-21', None, False, 2, False, "Les habitations à bon marché deviennent les habitations à loyer modéré.", wp('Habitation à loyer modéré')),
    (20130, LO, 'Évacuation des Sassi de Matera', '1952', None, False, 1, False, "Une loi fait quitter aux habitants leurs maisons troglodytes insalubres.", wp('Sassi de Matera')),
    (20131, LO, 'La Cité radieuse', '1952-10-14', None, False, 2, False, "À Marseille, l'unité d'habitation de Le Corbusier : une ville verticale avec rue commerçante.", wp('Cité radieuse de Marseille')),
    (20132, LO, "L'appel de l'abbé Pierre", '1954-02-01', None, False, 3, False, "Pendant un hiver glacial, il lance à la radio un appel pour les sans-abri.", wp("Appel de l'abbé Pierre")),
    (20133, LO, 'La trêve hivernale', '1956-12-03', None, False, 1, False, "On ne peut plus expulser un locataire pendant l'hiver.", wp('Trêve hivernale')),
    (20134, LO, 'Loi Malraux', '1962-08-04', None, False, 1, False, "Elle protège et restaure les vieux quartiers, comme le Marais.", wp('Loi Malraux')),
    (20135, LO, 'Loi Debré sur les bidonvilles', '1964-12-14', None, False, 1, False, "Pour résorber les bidonvilles où vivent des dizaines de milliers d'immigrés.", wp('Bidonvilles en France')),
    (20136, LO, 'Loi sur la copropriété', '1965-07-10', None, False, 1, False, "Elle organise la vie des immeubles partagés entre propriétaires.", wp('Copropriété en France')),
    (20137, LO, 'Démolition de Pruitt-Igoe', '1972-03-16', None, False, 1, False, "À Saint-Louis, la destruction de cette cité moderne devient le symbole de l'échec des grands ensembles.", wp('Pruitt-Igoe')),
    (20138, LO, 'Première réglementation thermique', '1974', None, False, 1, False, "Après le choc pétrolier, la France impose d'isoler les logements neufs.", wp('Réglementation thermique')),
    (20139, LO, "Loi Quilliot", '1982-06-22', None, False, 1, False, "Elle proclame le droit à l'habitat comme un droit fondamental.", wp('Loi Quilliot')),
    (20140, LO, 'La maison passive', '1991', None, False, 1, False, "À Darmstadt, une maison si bien isolée qu'elle n'a presque pas besoin de chauffage.", wp('Maison passive')),
    (20141, LO, 'Démolition de Kowloon', '1993', None, False, 1, False, "La citadelle de Hong Kong, l'endroit le plus densément peuplé du monde, est rasée.", wp('Citadelle de Kowloon')),
    (20142, LO, 'Le prêt à taux zéro', '1995-10-01', None, False, 1, False, "Un prêt sans intérêt pour aider les ménages à acheter leur premier logement.", wp('Prêt à taux zéro')),
    (20143, LO, 'Loi SRU', '2000-12-13', None, False, 2, False, "Les grandes communes doivent avoir 20 % de logements sociaux, puis 25 %.", wp('Loi relative à la solidarité et au renouvellement urbains')),
    (20144, LO, 'Le droit au logement opposable', '2007-03-05', None, False, 1, False, "Après les tentes des Enfants de Don Quichotte, on peut se retourner contre l'État.", wp('Droit au logement opposable')),
    (20145, LO, 'Airbnb', '2008-08', None, False, 2, False, "On loue sa chambre ou son appartement à des voyageurs ; les grandes villes devront le réglementer.", wp('Airbnb')),
    (20146, LO, 'Incendie de la tour Grenfell', '2017-06-14', None, False, 2, False, "À Londres, l'isolant de la façade propage le feu : 72 morts.", wp('Incendie de la tour Grenfell')),
    (20147, LO, "Effondrement de la rue d'Aubagne", '2018-11-05', None, False, 2, False, "À Marseille, deux immeubles délabrés s'effondrent : 8 morts.", wp("Effondrement d'immeubles rue d'Aubagne à Marseille")),
    (20148, LO, "L'encadrement des loyers à Paris", '2019-07-01', None, False, 1, False, "Les loyers ne peuvent plus dépasser un plafond fixé par quartier.", wp('Encadrement des loyers')),
    (20149, LO, 'Loi anti-squat', '2023-07-27', None, False, 1, False, "Les peines contre l'occupation illicite d'un logement sont renforcées.", wp('Squat')),
    (20150, LO, 'Fin de la location des « passoires »', '2025-01-01', None, False, 1, False, "Les logements classés G au diagnostic énergétique ne peuvent plus être loués aux nouveaux locataires.", wp('Diagnostic de performance énergétique')),
]

NOUVELLES_FAMILLES_LO = {LO: 'quo'}

PAYS_LO = """
20101 UA|20102 PS|20103 TR|20104 CH|20105 GB|20106 IT|20107 IT|20109 US|20110 FR|20111 GB|20112 GB|20113 FR|20114 FR
20115 FR|20116 US|20117 FR|20118 GB|20119 US|20120 FR|20121 US|20122 GB|20123 FR|20124 AT|20125 FR|20126 US|20127 FR
20128 FR|20129 FR|20130 IT|20131 FR|20132 FR|20133 FR|20134 FR|20135 FR|20136 FR|20137 US|20138 FR|20139 FR|20140 DE
20141 CN|20142 FR|20143 FR|20144 FR|20145 US|20146 GB|20147 FR|20148 FR|20149 FR|20150 FR
"""
