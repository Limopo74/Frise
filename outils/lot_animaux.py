# Animaux domestiques (rubrique 88 du tableau des 100 catégories, famille Vie quotidienne).
# Déjà ailleurs : chèvres, moutons et cheval (Agriculture), Laïka (Conquête spatiale), Dolly (Biologie),
# vaccin contre la rage (Grandes épidémies), pigeons de Reuter (Télécommunications). Numéros 20801 et suivants.
from urllib.parse import quote

AD = 'Animaux domestiques'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_AD = [
    (20801, AD, 'Le chien de Bonn-Oberkassel', '-12000', None, True, 3, False, "Il y a 14 000 ans, un chiot malade, soigné des semaines, est enterré avec deux humains : la plus ancienne tombe connue de chien domestique.", wp('Sépulture de Bonn-Oberkassel')),
    (20802, AD, 'Les bovins domestiqués', '-8500', None, True, 2, False, "Au Proche-Orient, l'aurochs sauvage devient la vache : lait, viande et force de travail.", wp('Domestication des bovins')),
    (20803, AD, 'Le porc domestiqué', '-8500', None, True, 2, False, "En Anatolie, le sanglier devient cochon ; la Chine le domestique de son côté.", wp('Cochon domestique')),
    (20804, AD, 'Le chat de Shillourokambos', '-7500', None, True, 2, False, "À Chypre, un chat est enterré près d'un humain : il vit déjà avec les premiers paysans.", wp('Domestication du chat')),
    (20805, AD, "L'âne domestiqué", '-5000', None, True, 2, False, "En Afrique de l'Est, l'âne sauvage devient bête de somme ; il porte les marchandises de l'Égypte.", wp('Âne')),
    (20806, AD, "Le cochon d'Inde", '-5000', None, True, 1, False, "Dans les Andes, on l'élève pour sa viande ; l'Europe en fera un animal de compagnie.", wp("Cochon d'Inde")),
    (20807, AD, 'Le lama et l\'alpaga', '-4000', None, True, 1, False, "Dans les Andes, le lama porte les charges et l'alpaga donne sa laine.", wp('Lama (animal)')),
    (20808, AD, "L'apiculture en Égypte", '-2400', None, True, 1, False, "Un relief du temple solaire de Niouserrê montre déjà des apiculteurs et leurs ruches.", wp('Apiculture')),
    (20809, AD, 'La poule domestiquée', '-1500', None, True, 2, False, "En Asie du Sud-Est, le coq doré sauvage devient poule de basse-cour, puis gagne le monde.", wp('Poule domestique')),
    (20810, AD, 'Les chats sacrés de Bubastis', '-950', None, True, 2, False, "En Égypte, la déesse Bastet a une tête de chat ; des milliers de chats sont momifiés.", wp('Bastet')),
    (20811, AD, '« Cave canem » à Pompéi', '79', None, False, 1, False, "L'éruption fige une mosaïque de chien enchaîné : « Attention au chien ».", wp('Cave canem')),
    (20812, AD, 'Le poisson rouge', '1000', None, True, 1, False, "En Chine, sous les Song, on élève des carpes dorées dans des bassins.", wp('Poisson rouge')),
    (20813, AD, 'Le Livre de chasse de Gaston Phébus', '1387', None, False, 1, False, "Le comte de Foix décrit les races de chiens et la façon d'en prendre soin.", wp('Livre de chasse')),
    (20814, AD, 'La chatte de Montaigne', '1580', None, False, 1, False, "Dans les Essais, il se demande si sa chatte ne se joue pas de lui plus qu'il ne se joue d'elle.", wp('Apologie de Raymond Sebond')),
    (20815, AD, 'Le Chat botté', '1697', None, False, 1, False, "Perrault publie le conte d'un chat rusé qui fait la fortune de son maître.", wp('Le Maître chat ou le Chat botté')),
    (20816, AD, 'La première école vétérinaire', '1761', None, False, 2, False, "Claude Bourgelat l'ouvre à Lyon, la première au monde ; Alfort suit en 1765.", wp('École nationale vétérinaire de Lyon')),
    (20817, AD, 'Barry, le chien du Grand-Saint-Bernard', '1800', '1814', False, 1, False, "Ce chien de l'hospice aurait sauvé une quarantaine de personnes dans la neige.", wp('Barry (chien)')),
    (20818, AD, 'La première société protectrice des animaux', '1824-06-16', None, False, 2, False, "À Londres, la future RSPCA défend les chevaux de trait et le bétail maltraités.", wp('Royal Society for the Prevention of Cruelty to Animals')),
    (20819, AD, 'La SPA', '1845-12-02', None, False, 2, False, "La Société protectrice des animaux est fondée à Paris.", wp('Société protectrice des animaux')),
    (20820, AD, 'La loi Grammont', '1850-07-02', None, False, 2, False, "Première loi française punissant les mauvais traitements infligés en public aux animaux.", wp('Loi Grammont')),
    (20821, AD, 'La perruche ondulée en Europe', '1840', None, False, 1, False, "Le naturaliste John Gould rapporte d'Australie des perruches vivantes.", wp('Perruche ondulée')),
    (20822, AD, 'Greyfriars Bobby', '1858', '1872', False, 1, False, "À Édimbourg, un terrier veille quatorze ans sur la tombe de son maître.", wp('Greyfriars Bobby')),
    (20823, AD, 'La première exposition canine', '1859-06-28', None, False, 1, False, "À Newcastle, des chiens de chasse sont jugés : naissance des concours de races.", wp('Exposition canine')),
    (20824, AD, 'Les biscuits pour chiens', '1860', None, True, 1, False, "James Spratt vend à Londres la première nourriture industrielle pour chiens.", wp('Aliment pour chien')),
    (20825, AD, 'Darwin et les animaux domestiques', '1868', None, False, 2, False, "Il montre que l'élevage sélectif transforme les espèces, comme la sélection naturelle.", wp('De la variation des animaux et des plantes sous l\'action de la domestication')),
    (20826, AD, 'La première exposition féline', '1871-07-13', None, False, 1, False, "Harrison Weir réunit au Crystal Palace de Londres des chats de race.", wp('Harrison Weir')),
    (20827, AD, 'Crufts', '1891', None, False, 1, False, "Charles Cruft organise à Londres l'exposition canine qui deviendra la plus grande du monde.", wp('Crufts')),
    (20828, AD, "Le cimetière des chiens d'Asnières", '1899', None, False, 1, False, "Marguerite Durand et Georges Harmois fondent l'un des premiers cimetières animaliers.", wp("Cimetière des Chiens d'Asnières-sur-Seine")),
    (20829, AD, 'Les chiens de police de Gand', '1899', None, False, 1, False, "La police belge dresse des chiens pour les patrouilles de nuit ; l'idée se répand.", wp('Chien policier')),
    (20830, AD, "La première école de chiens guides", '1916-08', None, False, 2, False, "À Oldenbourg, on dresse des chiens pour guider les soldats rendus aveugles par la guerre.", wp("Chien guide d'aveugle")),
    (20831, AD, 'Stubby, chien de guerre', '1918', None, False, 1, False, "Ce chien des tranchées prévient les soldats américains des attaques au gaz.", wp('Sergeant Stubby')),
    (20832, AD, 'Le pigeon Cher Ami', '1918-10-04', None, False, 1, False, "Blessé, il aurait porté le message qui sauve le « bataillon perdu » en Argonne ; les archives laissent un doute.", wp('Cher Ami')),
    (20833, AD, 'Rintintin', '1918-09-15', None, False, 2, False, "Un soldat américain recueille un chiot en Lorraine ; il deviendra une star d'Hollywood.", wp('Rintintin')),
    (20834, AD, 'Balto et la course du sérum', '1925-02-02', None, False, 2, False, "Des attelages de chiens apportent à Nome, en Alaska, le sérum contre la diphtérie.", wp('Course au sérum vers Nome de 1925')),
    (20835, AD, 'Le hamster doré', '1930', None, False, 1, False, "Le zoologiste Israel Aharoni capture une famille en Syrie ; presque tous les hamsters en descendent.", wp('Hamster doré')),
    (20836, AD, 'Hachikō', '1925', '1935-03-08', False, 2, False, "À Tokyo, ce chien attend chaque jour à la gare de Shibuya son maître mort.", wp('Hachikō')),
    (20837, AD, 'Lassie', '1943', None, False, 1, False, "Le film Fidèle Lassie fait de Lassie, une chienne colley, l'héroïne de toute une génération.", wp('Lassie')),
    (20838, AD, 'La litière pour chats', '1947', None, False, 1, False, "Ed Lowe propose de l'argile absorbante : les chats peuvent vivre dedans.", wp('Litière pour chat')),
    (20839, AD, 'Le discours Checkers', '1952-09-23', None, False, 1, False, "Accusé, Nixon jure à la télévision qu'il gardera le chien offert à ses filles.", wp('Discours Checkers')),
    (20840, AD, 'La zoothérapie', '1961', None, False, 1, False, "Le psychologue Boris Levinson décrit l'aide que son chien apporte aux enfants qu'il soigne.", wp('Zoothérapie')),
    (20841, AD, 'Félicette, chatte de l\'espace', '1963-10-18', None, False, 1, False, "La France envoie une chatte dans l'espace depuis le Sahara ; elle revient vivante.", wp('Félicette')),
    (20842, AD, "La Déclaration des droits de l'animal", '1978-10-15', None, False, 1, False, "Elle est proclamée à la maison de l'Unesco à Paris, sans valeur juridique.", wp("Déclaration universelle des droits de l'animal")),
    (20843, AD, "L'identification obligatoire des chiens", '1999-01-06', None, False, 1, False, "La loi impose le tatouage ou la puce, et encadre les chiens dits dangereux.", wp('Identification des carnivores domestiques en France')),
    (20844, AD, 'Le passeport européen pour animaux', '2004-10-01', None, False, 1, False, "Chiens, chats et furets peuvent voyager dans l'Union avec puce et vaccin contre la rage.", wp('Passeport européen pour animal de compagnie')),
    (20845, AD, 'Snuppy, premier chien cloné', '2005-08-03', None, False, 1, False, "En Corée du Sud, un lévrier afghan est cloné à partir d'une cellule d'oreille.", wp('Snuppy')),
    (20846, AD, 'Tama, chef de gare', '2007-01-05', None, False, 1, False, "Une chatte devient chef de la gare de Kishi, au Japon, et sauve la petite ligne.", wp('Tama (chat)')),
    (20847, AD, 'Des êtres doués de sensibilité', '2015-02-16', None, False, 2, False, "Le Code civil français ne range plus les animaux parmi les simples biens.", wp('Statut juridique de l\'animal en France')),
    (20848, AD, 'Des chiens détectent le Covid', '2020', None, False, 1, False, "À l'école vétérinaire d'Alfort, des chiens repèrent l'odeur de la maladie.", wp('Chien de détection')),
    (20849, AD, 'La loi contre la maltraitance animale', '2021-11-30', None, False, 2, False, "Fin de la vente de chiens et chats en animalerie en 2024 et certificat avant toute adoption.", wp('Loi visant à lutter contre la maltraitance animale')),
    (20850, AD, 'Les chiens de berger au concours', '1873-10-09', None, False, 1, False, "À Bala, au pays de Galles, le premier concours de chiens de troupeau connu en Grande-Bretagne ; la Nouvelle-Zélande en organisait déjà.", wp('Border collie')),
]

NOUVELLES_FAMILLES_AD = {AD: 'quo'}

PAYS_AD = """
20801 DE|20802 TR|20803 TR|20804 CY|20805 EG|20806 PE|20807 PE|20808 EG|20809 TH|20810 EG|20811 IT|20812 CN|20813 FR
20814 FR|20815 FR|20816 FR|20817 CH|20818 GB|20819 FR|20820 FR|20821 GB|20822 GB|20823 GB|20824 GB|20825 GB|20826 GB
20827 GB|20828 FR|20829 BE|20830 DE|20831 US|20832 FR|20833 FR|20834 US|20835 SY|20836 JP|20837 US|20838 US|20839 US
20840 US|20841 FR|20842 FR|20843 FR|20844 FR|20845 KR|20846 JP|20847 FR|20848 FR|20849 FR|20850 GB
"""
