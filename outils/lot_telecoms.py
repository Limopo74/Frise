# Télécommunications (rubrique 27 du tableau des 100 catégories) : messages à distance, télégraphe, téléphone, radio, satellites, mobiles.
# ARPANET, le courriel, le Minitel, le Web, le SMS et l'iPhone sont dans Informatique. Sources : Wikipédia en français.
# Numéros 19501 et suivants.
from urllib.parse import quote

TC = 'Télécommunications'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_TC = [
    (19501, TC, 'Les relais royaux perses', '-500', None, True, 2, False, "Des cavaliers se relaient sur la route royale : un message traverse l'empire en une semaine.", wp('Route royale perse')),
    (19502, TC, 'Les torches de Polybe', '-150', None, True, 1, False, "L'historien grec décrit un code où chaque lettre est signalée par des torches.", wp('Carré de Polybe')),
    (19503, TC, 'Le télégraphe de Chappe', '1794-08-15', None, False, 3, False, "Un message de tours en tours annonce à Paris la reprise du Quesnoy, en moins d'une heure.", wp('Télégraphe Chappe')),
    (19504, TC, 'Le télégraphe électrique anglais', '1837-06-12', None, False, 2, False, "Cooke et Wheatstone brevètent un télégraphe à aiguilles, installé le long des voies ferrées.", wp('Télégraphe électrique')),
    (19505, TC, 'Le timbre-poste', '1840-05-06', None, False, 2, False, "Le Penny Black : on paie d'avance un prix unique, partout au Royaume-Uni.", wp('Penny Black')),
    (19506, TC, 'Le fax de Bain', '1843-05-27', None, False, 1, False, "L'Écossais Alexander Bain brevète un appareil pour transmettre des images par fil.", wp('Télécopie')),
    (19507, TC, 'Le message de Morse', '1844-05-24', None, False, 3, False, "« What hath God wrought » : premier message en morse de Washington à Baltimore.", wp('Code Morse international')),
    (19508, TC, 'Les pigeons de Reuter', '1850', None, False, 1, False, "Paul Julius Reuter fait voler les cours de Bourse par pigeons là où le télégraphe s'arrête.", wp('Paul Julius Reuter')),
    (19509, TC, 'Câble sous la Manche', '1851-11-13', None, False, 1, False, "Premier câble télégraphique sous-marin durable, entre Douvres et Calais.", wp('Câble sous-marin')),
    (19510, TC, "Création de l'UIT", '1865-05-17', None, False, 1, False, "À Paris, vingt pays fondent l'Union télégraphique, aujourd'hui la plus ancienne agence de l'ONU.", wp('Union internationale des télécommunications')),
    (19511, TC, 'Câble transatlantique', '1866-07-27', None, False, 3, False, "Le Great Eastern pose un câble durable : l'Europe et l'Amérique se parlent en quelques minutes.", wp('Câble transatlantique')),
    (19512, TC, 'Le téléphone', '1876-03-10', None, False, 4, False, "« Monsieur Watson, venez ici » : Graham Bell fait sa première conversation, trois jours après son brevet.", wp('Téléphone')),
    (19513, TC, 'Premier central téléphonique', '1878-01-28', None, False, 1, False, "À New Haven, une opératrice relie 21 abonnés.", wp('Central téléphonique')),
    (19514, TC, 'Le téléphone à Paris', '1879', None, False, 1, False, "Premier réseau parisien ; les « demoiselles du téléphone » passent les appels.", wp('Demoiselles du téléphone')),
    (19515, TC, 'Le théâtrophone', '1881', None, False, 1, False, "À l'Exposition d'électricité, on écoute l'Opéra au téléphone, en stéréo.", wp('Théâtrophone')),
    (19516, TC, 'Les ondes de Hertz', '1887', None, False, 2, False, "Heinrich Hertz produit et détecte des ondes électromagnétiques : base de la radio.", wp('Heinrich Hertz')),
    (19517, TC, 'Le cohéreur de Branly', '1890', None, False, 1, False, "Édouard Branly invente le premier détecteur d'ondes radio.", wp('Édouard Branly')),
    (19518, TC, 'Le téléphone automatique', '1891', None, False, 1, False, "Almon Strowger, croque-mort, invente le commutateur automatique pour se passer des opératrices.", wp('Almon Strowger')),
    (19519, TC, 'La radio de Popov', '1895-05-07', None, False, 1, False, "À Saint-Pétersbourg, Alexandre Popov présente un récepteur d'orages ; le 7 mai est le jour de la radio en Russie.", wp('Alexandre Popov')),
    (19520, TC, "Marconi traverse l'Atlantique", '1901-12-12', None, False, 3, False, "Le signal « S » en morse part des Cornouailles et arrive à Terre-Neuve.", wp('Guglielmo Marconi')),
    (19521, TC, 'Première émission de voix et de musique', '1906-12-21', None, False, 2, False, "Reginald Fessenden transmet voix et musique par radio devant témoins ; sa célèbre émission de Noël, trois jours plus tard, n'est pas prouvée.", wp('Reginald Fessenden')),
    (19522, TC, 'Le bélinographe', '1907', None, False, 1, False, "Édouard Belin transmet des photos par fil ; les journaux s'en serviront.", wp('Bélinographe')),
    (19523, TC, 'Le SOS du Titanic', '1912-04-15', None, False, 2, False, "Les appels radio du paquebot font venir le Carpathia ; la radio devient obligatoire en mer.", wp('Naufrage du Titanic')),
    (19524, TC, 'Première radio commerciale', '1920-11-02', None, False, 2, False, "KDKA, à Pittsburgh, annonce en direct les résultats de l'élection présidentielle.", wp('KDKA (AM)')),
    (19525, TC, 'Radio Tour Eiffel', '1921-12-24', None, False, 1, False, "Première émission de radio publique en France.", wp('Radio Tour Eiffel')),
    (19526, TC, 'Le téléphone entre Londres et New York', '1927-01-07', None, False, 1, False, "Premier service de téléphone transatlantique, par radio : trois minutes coûtent une fortune.", wp('Câble transatlantique')),
    (19527, TC, "Le brevet d'Hedy Lamarr", '1942-08-11', None, False, 2, False, "L'actrice et un compositeur inventent les sauts de fréquence, ancêtre du Wi-Fi et du Bluetooth.", wp('Hedy Lamarr')),
    (19528, TC, 'Câble téléphonique TAT-1', '1956-09-25', None, False, 1, False, "Premier câble téléphonique sous l'Atlantique : 36 conversations à la fois.", wp('TAT-1')),
    (19529, TC, 'Telstar', '1962-07-10', None, False, 2, False, "Premier satellite de télécommunications actif : la télévision traverse l'Atlantique en direct.", wp('Telstar 1')),
    (19530, TC, 'Le visiophone', '1964-04-20', None, False, 1, False, "À la Foire internationale de New York, AT&T présente le Picturephone ; il ne se vendra pas.", wp('Visiophone')),
    (19531, TC, 'Early Bird', '1965-04-06', None, False, 1, False, "Premier satellite commercial en orbite géostationnaire.", wp('Intelsat I')),
    (19532, TC, 'La fibre optique', '1966', None, False, 2, False, "Charles Kao montre que la lumière peut transporter les télécommunications dans du verre pur ; prix Nobel 2009.", wp('Fibre optique')),
    (19533, TC, 'Premier appel avec un portable', '1973-04-03', None, False, 3, False, "Dans une rue de New York, Martin Cooper, de Motorola, appelle son concurrent.", wp('Téléphone mobile')),
    (19534, TC, 'Premier réseau de téléphones mobiles', '1979-12', None, False, 1, False, "NTT ouvre à Tokyo le premier réseau cellulaire, pour les voitures.", wp('Réseau de téléphonie mobile')),
    (19535, TC, 'Câble en fibre optique TAT-8', '1988-12-14', None, False, 1, False, "Premier câble transatlantique à fibre optique, entre les États-Unis, la France et le Royaume-Uni.", wp('TAT-8')),
    (19536, TC, 'Premier appel GSM', '1991-07-01', None, False, 2, False, "En Finlande : la norme européenne de téléphone mobile numérique fera le tour du monde.", wp('Global System for Mobile Communications')),
    (19537, TC, 'Itinéris, le portable en France', '1992-07-01', None, False, 1, False, "France Télécom ouvre le premier réseau GSM français.", wp('Orange (entreprise)')),
    (19538, TC, 'Numéros à dix chiffres', '1996-10-18', None, False, 1, False, "En France, tous les numéros passent à dix chiffres, commençant par 01 à 05.", wp('Plan de numérotation téléphonique en France')),
    (19539, TC, 'Le Wi-Fi', '1997', None, False, 2, False, "Première norme de réseau sans fil, la 802.11.", wp('Wi-Fi')),
    (19540, TC, 'Le Bluetooth', '1998', None, False, 1, False, "Norme née en Suède, nommée d'après un roi viking.", wp('Bluetooth')),
    (19541, TC, 'Les téléphones satellites Iridium', '1998-11-01', None, False, 1, False, "66 satellites pour téléphoner de partout ; l'entreprise fait faillite l'année suivante.", wp('Iridium (constellation de satellites)')),
    (19542, TC, 'La 3G', '2001-10-01', None, False, 1, False, "Au Japon, NTT Docomo ouvre le premier réseau mobile pour l'Internet.", wp('3G')),
    (19543, TC, 'Skype', '2003-08-29', None, False, 1, False, "Créé par des Estoniens et un Suédois, il rend les appels sur Internet gratuits.", wp('Skype')),
    (19544, TC, 'Android', '2008-09-23', None, False, 2, False, "Premier téléphone sous le système de Google, aujourd'hui le plus répandu au monde.", wp('Android')),
    (19545, TC, 'WhatsApp', '2009', None, False, 1, False, "Messagerie gratuite qui remplace le SMS dans une grande partie du monde.", wp('WhatsApp')),
    (19546, TC, 'La 4G', '2009-12-14', None, False, 1, False, "Premiers réseaux 4G commerciaux, à Stockholm et Oslo.", wp('4G')),
    (19547, TC, 'Fin du Minitel', '2012-06-30', None, False, 1, False, "France Télécom coupe le service après trente ans.", wp('Minitel')),
    (19548, TC, 'Fin du télégramme en France', '2018-04-30', None, False, 1, False, "La Poste arrête ce service né avec le télégraphe électrique.", wp('Télégramme')),
    (19549, TC, 'La 5G', '2019-04-03', None, False, 1, False, "La Corée du Sud ouvre le premier réseau 5G national.", wp('5G')),
    (19550, TC, 'Starlink', '2019-05-24', None, False, 2, False, "SpaceX lance ses premiers satellites pour l'Internet depuis l'espace ; des milliers suivront.", wp('Starlink')),
]

NOUVELLES_FAMILLES_TC = {TC: 'tec'}

PAYS_TC = """
19501 IR|19502 GR|19503 FR|19504 GB|19505 GB|19506 GB|19507 US|19508 DE|19509 FR,GB|19510 FR|19511 GB,US|19512 US
19513 US|19514 FR|19515 FR|19516 DE|19517 FR|19518 US|19519 RU|19520 GB,CA|19521 US|19522 FR|19523 GB|19524 US|19525 FR
19526 US,GB|19527 US|19528 US,GB|19529 US|19530 US|19531 US|19532 GB|19533 US|19534 JP|19535 US,FR,GB|19536 FI|19537 FR
19538 FR|19539 US|19540 SE|19541 US|19542 JP|19543 EE|19544 US|19545 US|19546 SE|19547 FR|19548 FR|19549 KR|19550 US
"""
