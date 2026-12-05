# Chemin de fer (rubrique 22 du tableau des 100 catégories) : lignes, trains, records et accidents, en points.
# Les ingénieurs du rail sont dans Ingénieurs, le tunnel sous la Manche dans Monuments et chantiers.
# Sources : Wikipédia en français. Numéros 19201 et suivants.
from urllib.parse import quote

CF = 'Chemin de fer'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_CF = [
    (19201, CF, 'Le Diolkos de Corinthe', '-600', None, True, 2, False, "Voie dallée à rainures où l'on traîne les navires sur chariots d'une mer à l'autre : l'ancêtre des rails.", wp('Diolkos')),
    (19202, CF, 'Les wagonnets des mines', '1550', None, True, 1, False, "Dans les mines allemandes, des chariots roulent sur des planches guidées.", wp('Chemin de fer')),
    (19203, CF, 'La locomotive de Trevithick', '1804-02-21', None, False, 3, False, "Au pays de Galles, la première locomotive à vapeur sur rails tire 10 tonnes de fer.", wp('Richard Trevithick')),
    (19204, CF, 'Ligne Stockton–Darlington', '1825-09-27', None, False, 3, False, "Premier chemin de fer public à vapeur, avec la Locomotion de George Stephenson.", wp('Stockton and Darlington Railway')),
    (19205, CF, 'Saint-Étienne–Andrézieux', '1827', None, False, 2, False, "Première ligne de chemin de fer en France, pour le charbon, tirée par des chevaux.", wp("Ligne de Saint-Étienne à Andrézieux")),
    (19206, CF, 'Le concours de Rainhill', '1829-10', None, False, 2, False, "La Rocket de Stephenson gagne la course des locomotives à près de 50 km/h.", wp('Concours de Rainhill')),
    (19207, CF, 'Ligne Liverpool–Manchester', '1830-09-15', None, False, 3, False, "Première ligne moderne pour voyageurs ; un député est tué le jour de l'inauguration.", wp('Liverpool and Manchester Railway')),
    (19208, CF, 'Premiers voyageurs à vapeur en France', '1832', None, False, 1, False, "La ligne Saint-Étienne–Lyon transporte des voyageurs, en partie à la vapeur.", wp('Ligne de Saint-Étienne à Lyon')),
    (19209, CF, 'Bruxelles–Malines', '1835-05-05', None, False, 2, False, "Premier chemin de fer de voyageurs sur le continent européen.", wp('Ligne Bruxelles-Nord - Malines')),
    (19210, CF, 'Nuremberg–Fürth', '1835-12-07', None, False, 1, False, "Premier train en Allemagne, tiré par la locomotive Adler.", wp('Ludwigsbahn')),
    (19211, CF, 'Paris–Saint-Germain', '1837-08-24', None, False, 2, False, "Première ligne pour voyageurs au départ de Paris, inaugurée par la reine Marie-Amélie.", wp('Ligne de Paris-Saint-Lazare à Saint-Germain-en-Laye')),
    (19212, CF, 'Le premier voyage organisé', '1841-07-05', None, False, 1, False, "Thomas Cook emmène 500 personnes en train à une réunion contre l'alcool : naissance du tourisme de masse.", wp('Thomas Cook')),
    (19213, CF, 'Catastrophe de Meudon', '1842-05-08', None, False, 1, False, "Un train déraille et prend feu ; les voyageurs enfermés dans les voitures meurent, dont l'explorateur Dumont d'Urville.", wp('Catastrophe ferroviaire de Meudon')),
    (19214, CF, "L'étoile de Legrand", '1842-06-11', None, False, 2, False, "Une loi dessine le réseau français en étoile autour de Paris.", wp('Étoile de Legrand')),
    (19215, CF, 'Premier train en Inde', '1853-04-16', None, False, 2, False, "De Bombay à Thane ; l'Inde aura l'un des plus grands réseaux du monde.", wp('Rail en Inde')),
    (19216, CF, 'Chemin de fer de Panama', '1855-01-28', None, False, 1, False, "Premier chemin de fer à relier l'Atlantique et le Pacifique, très utilisé pendant la ruée vers l'or.", wp('Panama Railroad')),
    (19217, CF, 'Le métro de Londres', '1863-01-10', None, False, 3, False, "Premier métro du monde, tiré par des locomotives à vapeur sous la ville.", wp('Métro de Londres')),
    (19218, CF, 'Train à crémaillère du mont Washington', '1868', None, False, 1, False, "Premier chemin de fer de montagne à crémaillère, aux États-Unis.", wp('Mount Washington Cog Railway')),
    (19219, CF, 'Premier chemin de fer transcontinental', '1869-05-10', None, False, 3, False, "À Promontory, un crampon en or relie les lignes de l'Est et de l'Ouest américains.", wp('Premier chemin de fer transcontinental')),
    (19220, CF, 'Premier train au Japon', '1872-10-14', None, False, 1, False, "De Tokyo à Yokohama, avec des locomotives britanniques ; le 14 octobre est la journée du rail japonais.", wp('Rail au Japon')),
    (19221, CF, 'Compagnie des wagons-lits', '1876-12-04', None, False, 2, False, "Le Belge Georges Nagelmackers crée des voitures où l'on dort et l'on dîne.", wp('Compagnie internationale des wagons-lits')),
    (19222, CF, 'Le premier train électrique', '1879-05-31', None, False, 2, False, "Siemens fait rouler un petit train électrique à l'exposition de Berlin.", wp('Locomotive électrique')),
    (19223, CF, 'Train de Darjeeling', '1881', None, False, 1, False, "Petit train de montagne de l'Himalaya, aujourd'hui au patrimoine mondial.", wp('Darjeeling Himalayan Railway')),
    (19224, CF, 'Tunnel ferroviaire du Saint-Gothard', '1882-06-01', None, False, 2, False, "15 km sous les Alpes suisses ; près de 200 ouvriers sont morts pendant les travaux.", wp('Tunnel ferroviaire du Saint-Gothard')),
    (19225, CF, "L'Orient-Express", '1883-10-04', None, False, 3, False, "Premier départ de Paris vers Constantinople : le train de luxe le plus célèbre.", wp('Orient-Express')),
    (19226, CF, 'Le Canadien Pacifique achevé', '1885-11-07', None, False, 1, False, "Le dernier crampon relie le Canada d'un océan à l'autre.", wp('Chemin de fer Canadien Pacifique')),
    (19227, CF, 'Le Transsibérien', '1891-05-31', '1916', False, 3, False, "9 288 km de Moscou à Vladivostok : la plus longue ligne du monde.", wp('Transsibérien')),
    (19228, CF, 'Le métro de Paris', '1900-07-19', None, False, 3, False, "Première ligne, de Vincennes à la porte Maillot, pour l'Exposition universelle.", wp('Métro de Paris')),
    (19229, CF, 'Le métro de New York', '1904-10-27', None, False, 2, False, "Premier métro souterrain de New York, qui roulera bientôt jour et nuit.", wp('Métro de New York')),
    (19230, CF, 'Chemin de fer du Hedjaz', '1908-09-01', None, False, 1, False, "La ligne ottomane de Damas atteint Médine, pour les pèlerins de La Mecque.", wp('Chemin de fer du Hedjaz')),
    (19231, CF, 'Ligne Pékin–Zhangjiakou', '1909', None, False, 1, False, "Premier chemin de fer construit par des ingénieurs chinois, sous la direction de Zhan Tianyou.", wp('Zhan Tianyou')),
    (19232, CF, 'Le train de la Jungfrau', '1912-08-01', None, False, 1, False, "Il monte à la gare la plus haute d'Europe, à 3 454 m, en Suisse.", wp('Chemin de fer de la Jungfrau')),
    (19233, CF, 'Catastrophe de Saint-Michel-de-Maurienne', '1917-12-12', None, False, 1, False, "Un train de permissionnaires déraille dans une descente : la pire catastrophe ferroviaire de France.", wp('Catastrophe ferroviaire de Saint-Michel-de-Maurienne')),
    (19234, CF, 'Le Train bleu', '1922-12-08', None, False, 1, False, "Train de luxe de nuit entre Calais, Paris et la Côte d'Azur.", wp('Train bleu (train)')),
    (19235, CF, 'Le métro de Moscou', '1935-05-15', None, False, 1, False, "Ses stations décorées de marbre et de lustres sont des palais souterrains.", wp('Métro de Moscou')),
    (19236, CF, 'Création de la SNCF', '1938-01-01', None, False, 2, False, "Les grandes compagnies privées sont réunies dans une société nationale.", wp('SNCF')),
    (19237, CF, 'Record du Mallard', '1938-07-03', None, False, 2, False, "203 km/h : toujours le record de vitesse d'une locomotive à vapeur.", wp('LNER Class A4 4468 Mallard')),
    (19238, CF, 'Record du monde à 331 km/h', '1955-03-29', None, False, 2, False, "Dans les Landes, une locomotive électrique française bat le record de vitesse sur rail.", wp('Records du monde de vitesse ferroviaire')),
    (19239, CF, 'Le Shinkansen', '1964-10-01', None, False, 3, False, "Premier train à grande vitesse du monde, entre Tokyo et Osaka, juste avant les Jeux de Tokyo.", wp('Shinkansen')),
    (19240, CF, 'Fin de la vapeur en Grande-Bretagne', '1968-08-11', None, False, 1, False, "Dernier train à vapeur du réseau national britannique.", wp('Fifteen Guinea Special')),
    (19241, CF, 'Le RER', '1977-12-08', None, False, 1, False, "Les lignes de banlieue traversent Paris : ouverture du réseau express régional.", wp("Réseau express régional d'Île-de-France")),
    (19242, CF, 'Le TGV', '1981-09-27', None, False, 3, False, "Premier service commercial entre Paris et Lyon.", wp('TGV')),
    (19243, CF, "L'AVE espagnol", '1992-04-21', None, False, 1, False, "Première ligne à grande vitesse d'Espagne, Madrid–Séville, pour l'Exposition universelle.", wp('AVE')),
    (19244, CF, "L'Eurostar", '1994-11-14', None, False, 2, False, "Premiers trains commerciaux entre Paris, Londres et Bruxelles par le tunnel sous la Manche.", wp('Eurostar')),
    (19245, CF, 'Le Maglev de Shanghai', '2004', None, False, 1, False, "Premier train à sustentation magnétique à grande vitesse en service commercial, à 431 km/h.", wp('Transrapid de Shanghai')),
    (19246, CF, 'Le train du Tibet', '2006-07-01', None, False, 1, False, "Ligne Qinghai–Tibet, la plus haute du monde, à plus de 5 000 m.", wp('Ligne Qinghai-Tibet')),
    (19247, CF, 'Record du monde à 574,8 km/h', '2007-04-03', None, False, 2, False, "Une rame TGV spéciale bat le record de vitesse sur rail, sur la LGV Est.", wp('Records du monde de vitesse ferroviaire')),
    (19248, CF, 'Catastrophe de Lac-Mégantic', '2013-07-06', None, False, 1, False, "Un train de pétrole sans conducteur déraille et explose au Québec : 47 morts.", wp('Accident ferroviaire de Lac-Mégantic')),
    (19249, CF, 'Tunnel de base du Saint-Gothard', '2016-06-01', None, False, 2, False, "57 km sous les Alpes : le plus long tunnel ferroviaire du monde.", wp('Tunnel de base du Saint-Gothard')),
    (19250, CF, 'Concurrence sur les TGV', '2021-12-18', None, False, 1, False, "Les trains italiens Frecciarossa relient Paris et Lyon : fin du monopole de la SNCF sur la grande vitesse.", wp('Frecciarossa')),
]

NOUVELLES_FAMILLES_CF = {CF: 'tec'}

PAYS_CF = """
19201 GR|19202 DE|19203 GB|19204 GB|19205 FR|19206 GB|19207 GB|19208 FR|19209 BE|19210 DE|19211 FR|19212 GB|19213 FR
19214 FR|19215 IN|19216 PA|19217 GB|19218 US|19219 US|19220 JP|19221 BE|19222 DE|19223 IN|19224 CH|19225 FR,TR|19226 CA
19227 RU|19228 FR|19229 US|19230 SA|19231 CN|19232 CH|19233 FR|19234 FR|19235 RU|19236 FR|19237 GB|19238 FR|19239 JP
19240 GB|19241 FR|19242 FR|19243 ES|19244 FR,GB|19245 CN|19246 CN|19247 FR|19248 CA|19249 CH|19250 FR,IT
"""
