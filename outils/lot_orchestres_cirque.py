# Chefs d'orchestre et orchestres (12 fiches avant ce lot) et Cirque et funambules (14 fiches).
# Dates vérifiées une à une sur le web (Wikipédia, Britannica, Universalis, sites des orchestres, Vie publique).
# Numéros 22490 et suivants.
from urllib.parse import quote

CO = "Chefs d'orchestre et orchestres"
CI = 'Cirque et funambules'


def rech(terme):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(terme)


LOT_OCI = [
    # Chefs d'orchestre
    (22490, CO, 'Hans von Bülow', '1830-01-08', '1894-02-12', False, 2, True, "Pianiste et chef allemand, créateur de Tristan et Isolde de Wagner ; il fait de l'orchestre de Meiningen puis de la Philharmonie de Berlin des modèles. Mort au Caire en tournée.", rech('Hans von Bülow')),
    (22491, CO, 'Bruno Walter', '1876-09-15', '1962-02-17', False, 2, True, "Disciple et ami de Mahler, dont il crée Le Chant de la Terre ; chassé d'Allemagne par les nazis, il finit sa carrière aux États-Unis.", rech('Bruno Walter')),
    (22492, CO, 'Leopold Stokowski', '1882-04-18', '1977-09-13', False, 2, True, "Né à Londres, chef de l'Orchestre de Philadelphie pendant plus de vingt ans ; il dirige la musique du Fantasia de Disney.", rech('Leopold Stokowski')),
    (22493, CO, 'Charles Munch', '1891-09-26', '1968-11-06', False, 2, True, "Alsacien, chef de l'Orchestre symphonique de Boston, puis premier chef de l'Orchestre de Paris ; il meurt pendant la première tournée américaine de l'orchestre.", rech('Charles Munch')),
    (22494, CO, 'Evgueni Mravinski', '1903-06-04', '1988-01-19', False, 1, True, "Chef de l'Orchestre philharmonique de Léningrad pendant cinquante ans ; il crée plusieurs symphonies de Chostakovitch.", rech('Evgueni Mravinski')),
    (22495, CO, 'Zubin Mehta', '1936-04-29', 'en cours', False, 1, True, "Né à Bombay, chef de l'Orchestre philharmonique d'Israël pendant un demi-siècle et des philharmonies de Los Angeles et de New York.", rech('Zubin Mehta')),
    (22496, CO, 'Riccardo Muti', '1941-07-28', 'en cours', False, 1, True, "Napolitain, directeur musical de la Scala de Milan à partir de 1986, puis de l'Orchestre symphonique de Chicago.", rech('Riccardo Muti')),
    (22497, CO, 'Daniel Barenboim', '1942-11-15', 'en cours', False, 2, True, "Pianiste et chef né à Buenos Aires ; chef de l'Orchestre de Paris de 1975 à 1989, il fonde avec Edward Said un orchestre de jeunes Israéliens et Arabes.", rech('Daniel Barenboim')),
    (22498, CO, 'Simon Rattle', '1955-01-19', 'en cours', False, 1, True, "Il fait de l'orchestre de Birmingham un orchestre de premier plan, puis dirige la Philharmonie de Berlin de 2002 à 2018.", rech('Simon Rattle')),
    (22499, CO, 'Marin Alsop', '1956-10-16', 'en cours', False, 1, True, "Première femme à diriger un grand orchestre américain, à Baltimore en 2007, puis la dernière soirée des Proms de Londres le 7 septembre 2013.", rech('Marin Alsop')),
    (22500, CO, 'Gustavo Dudamel', '1981-01-26', 'en cours', False, 1, True, "Formé par El Sistema au Venezuela, chef de l'Orchestre Simón Bolívar, puis longtemps de la Philharmonie de Los Angeles.", rech('Gustavo Dudamel')),
    # Orchestres
    (22501, CO, 'Premier concert du Philharmonique de New York', '1842-12-07', None, False, 1, False, "Plus ancien orchestre des États-Unis : soixante-trois musiciens jouent la Cinquième de Beethoven devant six cents personnes.", rech('Orchestre philharmonique de New York')),
    (22502, CO, "Premier concert de l'Orchestre symphonique de Londres", '1904-06-09', None, False, 1, False, "Premier orchestre britannique appartenant à ses musiciens, dirigé ce soir-là par Hans Richter.", rech('London Symphony Orchestra')),
    (22503, CO, "Premier concert de l'Orchestre de Paris", '1967-11-14', None, False, 1, False, "Au théâtre des Champs-Élysées, sous la direction de Charles Munch : la Symphonie fantastique de Berlioz et La Mer de Debussy.", rech('Orchestre de Paris')),
    (22504, CO, 'El Sistema', '1975', None, False, 2, False, "Au Venezuela, José Antonio Abreu crée un réseau d'orchestres de jeunes, ouvert aux enfants pauvres ; il est imité dans le monde entier.", rech('El Sistema')),
    (22505, CO, "Création du West-Eastern Divan Orchestra", '1999', None, False, 1, False, "Daniel Barenboim et Edward Said réunissent à Weimar de jeunes musiciens israéliens, palestiniens et arabes.", rech('West-Eastern Divan Orchestra')),
    # Cirque
    (22506, CI, 'Joseph Grimaldi', '1778-12-18', '1837-05-31', False, 2, True, "Le clown le plus populaire de l'Angleterre de la Régence ; il invente le clown au visage blanc, qu'on appelle « Joey » en son honneur.", rech('Joseph Grimaldi')),
    (22507, CI, 'Karl Wallenda', '1905-01-21', '1978-03-22', False, 1, True, "Fondateur de la troupe de funambules des Flying Wallendas ; il meurt à 73 ans en tombant d'un fil tendu entre deux hôtels de San Juan, à Porto Rico.", rech('Karl Wallenda')),
    (22508, CI, 'Oleg Popov', '1930-07-31', '2016-11-02', False, 2, True, "« Le clown soleil » du cirque de Moscou, à la casquette à carreaux. Mort en tournée à Rostov-sur-le-Don. Certaines sources le font naître le 3 juillet.", rech('Oleg Popov')),
    (22509, CI, 'Premier spectacle des frères Ringling', '1884-05-19', None, False, 1, False, "À Baraboo, dans le Wisconsin, cinq frères ouvrent un petit cirque ; ils rachètent Barnum & Bailey en 1907.", rech('Ringling Brothers')),
    (22510, CI, 'Le cirque Medrano', '1897', None, False, 1, False, "À Montmartre, le cirque Fernando prend le nom de son clown Medrano ; Toulouse-Lautrec, Degas et Picasso viennent y dessiner.", rech('Cirque Medrano')),
    (22511, CI, 'Premier festival du cirque de Monte-Carlo', '1974', None, False, 1, False, "Créé par le prince Rainier III ; son Clown d'or devient la plus haute récompense du cirque.", rech('Festival international du cirque de Monte-Carlo')),
    (22512, CI, "École du cirque d'Annie Fratellini", '1974', None, False, 1, False, "Annie Fratellini et Pierre Étaix ouvrent l'une des premières écoles de cirque à ceux qui ne sont pas nés dans une famille de cirque.", rech('Académie Fratellini')),
    (22513, CI, 'Centre national des arts du cirque', '1985', None, False, 1, False, "École supérieure créée par l'État à Châlons-en-Champagne ; elle forme les artistes du « nouveau cirque ».", rech('Centre national des arts du cirque')),
    (22514, CI, 'Nik Wallenda au-dessus des chutes du Niagara', '2012-06-15', None, False, 1, False, "Arrière-petit-fils de Karl Wallenda, il est le premier à traverser sur un fil directement au-dessus des chutes, des États-Unis au Canada.", rech('Nik Wallenda')),
    (22515, CI, 'Fin des animaux sauvages dans les cirques itinérants', '2021-11-30', None, False, 1, False, "La loi contre la maltraitance animale interdit les nouvelles acquisitions dès décembre 2023 et les spectacles d'animaux sauvages des cirques itinérants à partir du 1er décembre 2028.", 'u:https://www.vie-publique.fr/loi/278249-loi-2021-lutte-contre-la-maltraitance-animale'),
]


PAYS_OCI = """
22490 DE|22491 DE,US|22492 GB,US|22493 FR,US|22494 RU|22495 IN|22496 IT|22497 AR,IL|22498 GB|22499 US|22500 VE|22501 US|22502 GB|22503 FR|22504 VE|22505 DE|22506 GB|22507 DE,US|22508 RU|22509 US|22510 FR|22511 MC|22512 FR|22513 FR|22514 US,CA|22515 FR
"""
