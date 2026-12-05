# Grandes expositions d'art, Châteaux (lots 94 et 95)
EXA = "Grandes expositions d'art"
CHA = 'Châteaux célèbres'

LOT_EXA = [
    (14001, EXA, 'Salon des refusés', '1863-05-15', None, False, 2, False, "Napoléon III permet d'exposer les œuvres rejetées par le Salon officiel ; Le Déjeuner sur l'herbe fait scandale.", 'u:https://fr.wikipedia.org/w/index.php?search=Salon%20des%20refus%C3%A9s'),
    (14002, EXA, 'Première exposition impressionniste', '1874-04-15', None, False, 3, False, "Dans l'ancien atelier de Nadar ; Impression, soleil levant de Monet donne son nom au mouvement.", 'u:https://fr.wikipedia.org/w/index.php?search=Exposition%20impressionniste%20de%201874'),
    (14003, EXA, 'Première Biennale de Venise', '1895-04-30', None, False, 2, False, "La plus ancienne grande exposition internationale d'art contemporain.", 'u:https://fr.wikipedia.org/w/index.php?search=Biennale%20de%20Venise'),
    (14004, EXA, "La « cage aux fauves » du Salon d'automne", '1905-10-18', None, False, 2, False, 'Matisse, Derain et Vlaminck exposent des couleurs violentes : un critique les traite de « fauves ».', 'u:https://fr.wikipedia.org/w/index.php?search=Salon%20d%27automne'),
    (14005, EXA, 'Armory Show', '1913-02-17', None, False, 2, False, "À New York, l'art moderne européen choque le public américain ; le Nu descendant un escalier de Duchamp fait scandale.", 'u:https://fr.wikipedia.org/w/index.php?search=Armory%20Show'),
    (14006, EXA, 'Exposition « Art dégénéré »', '1937-07-19', None, False, 2, False, "À Munich, les nazis exposent pour la ridiculiser l'avant-garde qu'ils ont saisie dans les musées.", 'u:https://fr.wikipedia.org/w/index.php?search=Art%20d%C3%A9g%C3%A9n%C3%A9r%C3%A9'),
    (14007, EXA, 'Exposition internationale du surréalisme', '1938-01-17', None, False, 1, False, 'À Paris, Duchamp transforme la galerie en grotte obscure, avec le taxi pluvieux de Dalí.', 'u:https://fr.wikipedia.org/w/index.php?search=Exposition%20internationale%20du%20surr%C3%A9alisme'),
    (14008, EXA, 'Première documenta', '1955-07-15', None, False, 1, False, "À Kassel, l'Allemagne réhabilite l'art moderne interdit par les nazis.", 'u:https://fr.wikipedia.org/w/index.php?search=Documenta'),
    (14009, EXA, 'La Joconde aux États-Unis', '1963-01-08', None, False, 1, False, "Prêtée par la France, elle est exposée à Washington puis à New York devant plus d'un million de visiteurs.", 'u:https://fr.wikipedia.org/w/index.php?search=La%20Joconde'),
    (14010, EXA, 'Toutânkhamon au Petit Palais', '1967-02-17', None, False, 2, False, 'Plus de 1,2 million de visiteurs se pressent à Paris pour le trésor du pharaon.', 'u:https://fr.wikipedia.org/w/index.php?search=Tout%C3%A2nkhamon'),
    (14011, EXA, 'Christo emballe le Pont-Neuf', '1985-09-22', None, False, 1, False, 'Pendant deux semaines, le plus vieux pont de Paris est recouvert de toile dorée.', 'u:https://fr.wikipedia.org/w/index.php?search=Christo%20et%20Jeanne-Claude'),
    (14012, EXA, 'Exposition « Sensation »', '1997-09-18', None, False, 1, False, 'À la Royal Academy de Londres, les jeunes artistes britanniques choquent, dont Damien Hirst et son requin.', 'u:https://fr.wikipedia.org/w/index.php?search=Sensation%20%28exposition%29'),
    (14013, EXA, 'Rétrospective Vermeer à Amsterdam', '2023-02-10', None, False, 1, False, 'Vingt-huit tableaux réunis au Rijksmuseum ; tous les billets sont vendus en quelques jours.', 'u:https://fr.wikipedia.org/w/index.php?search=Johannes%20Vermeer'),
    (14014, EXA, "L'Arc de triomphe empaqueté", '2021-09-18', None, False, 1, False, 'Projet posthume de Christo, réalisé un an après sa mort.', 'u:https://fr.wikipedia.org/w/index.php?search=L%27Arc%20de%20triomphe%2C%20empaquet%C3%A9'),
]

LOT_CHA = [
    (14101, CHA, 'Château de Prague', '880', None, True, 2, False, 'Ensemble fortifié fondé au IXe siècle, siège des rois de Bohême puis des présidents tchèques.', 'u:https://fr.wikipedia.org/w/index.php?search=Ch%C3%A2teau%20de%20Prague'),
    (14102, CHA, 'Château de Windsor', '1070', None, True, 2, False, 'Fondé par Guillaume le Conquérant, toujours une résidence de la famille royale britannique.', 'u:https://fr.wikipedia.org/w/index.php?search=Ch%C3%A2teau%20de%20Windsor'),
    (14103, CHA, "Château d'Édimbourg", '1100', None, True, 1, False, "Forteresse dressée sur un rocher volcanique, symbole de l'Écosse. Date approximative.", 'u:https://fr.wikipedia.org/w/index.php?search=Ch%C3%A2teau%20d%27%C3%89dimbourg'),
    (14104, CHA, 'Krak des Chevaliers', '1142', None, False, 2, False, 'Confiée aux Hospitaliers, la forteresse des croisés en Syrie devient la plus célèbre de leurs places fortes.', 'u:https://fr.wikipedia.org/w/index.php?search=Krak%20des%20Chevaliers'),
    (14105, CHA, 'Château de Malbork', '1274', None, False, 1, False, 'Forteresse de brique des chevaliers Teutoniques, en Pologne.', 'u:https://fr.wikipedia.org/w/index.php?search=Ch%C3%A2teau%20de%20Malbork'),
    (14106, CHA, 'Château de Bran', '1388', None, False, 1, False, 'Forteresse de Transylvanie associée, sans preuve historique, au comte Dracula.', 'u:https://fr.wikipedia.org/w/index.php?search=Ch%C3%A2teau%20de%20Bran'),
    (14107, CHA, 'Château de Chenonceau', '1513', None, False, 2, False, 'Le « château des Dames » enjambe le Cher grâce à la galerie voulue par Catherine de Médicis.', 'u:https://fr.wikipedia.org/w/index.php?search=Ch%C3%A2teau%20de%20Chenonceau'),
    (14108, CHA, 'Château de Fontainebleau', '1528', None, False, 2, False, 'François Ier fait rebâtir le vieux château royal ; Napoléon y fera ses adieux à la Garde.', 'u:https://fr.wikipedia.org/w/index.php?search=Ch%C3%A2teau%20de%20Fontainebleau'),
    (14109, CHA, 'Château de Himeji', '1609', None, False, 2, False, 'Le « château du Héron blanc », le mieux conservé des châteaux féodaux du Japon.', 'u:https://fr.wikipedia.org/w/index.php?search=Ch%C3%A2teau%20de%20Himeji'),
    (14110, CHA, 'Restauration de la cité de Carcassonne', '1853', None, False, 1, False, 'Viollet-le-Duc commence à restaurer, et à réinventer, les remparts médiévaux.', 'u:https://fr.wikipedia.org/w/index.php?search=Cit%C3%A9%20de%20Carcassonne'),
    (14111, CHA, 'Château de Pierrefonds', '1857', None, False, 1, False, "Napoléon III confie à Viollet-le-Duc la reconstruction d'un château fort en ruine.", 'u:https://fr.wikipedia.org/w/index.php?search=Ch%C3%A2teau%20de%20Pierrefonds'),
    (14112, CHA, 'Château de Chantilly', '1875', None, False, 1, False, "Le duc d'Aumale reconstruit le château pour ses collections, léguées à l'Institut de France.", 'u:https://fr.wikipedia.org/w/index.php?search=Ch%C3%A2teau%20de%20Chantilly'),
    (14113, CHA, 'Château de Peleș', '1883', None, False, 1, False, "Résidence d'été des rois de Roumanie dans les Carpates.", 'u:https://fr.wikipedia.org/w/index.php?search=Ch%C3%A2teau%20de%20Pele%C8%99'),
    (14114, CHA, 'Château Frontenac', '1893-12-18', None, False, 1, False, 'Hôtel en forme de château qui domine la ville de Québec.', 'u:https://fr.wikipedia.org/w/index.php?search=Ch%C3%A2teau%20Frontenac'),
    (14115, CHA, 'Chantier de Guédelon', '1997', None, False, 1, False, 'En Bourgogne, on construit un château fort avec les techniques du XIIIe siècle.', 'u:https://fr.wikipedia.org/w/index.php?search=Ch%C3%A2teau%20de%20Gu%C3%A9delon'),
]

NOUVELLES_FAMILLES_EXC = {EXA: 'art', CHA: 'art'}

PAYS_EXC = """
14001 FR|14002 FR|14003 IT|14004 FR|14005 US|14006 DE|14007 FR|14008 DE|14009 US,FR|14010 FR,EG|14011 FR|14012 GB|14013 NL|14014 FR|14101 CZ|14102 GB|14103 GB|14104 SY|14105 PL|14106 RO|14107 FR|14108 FR|14109 JP|14110 FR|14111 FR|14112 FR|14113 RO|14114 CA|14115 FR|
"""
