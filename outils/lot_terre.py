# Sciences de la Terre (rubrique 17 du tableau des 100 catégories) : géologie, météorologie, océans, climat, en points.
# Les éruptions et séismes meurtriers sont dans Catastrophes naturelles. Sources : Wikipédia en français.
# Numéros 19001 et suivants (bloc choisi loin des lots de l'autre conversation).
from urllib.parse import quote

ST = 'Sciences de la Terre'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_TE = [
    (19001, ST, 'Le sismoscope de Zhang Heng', '132', None, False, 2, False, "Un vase de bronze où une bille tombe dans la gueule d'un crapaud pour signaler un séisme lointain.", wp('Zhang Heng')),
    (19002, ST, 'Shen Kuo et les fossiles', '1088', None, False, 1, False, "Le savant chinois comprend que des montagnes portant des coquillages étaient sous la mer.", wp('Shen Kuo')),
    (19003, ST, 'De re metallica', '1556', None, False, 1, False, "Georg Agricola décrit les mines, les minerais et les roches : le premier traité de géologie appliquée.", wp('De re metallica')),
    (19004, ST, 'Le baromètre de Torricelli', '1643', None, False, 2, False, "Un tube de mercure mesure le poids de l'air : on pourra prévoir le temps.", wp('Baromètre')),
    (19005, ST, 'Sténon et les couches de roches', '1669', None, False, 2, False, "Les couches du bas sont les plus anciennes : base de la stratigraphie.", wp('Nicolas Sténon')),
    (19006, ST, 'Carte des vents de Halley', '1686', None, False, 1, False, "Première carte météorologique : les alizés et les moussons.", wp('Edmond Halley')),
    (19007, ST, 'Hadley explique les alizés', '1735', None, False, 1, False, "George Hadley montre le rôle de la rotation de la Terre dans les vents.", wp('Cellule de Hadley')),
    (19008, ST, 'Carte du Gulf Stream', '1770', None, False, 1, False, "Benjamin Franklin, chef des postes, fait cartographier ce courant chaud qui ralentit les navires.", wp('Gulf Stream')),
    (19009, ST, "Desmarest et les volcans d'Auvergne", '1774', None, False, 1, False, "Il prouve que le basalte vient de volcans éteints.", wp('Nicolas Desmarest')),
    (19010, ST, 'Buffon et l\'âge de la Terre', '1778', None, False, 2, False, "Dans Les Époques de la nature, il estime la Terre à 75 000 ans, bien plus que la Bible.", wp('Les Époques de la nature')),
    (19011, ST, 'Hutton et le temps profond', '1785-03-07', None, False, 2, False, "James Hutton voit dans les roches « aucune trace de commencement, aucune perspective de fin ».", wp('James Hutton')),
    (19012, ST, 'Échelle de Beaufort', '1805', None, False, 1, False, "L'amiral anglais classe la force du vent de 0 à 12 d'après l'état de la mer.", wp('Échelle de Beaufort')),
    (19013, ST, 'Première carte géologique d\'un pays', '1815', None, False, 2, False, "William Smith cartographie les roches de l'Angleterre et du pays de Galles.", wp('William Smith (géologue)')),
    (19014, ST, "L'effet de serre", '1824', None, False, 2, False, "Joseph Fourier comprend que l'atmosphère garde la chaleur de la Terre.", wp('Effet de serre')),
    (19015, ST, 'Principes de géologie de Lyell', '1830', None, False, 2, False, "Les mêmes lentes forces qu'aujourd'hui ont façonné la Terre ; Darwin l'emporte sur le Beagle.", wp('Charles Lyell')),
    (19016, ST, 'Agassiz et les glaciations', '1837-07-24', None, False, 2, False, "À Neuchâtel, il annonce que de grands glaciers ont couvert l'Europe.", wp('Louis Agassiz')),
    (19017, ST, 'Observatoire du Vésuve', '1841', None, False, 1, False, "Premier observatoire au monde consacré à un volcan.", wp('Observatoire du Vésuve')),
    (19018, ST, 'Maury cartographie les océans', '1855', None, False, 1, False, "Matthew Maury publie la première océanographie, à partir des journaux de bord.", wp('Matthew Fontaine Maury')),
    (19019, ST, 'Le Verrier et le réseau météo', '1855', None, False, 2, False, "Après une tempête qui coule la flotte en Crimée, il relie les observatoires par télégraphe pour suivre le temps.", wp('Urbain Le Verrier')),
    (19020, ST, 'Tyndall et les gaz à effet de serre', '1859', None, False, 1, False, "Il mesure que la vapeur d'eau et le gaz carbonique retiennent la chaleur.", wp('John Tyndall')),
    (19021, ST, "L'expédition du Challenger", '1872-12-21', '1876-05-24', False, 3, False, "Tour du monde scientifique qui fonde l'océanographie : 4 700 espèces nouvelles, la fosse des Mariannes repérée.", wp('Expédition Challenger')),
    (19022, ST, 'Bureau central météorologique', '1878', None, False, 1, False, "Ancêtre de Météo-France.", wp('Bureau central météorologique')),
    (19023, ST, 'Le sismographe de Milne', '1880', None, False, 1, False, "Au Japon, John Milne met au point un sismographe pratique.", wp('John Milne')),
    (19024, ST, 'Arrhenius et le réchauffement', '1896', None, False, 2, False, "Il calcule qu'un doublement du gaz carbonique réchaufferait la Terre de plusieurs degrés.", wp('Svante Arrhenius')),
    (19025, ST, 'Découverte du noyau terrestre', '1906', None, False, 1, False, "Richard Oldham le déduit de la façon dont les ondes des séismes traversent la Terre.", wp('Noyau terrestre')),
    (19026, ST, 'Datation par la radioactivité', '1907', None, False, 2, False, "Bertram Boltwood date des roches de plus d'un milliard d'années.", wp('Datation radiométrique')),
    (19027, ST, 'Discontinuité de Mohorovičić', '1909', None, False, 1, False, "Le Croate découvre la limite entre la croûte et le manteau terrestres.", wp('Discontinuité de Mohorovičić')),
    (19028, ST, 'Wegener présente la dérive des continents', '1912-01-06', None, False, 3, False, "Les continents ont formé un seul bloc, la Pangée ; on ne le croit pas.", wp('Dérive des continents')),
    (19029, ST, "La couche d'ozone", '1913', None, False, 1, False, "Charles Fabry et Henri Buisson mesurent l'ozone en haute atmosphère, qui filtre les ultraviolets.", wp("Couche d'ozone")),
    (19030, ST, 'Échelle de Richter', '1935', None, False, 2, False, "Charles Richter mesure la force des séismes.", wp('Échelle de Richter')),
    (19031, ST, 'Inge Lehmann et la graine', '1936', None, False, 1, False, "La sismologue danoise découvre que le noyau terrestre a un cœur solide.", wp('Inge Lehmann')),
    (19032, ST, 'Cycles de Milanković', '1941', None, False, 1, False, "Les variations de l'orbite terrestre expliquent les âges glaciaires.", wp('Paramètres de Milanković')),
    (19033, ST, 'Datation au carbone 14', '1949', None, False, 2, False, "Willard Libby date les restes organiques jusqu'à environ 50 000 ans.", wp('Datation par le carbone 14')),
    (19034, ST, 'Centre d\'alerte aux tsunamis', '1949', None, False, 1, False, "Les États-Unis créent à Hawaï le premier système d'alerte, après un tsunami meurtrier.", wp('Pacific Tsunami Warning Center')),
    (19035, ST, 'Première prévision par ordinateur', '1950', None, False, 1, False, "Sur l'ENIAC, une équipe de Princeton calcule une prévision météo de 24 heures.", wp('Prévision numérique du temps')),
    (19036, ST, 'Des prénoms pour les ouragans', '1953', None, False, 1, False, "Les services américains leur donnent des prénoms pour éviter les confusions.", wp('Nom des cyclones tropicaux')),
    (19037, ST, "L'âge de la Terre", '1956', None, False, 3, False, "Clair Patterson date la Terre à 4,55 milliards d'années grâce aux météorites.", wp('Âge de la Terre')),
    (19038, ST, 'Année géophysique internationale', '1957-07-01', '1958-12-31', False, 2, False, "67 pays étudient ensemble la Terre, les pôles et l'atmosphère.", wp('Année géophysique internationale')),
    (19039, ST, 'Carte des fonds de l\'Atlantique', '1957', None, False, 2, False, "Marie Tharp et Bruce Heezen révèlent une immense chaîne de montagnes sous-marine.", wp('Marie Tharp')),
    (19040, ST, 'La courbe de Keeling', '1958-03', None, False, 2, False, "Au Mauna Loa, Charles Keeling mesure chaque jour le gaz carbonique de l'air : il ne cesse de monter.", wp('Courbe de Keeling')),
    (19041, ST, 'TIROS-1, premier satellite météo', '1960-04-01', None, False, 1, False, "Il envoie les premières images des nuages vus de l'espace.", wp('TIROS-1')),
    (19042, ST, "L'effet papillon", '1963', None, False, 2, False, "Edward Lorenz montre qu'une infime différence change complètement la météo à long terme.", wp('Effet papillon')),
    (19043, ST, 'La tectonique des plaques', '1968', None, False, 3, False, "Xavier Le Pichon et d'autres décrivent la surface de la Terre en grandes plaques qui bougent : Wegener avait raison.", wp('Tectonique des plaques')),
    (19044, ST, 'Forage sg-3 de Kola', '1970-05-24', '1992', False, 1, False, "Les Soviétiques creusent le trou le plus profond du monde : 12 262 m.", wp('Forage sg-3 de Kola')),
    (19045, ST, 'Sources hydrothermales', '1977', None, False, 2, False, "Le sous-marin Alvin découvre, au large des Galápagos, une vie foisonnante sans lumière du Soleil.", wp('Source hydrothermale')),
    (19046, ST, 'Un astéroïde a tué les dinosaures', '1980-06-06', None, False, 3, False, "Les Alvarez trouvent une couche riche en iridium : trace d'un impact géant il y a 66 millions d'années.", wp('Extinction Crétacé-Paléogène')),
    (19047, ST, 'Création du GIEC', '1988', None, False, 2, False, "Groupe d'experts de l'ONU chargé de faire le point sur le changement climatique.", wp("Groupe d'experts intergouvernemental sur l'évolution du climat")),
    (19048, ST, 'Protocole de Kyoto', '1997-12-11', None, False, 2, False, "Premier accord où des pays riches s'engagent à réduire leurs émissions de gaz à effet de serre.", wp('Protocole de Kyoto')),
    (19049, ST, 'Les glaces de Vostok', '1999', None, False, 1, False, "Des carottes de glace de l'Antarctique racontent 420 000 ans de climat.", wp('Carotte de glace de Vostok')),
    (19050, ST, "L'Anthropocène", '2000', None, False, 2, False, "Paul Crutzen propose ce nom pour une époque où l'humanité transforme la planète.", wp('Anthropocène')),
]

NOUVELLES_FAMILLES_TE = {ST: 'sci'}

PAYS_TE = """
19001 CN|19002 CN|19003 DE|19004 IT|19005 DK|19006 GB|19007 GB|19008 US|19009 FR|19010 FR|19011 GB|19012 GB|19013 GB
19014 FR|19015 GB|19016 CH|19017 IT|19018 US|19019 FR|19020 GB|19021 GB|19022 FR|19023 JP|19024 SE|19025 GB|19026 US
19027 HR|19028 DE|19029 FR|19030 US|19031 DK|19032 RS|19033 US|19034 US|19035 US|19036 US|19037 US|19039 US|19040 US
19041 US|19042 US|19043 FR|19044 RU|19045 US|19046 US|19047 CH|19048 JP|19049 FR,RU|19050 NL
"""
