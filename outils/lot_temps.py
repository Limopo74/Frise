# Mesure du temps (rubrique 19 du tableau des 100 catégories) : calendriers, horloges, heures légales, en points.
# Les montres sont dans Montres célèbres, l'horloge à pendule dans Inventions. Sources : Wikipédia en français.
# Numéros 19101 et suivants.
from urllib.parse import quote

MT = 'Mesure du temps'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_MT = [
    (19101, MT, 'Calendrier égyptien de 365 jours', '-2800', None, True, 3, False, "Douze mois de 30 jours plus cinq jours ajoutés, réglés sur la crue du Nil.", wp('Calendrier égyptien')),
    (19102, MT, 'Le jour de 24 heures', '-1500', None, True, 2, False, "Les Égyptiens divisent la nuit en douze heures repérées par les étoiles, puis le jour aussi.", wp('Heure (temps)')),
    (19103, MT, 'Les premiers cadrans solaires', '-1500', None, True, 2, False, "En Égypte, une ombre sur des graduations donne l'heure.", wp('Cadran solaire')),
    (19104, MT, 'La clepsydre', '-1400', None, True, 2, False, "Une horloge à eau qui se vide peu à peu ; la plus ancienne connue vient de Karnak.", wp('Clepsydre')),
    (19105, MT, 'La semaine de sept jours', '-600', None, True, 2, False, "Les Babyloniens donnent aux jours les noms des sept astres visibles ; la Bible fixe le repos du septième.", wp('Semaine')),
    (19106, MT, 'La clepsydre de Ctésibios', '-250', None, True, 1, False, "À Alexandrie, une horloge à eau à niveau constant, avec une aiguille et des automates.", wp('Ctésibios')),
    (19107, MT, 'Calendrier Taichu en Chine', '-104', None, False, 1, False, "L'empereur Wu des Han fait réformer le calendrier luni-solaire chinois.", wp('Calendrier chinois')),
    (19108, MT, 'Le calendrier julien', '-45-01-01', None, False, 3, False, "Jules César impose une année de 365 jours avec un jour de plus tous les quatre ans.", wp('Calendrier julien')),
    (19109, MT, 'Le calendrier hébraïque fixé', '359', None, True, 1, False, "Selon la tradition, Hillel II publie les règles de calcul du calendrier juif.", wp('Calendrier hébraïque')),
    (19110, MT, "L'ère chrétienne", '525', None, False, 3, False, "Le moine Denys le Petit compte les années à partir de la naissance supposée de Jésus.", wp('Anno Domini')),
    (19111, MT, "L'Hégire, an 1 musulman", '622-07-16', None, False, 3, False, "Le départ de Mahomet de La Mecque vers Médine devient le début du calendrier musulman.", wp('Calendrier hégirien')),
    (19112, MT, 'Le calendrier d\'Omar Khayyam', '1079', None, False, 1, False, "Le poète et savant persan calcule une année d'une précision supérieure au futur calendrier grégorien.", wp('Calendrier persan')),
    (19113, MT, "L'horloge astronomique de Su Song", '1088', None, False, 2, False, "Une tour de dix mètres à Kaifeng, mue par une roue à eau, avec un mécanisme d'échappement.", wp('Su Song')),
    (19114, MT, "L'horloge éléphant d'al-Jazari", '1206', None, False, 1, False, "L'ingénieur décrit des horloges à eau à automates, dont un éléphant qui sonne les demi-heures.", wp('Al-Jazari')),
    (19115, MT, 'Les premières horloges mécaniques', '1280', None, True, 3, False, "Dans les monastères et les villes d'Europe, des poids et un échappement font avancer les roues.", wp('Horloge mécanique')),
    (19116, MT, 'Le sablier', '1338', None, True, 1, False, "Première image connue, sur une fresque de Sienne ; les marins s'en servent pour mesurer la vitesse.", wp('Sablier')),
    (19117, MT, "L'horloge du Palais à Paris", '1370', None, False, 1, False, "Charles V fait installer la première horloge publique de Paris, sur la tour de la Conciergerie.", wp('Tour de l\'Horloge (Paris)')),
    (19118, MT, "L'horloge astronomique de Prague", '1410', None, False, 2, False, "La plus ancienne horloge astronomique encore en marche, avec ses apôtres qui défilent.", wp('Horloge astronomique de Prague')),
    (19119, MT, 'La Pierre du Soleil aztèque', '1479', None, True, 1, False, "Disque de pierre sculpté du calendrier aztèque, retrouvé à Mexico en 1790.", wp('Pierre du Soleil')),
    (19120, MT, "L'année commence le 1er janvier", '1564', None, False, 2, False, "L'édit de Roussillon de Charles IX fixe le début de l'année au 1er janvier en France.", wp('Édit de Roussillon')),
    (19121, MT, "Horloge astronomique de Strasbourg", '1574', None, False, 1, False, "Deuxième horloge de la cathédrale ; Jean-Baptiste Schwilgué la refera au XIXe siècle.", wp('Horloge astronomique de Strasbourg')),
    (19122, MT, 'Le calendrier grégorien', '1582-10-15', None, False, 4, False, "Le pape Grégoire XIII supprime dix jours : on passe du jeudi 4 au vendredi 15 octobre.", wp('Calendrier grégorien')),
    (19123, MT, 'Galilée et le pendule', '1602', None, False, 2, False, "Il constate qu'un pendule bat toujours au même rythme, quelle que soit l'amplitude.", wp('Pendule simple')),
    (19124, MT, 'Le spiral réglant', '1675', None, False, 1, False, "Huygens dote les montres d'un ressort en spirale : elles deviennent précises.", wp('Spiral (horlogerie)')),
    (19125, MT, 'Le prix de la longitude', '1714-07-08', None, False, 2, False, "Le Parlement britannique promet une fortune à qui saura trouver la longitude en mer.", wp('Longitude Act')),
    (19126, MT, 'La Grande-Bretagne passe au calendrier grégorien', '1752-09-14', None, False, 1, False, "On saute du 2 au 14 septembre ; certains réclament leurs onze jours.", wp('Calendar (New Style) Act 1750')),
    (19127, MT, 'Le chronomètre H4 de Harrison', '1761', None, False, 3, False, "Pendant un voyage vers la Jamaïque, la montre de John Harrison ne perd que quelques secondes : la longitude est trouvée.", wp('John Harrison')),
    (19128, MT, 'Le chronomètre de Pierre Le Roy', '1766', None, False, 1, False, "L'horloger français présente une montre marine qui annonce les chronomètres modernes.", wp('Pierre Le Roy')),
    (19129, MT, 'Le calendrier républicain', '1793-11-24', '1805-12-31', False, 2, False, "Des mois aux noms de saisons (vendémiaire, thermidor…) et des semaines de dix jours ; Napoléon l'abolit.", wp('Calendrier républicain')),
    (19130, MT, 'La boule horaire de Greenwich', '1833', None, False, 1, False, "Chaque jour à 13 heures, une boule tombe d'un mât pour que les navires règlent leurs chronomètres.", wp('Boule horaire')),
    (19131, MT, "L'heure des chemins de fer", '1840-11', None, False, 2, False, "Une compagnie anglaise impose la même heure, celle de Londres, dans toutes ses gares.", wp('Heure des chemins de fer')),
    (19132, MT, 'Big Ben sonne', '1859-05-31', None, False, 2, False, "L'horloge du palais de Westminster commence à marquer l'heure.", wp('Big Ben')),
    (19133, MT, "L'heure normale en Amérique du Nord", '1883-11-18', None, False, 1, False, "Les chemins de fer découpent les États-Unis et le Canada en fuseaux horaires.", wp('Heure normale')),
    (19134, MT, 'Conférence internationale du méridien', '1884-10-22', None, False, 3, False, "À Washington, 25 pays choisissent Greenwich comme méridien d'origine ; la France s'abstient.", wp('Conférence internationale du méridien')),
    (19135, MT, "L'heure de Paris pour toute la France", '1891-03-15', None, False, 1, False, "Une loi impose l'heure de Paris partout ; jusque-là, chaque ville vivait à son heure solaire.", wp('Heure en France')),
    (19136, MT, 'Le signal horaire de la tour Eiffel', '1910-05-23', None, False, 1, False, "La tour envoie l'heure par radio aux navires et aux observatoires.", wp('Tour Eiffel')),
    (19137, MT, "La France à l'heure de Greenwich", '1911-03-09', None, False, 1, False, "Une loi recule l'heure de Paris de 9 minutes et 21 secondes.", wp('Heure en France')),
    (19138, MT, "Première heure d'été", '1916-04-30', None, False, 2, False, "L'Allemagne avance les horloges pour économiser le charbon pendant la guerre ; la France suit en juin.", wp("Heure d'été")),
    (19139, MT, 'La Russie adopte le calendrier grégorien', '1918-02-14', None, False, 1, False, "Le lendemain du 31 janvier est le 14 février : la révolution « d'Octobre » tombe désormais en novembre.", wp('Calendrier grégorien')),
    (19140, MT, "L'horloge à quartz", '1927', None, False, 2, False, "Warren Marrison, aux laboratoires Bell, fait battre le temps par un cristal de quartz.", wp('Horloge à quartz')),
    (19141, MT, "L'horloge parlante", '1933-02-14', None, False, 1, False, "À Paris, l'Observatoire met en service la première horloge parlante au monde.", wp('Horloge parlante')),
    (19142, MT, 'Un seul fuseau horaire pour la Chine', '1949', None, False, 1, False, "Toute la Chine vit à l'heure de Pékin, même à 4 000 km à l'ouest.", wp('Heure en Chine')),
    (19143, MT, "L'horloge atomique", '1955', None, False, 3, False, "Louis Essen fait fonctionner la première horloge au césium, en Angleterre.", wp('Horloge atomique')),
    (19144, MT, 'La seconde définie par l\'atome', '1967-10-13', None, False, 2, False, "La seconde n'est plus une fraction du jour mais 9 192 631 770 oscillations du césium.", wp('Seconde (temps)')),
    (19145, MT, 'Temps universel coordonné', '1972-01-01', None, False, 2, False, "L'UTC devient l'heure mondiale de référence ; la première seconde intercalaire est ajoutée le 30 juin.", wp('Temps universel coordonné')),
    (19146, MT, "Retour de l'heure d'été en France", '1976-03-28', None, False, 1, False, "Après le choc pétrolier, la France change à nouveau d'heure deux fois par an.", wp("Heure d'été")),
    (19147, MT, 'Le GPS', '1978', None, False, 2, False, "Premier satellite du système américain, dont chaque satellite porte des horloges atomiques.", wp('Global Positioning System')),
    (19148, MT, 'Samoa saute un jour', '2011-12-30', None, False, 1, False, "Pour se rapprocher de l'Australie, l'archipel passe de l'autre côté de la ligne de changement de date : le 30 décembre n'existe pas.", wp('Ligne de changement de date')),
    (19149, MT, 'Fin du 13e baktun maya', '2012-12-21', None, False, 1, False, "Un cycle du calendrier maya s'achève ; certains annonçaient la fin du monde.", wp('Phénomène 2012')),
    (19150, MT, 'Fin des secondes intercalaires', '2022-11-18', None, False, 1, False, "Les pays du Bureau des poids et mesures décident de les abandonner d'ici 2035.", wp('Seconde intercalaire')),
]

NOUVELLES_FAMILLES_MT = {MT: 'sci'}

PAYS_MT = """
19101 EG|19102 EG|19103 EG|19104 EG|19105 IQ|19106 EG|19107 CN|19108 IT|19109 IL|19110 IT|19111 SA|19112 IR|19113 CN
19114 TR|19116 IT|19117 FR|19118 CZ|19119 MX|19120 FR|19121 FR|19122 IT|19123 IT|19124 NL|19125 GB|19126 GB|19127 GB
19128 FR|19129 FR|19130 GB|19131 GB|19132 GB|19133 US,CA|19134 US|19135 FR|19136 FR|19137 FR|19138 DE|19139 RU|19140 US
19141 FR|19142 CN|19143 GB|19144 FR|19145 FR|19146 FR|19147 US|19148 WS|19149 MX|19150 FR
"""
