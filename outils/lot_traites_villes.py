# Grands traités et fondation des villes (lots 56 et 57)
TRA = 'Grands traités'

LOT_TRA = [
    (10201, TRA, 'Traité de Qadesh', '-1259', None, True, 2, False, 'Paix entre Ramsès II et les Hittites : le plus ancien traité de paix dont on garde le texte.', 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20de%20Qadesh'),
    (10202, TRA, 'Traité de Verdun', '843-08', None, False, 2, False, "Les petits-fils de Charlemagne se partagent l'empire : naissance des futures France et Allemagne.", 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20de%20Verdun'),
    (10203, TRA, 'Concordat de Worms', '1122-09-23', None, False, 1, False, "Fin de la querelle des Investitures entre le pape et l'empereur.", 'u:https://fr.wikipedia.org/w/index.php?search=Concordat%20de%20Worms'),
    (10204, TRA, 'Traité de Troyes', '1420-05-21', None, False, 2, False, "Le roi d'Angleterre devient héritier du trône de France ; Jeanne d'Arc combattra ce traité.", 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20de%20Troyes'),
    (10205, TRA, 'Traité de Tordesillas', '1494-06-07', None, False, 2, False, "L'Espagne et le Portugal se partagent le monde à découvrir.", 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20de%20Tordesillas'),
    (10206, TRA, "Paix d'Augsbourg", '1555-09-25', None, False, 1, False, 'Chaque prince allemand choisit la religion de ses sujets.', 'u:https://fr.wikipedia.org/w/index.php?search=Paix%20d%27Augsbourg'),
    (10207, TRA, 'Traité des Pyrénées', '1659-11-07', None, False, 2, False, "Paix entre la France et l'Espagne ; le Roussillon devient français.", 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20des%20Pyr%C3%A9n%C3%A9es'),
    (10208, TRA, "Traités d'Utrecht", '1713-04-11', None, False, 2, False, "Fin de la guerre de Succession d'Espagne ; un Bourbon garde le trône espagnol.", 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9s%20d%27Utrecht'),
    (10209, TRA, 'Traité de Paris de 1763', '1763-02-10', None, False, 2, False, 'Fin de la guerre de Sept Ans : la France perd le Canada.', 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20de%20Paris%20%281763%29'),
    (10210, TRA, 'Traité de Paris de 1783', '1783-09-03', None, False, 2, False, "Le Royaume-Uni reconnaît l'indépendance des États-Unis.", 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20de%20Paris%20%281783%29'),
    (10211, TRA, 'Vente de la Louisiane', '1803-04-30', None, False, 2, False, 'Napoléon vend la Louisiane aux États-Unis, qui doublent de taille.', 'u:https://fr.wikipedia.org/w/index.php?search=Vente%20de%20la%20Louisiane'),
    (10212, TRA, 'Congrès de Vienne', '1814-09', '1815-06-09', False, 3, False, "Les vainqueurs de Napoléon redessinent l'Europe.", 'u:https://fr.wikipedia.org/w/index.php?search=Congr%C3%A8s%20de%20Vienne'),
    (10213, TRA, 'Traité de Nankin', '1842-08-29', None, False, 2, False, "Après la guerre de l'opium, la Chine cède Hong Kong au Royaume-Uni.", 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20de%20Nankin'),
    (10214, TRA, 'Traité de Francfort', '1871-05-10', None, False, 2, False, "La France cède l'Alsace et une partie de la Lorraine à l'Allemagne.", 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20de%20Francfort'),
    (10215, TRA, 'Conférence de Berlin', '1884-11-15', '1885-02-26', False, 2, False, "Les puissances européennes fixent les règles du partage de l'Afrique.", 'u:https://fr.wikipedia.org/w/index.php?search=Conf%C3%A9rence%20de%20Berlin'),
    (10216, TRA, 'Entente cordiale', '1904-04-08', None, False, 2, False, 'Rapprochement de la France et du Royaume-Uni.', 'u:https://fr.wikipedia.org/w/index.php?search=Entente%20cordiale'),
    (10217, TRA, 'Traité de Brest-Litovsk', '1918-03-03', None, False, 2, False, 'La Russie bolchevique sort de la guerre en cédant de vastes territoires.', 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20de%20Brest-Litovsk'),
    (10218, TRA, 'Traité de Lausanne', '1923-07-24', None, False, 1, False, 'Fixe les frontières de la Turquie moderne.', 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20de%20Lausanne'),
    (10219, TRA, 'Pacte Briand-Kellogg', '1928-08-27', None, False, 1, False, 'Soixante pays renoncent à la guerre… onze ans avant la Seconde Guerre mondiale.', 'u:https://fr.wikipedia.org/w/index.php?search=Pacte%20Briand-Kellogg'),
    (10220, TRA, 'Pacte germano-soviétique', '1939-08-23', None, False, 3, False, "Hitler et Staline se partagent l'Europe de l'Est ; la guerre éclate une semaine plus tard.", 'u:https://fr.wikipedia.org/w/index.php?search=Pacte%20germano-sovi%C3%A9tique'),
    (10221, TRA, 'Charte des Nations unies', '1945-06-26', None, False, 3, False, "Signée à San Francisco : naissance de l'ONU.", 'u:https://fr.wikipedia.org/w/index.php?search=Charte%20des%20Nations%20unies'),
    (10222, TRA, "Traité de l'Atlantique Nord", '1949-04-04', None, False, 2, False, "Création de l'OTAN.", 'u:https://fr.wikipedia.org/w/index.php?search=Organisation%20du%20trait%C3%A9%20de%20l%27Atlantique%20nord'),
    (10223, TRA, 'Traité de Paris : la CECA', '1951-04-18', None, False, 2, False, "Six pays mettent en commun charbon et acier : première étape de l'Europe unie.", 'u:https://fr.wikipedia.org/w/index.php?search=Communaut%C3%A9%20europ%C3%A9enne%20du%20charbon%20et%20de%20l%27acier'),
    (10224, TRA, 'Traités de Rome', '1957-03-25', None, False, 3, False, 'Naissance de la Communauté économique européenne.', 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9s%20de%20Rome'),
    (10225, TRA, "Traité de l'Élysée", '1963-01-22', None, False, 2, False, 'De Gaulle et Adenauer scellent la réconciliation franco-allemande.', 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20de%20l%27%C3%89lys%C3%A9e'),
    (10226, TRA, 'Traité de non-prolifération nucléaire', '1968-07-01', None, False, 2, False, "Limite la diffusion de l'arme atomique.", 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20sur%20la%20non-prolif%C3%A9ration%20des%20armes%20nucl%C3%A9aires'),
    (10227, TRA, 'Accords de Camp David', '1978-09-17', None, False, 2, False, "L'Égypte et Israël font la paix sous l'égide des États-Unis.", 'u:https://fr.wikipedia.org/w/index.php?search=Accords%20de%20Camp%20David'),
    (10228, TRA, 'Accords de Schengen', '1985-06-14', None, False, 2, False, 'Suppression progressive des contrôles aux frontières intérieures.', 'u:https://fr.wikipedia.org/w/index.php?search=Accords%20de%20Schengen'),
    (10229, TRA, 'Traité de Maastricht', '1992-02-07', None, False, 3, False, "Naissance de l'Union européenne et prévision de l'euro.", 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20de%20Maastricht'),
    (10230, TRA, "Accords d'Oslo", '1993-09-13', None, False, 2, False, 'Poignée de main Rabin-Arafat à la Maison-Blanche.', 'u:https://fr.wikipedia.org/w/index.php?search=Accords%20d%27Oslo'),
    (10231, TRA, 'Accords de Dayton', '1995-12-14', None, False, 1, False, 'Fin de la guerre de Bosnie ; signés à Paris.', 'u:https://fr.wikipedia.org/w/index.php?search=Accords%20de%20Dayton'),
    (10232, TRA, 'Accord de Paris sur le climat', '2015-12-12', None, False, 2, False, 'Objectif : limiter le réchauffement bien en dessous de 2 °C.', 'u:https://fr.wikipedia.org/w/index.php?search=Accord%20de%20Paris%20sur%20le%20climat'),
]

VIL = 'Fondation des villes'

LOT_VIL = [
    (10301, VIL, 'Jéricho', '-9000', None, True, 2, False, 'Parmi les plus anciennes villes habitées du monde.', 'u:https://fr.wikipedia.org/w/index.php?search=J%C3%A9richo'),
    (10302, VIL, 'Uruk', '-4000', None, True, 2, False, "Grande cité de Mésopotamie où naît l'écriture.", 'u:https://fr.wikipedia.org/w/index.php?search=Uruk'),
    (10303, VIL, 'Fondation de Carthage', '-814', None, True, 2, False, 'Selon la tradition, fondée par des Phéniciens de Tyr.', 'u:https://fr.wikipedia.org/w/index.php?search=Carthage'),
    (10304, VIL, 'Fondation de Rome', '-753-04-21', None, True, 3, False, "Date légendaire : Romulus trace l'enceinte de la ville.", 'u:https://fr.wikipedia.org/w/index.php?search=Fondation%20de%20Rome'),
    (10305, VIL, 'Fondation de Marseille', '-600', None, True, 2, False, 'Des Grecs de Phocée fondent Massalia : la plus ancienne ville de France.', 'u:https://fr.wikipedia.org/w/index.php?search=Massalia'),
    (10306, VIL, "Fondation d'Alexandrie", '-331', None, False, 2, False, 'Alexandre le Grand fonde la ville de la Bibliothèque et du Phare.', 'u:https://fr.wikipedia.org/w/index.php?search=Alexandrie'),
    (10307, VIL, 'Fondation de Lyon', '-43', None, False, 1, False, 'Colonie romaine de Lugdunum, future capitale des Gaules.', 'u:https://fr.wikipedia.org/w/index.php?search=Lugdunum'),
    (10308, VIL, 'Fondation de Londres', '47', None, True, 1, False, 'Les Romains fondent Londinium au bord de la Tamise.', 'u:https://fr.wikipedia.org/w/index.php?search=Londinium'),
    (10309, VIL, 'Fondation de Constantinople', '330-05-11', None, False, 3, False, "Constantin fait de Byzance la nouvelle capitale de l'Empire.", 'u:https://fr.wikipedia.org/w/index.php?search=Constantinople'),
    (10310, VIL, 'Fondation de Bagdad', '762', None, False, 2, False, 'Capitale ronde des califes abbassides.', 'u:https://fr.wikipedia.org/w/index.php?search=Bagdad'),
    (10311, VIL, 'Fondation de Kyoto', '794', None, False, 1, False, 'Heian-kyō devient la capitale impériale du Japon pour mille ans.', 'u:https://fr.wikipedia.org/w/index.php?search=Kyoto'),
    (10312, VIL, 'Fondation du Caire', '969', None, False, 1, False, "Les Fatimides fondent la ville près de l'ancienne Fustat.", 'u:https://fr.wikipedia.org/w/index.php?search=Le%20Caire'),
    (10313, VIL, 'Première mention de Moscou', '1147', None, False, 1, False, 'Simple fort de bois, future capitale de la Russie.', 'u:https://fr.wikipedia.org/w/index.php?search=Moscou'),
    (10314, VIL, 'Pékin, capitale de Kubilai Khan', '1267', None, False, 1, False, 'La ville de Dadu, ancêtre de Pékin.', 'u:https://fr.wikipedia.org/w/index.php?search=Khanbalik'),
    (10315, VIL, 'Fondation de Tenochtitlan', '1325', None, True, 2, False, "Capitale aztèque sur un lac, aujourd'hui Mexico.", 'u:https://fr.wikipedia.org/w/index.php?search=Tenochtitlan'),
    (10316, VIL, 'Fondation de Québec', '1608-07-03', None, False, 2, False, 'Samuel de Champlain fonde la ville.', 'u:https://fr.wikipedia.org/w/index.php?search=Qu%C3%A9bec%20%28ville%29'),
    (10317, VIL, 'La Nouvelle-Amsterdam', '1625', None, True, 2, False, "Comptoir hollandais sur l'île de Manhattan, devenu New York en 1664.", 'u:https://fr.wikipedia.org/w/index.php?search=La%20Nouvelle-Amsterdam'),
    (10318, VIL, 'Fondation de Montréal', '1642-05-17', None, False, 1, False, 'Ville-Marie, fondée par Maisonneuve et Jeanne Mance.', 'u:https://fr.wikipedia.org/w/index.php?search=Montr%C3%A9al'),
    (10319, VIL, 'Fondation de Saint-Pétersbourg', '1703-05-27', None, False, 2, False, "Pierre le Grand bâtit sa capitale ouverte sur l'Europe.", 'u:https://fr.wikipedia.org/w/index.php?search=Saint-P%C3%A9tersbourg'),
    (10320, VIL, 'Fondation de La Nouvelle-Orléans', '1718', None, False, 1, False, "Ville française nommée en l'honneur du duc d'Orléans.", 'u:https://fr.wikipedia.org/w/index.php?search=La%20Nouvelle-Orl%C3%A9ans'),
    (10321, VIL, 'Fondation de Sydney', '1788-01-26', None, False, 2, False, 'Arrivée de la première flotte de bagnards britanniques.', 'u:https://fr.wikipedia.org/w/index.php?search=Sydney'),
    (10322, VIL, 'Choix du site de Washington', '1790-07-16', None, False, 1, False, 'Le Congrès décide de créer une capitale sur le Potomac.', 'u:https://fr.wikipedia.org/w/index.php?search=Washington%20%28district%20de%20Columbia%29'),
    (10323, VIL, 'Fondation de Singapour', '1819-02-06', None, False, 1, False, 'Stamford Raffles y établit un comptoir britannique.', 'u:https://fr.wikipedia.org/w/index.php?search=Singapour'),
    (10324, VIL, 'Fondation de Tel Aviv', '1909-04-11', None, False, 1, False, 'Quartier juif créé près de Jaffa, devenu une grande ville.', 'u:https://fr.wikipedia.org/w/index.php?search=Tel%20Aviv-Jaffa'),
    (10325, VIL, 'Fondation de Canberra', '1913-03-12', None, False, 1, False, 'Capitale fédérale australienne, créée de toutes pièces.', 'u:https://fr.wikipedia.org/w/index.php?search=Canberra'),
    (10326, VIL, 'Inauguration de Brasília', '1960-04-21', None, False, 2, False, 'Capitale nouvelle du Brésil, dessinée par Lúcio Costa et Oscar Niemeyer.', 'u:https://fr.wikipedia.org/w/index.php?search=Bras%C3%ADlia'),
]

NOUVELLES_FAMILLES_TVI = {TRA: 'pol', VIL: 'rep'}

PAYS_TVI = """
10201 EG,TR|10202 FR|10203 DE|10204 FR|10205 ES,PT|10206 DE|10207 FR,ES|10208 NL|10209 FR,GB|10210 FR,US,GB|10211 US,FR|10212 AT|10213 CN,GB|10214 DE,FR|10215 DE|10216 FR,GB|10217 RU,DE|10218 CH,TR|10219 FR,US|10220 DE,RU|10221 US|10222 US|10223 FR|10224 IT|10225 FR,DE|10226 US,RU,GB|10227 EG,IL,US|10228 LU|10229 NL|10230 IL,US|10231 BA,FR|10232 FR|10301 PS|10302 IQ|10303 TN|10304 IT|10305 FR|10306 EG|10307 FR|10308 GB|10309 TR|10310 IQ|10311 JP|10312 EG|10313 RU|10314 CN|10315 MX|10316 CA|10317 US|10318 CA|10319 RU|10320 US|10321 AU|10322 US|10323 SG|10324 IL|10325 AU|10326 BR
"""
