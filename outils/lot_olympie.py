# Jeux d'Olympie : la rubrique n'avait qu'une fiche. Dates des épreuves : dates traditionnelles
# (registre des vainqueurs, Pausanias), reprises par l'Encyclopædia Universalis (« Jeux olympiques, Grèce antique »).
# Numéros 22400 et suivants.
from urllib.parse import quote

JO = "Jeux d'Olympie"
NOUVELLES_FAMILLES_OLY = {}


def rech(terme):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(terme)


LOT_OLY = [
    (22400, JO, "Corèbe d'Élis, premier vainqueur connu", '-776', None, True, 2, False, "Un cuisinier d'Élis gagne la course du stade, seule épreuve des premiers Jeux. Date traditionnelle, à partir de laquelle les Grecs comptent les années par olympiades.", rech("Corèbe d'Élis")),
    (22401, JO, 'La trêve olympique', '-776', None, True, 2, False, "Pendant les Jeux, une trêve sacrée protège les athlètes et les spectateurs qui se rendent à Olympie. Son origine est attribuée au roi Iphitos ; date traditionnelle.", rech('Trêve olympique')),
    (22402, JO, 'Le diaulos, double course du stade', '-724', None, True, 1, False, "Première épreuve ajoutée : un aller-retour dans le stade, environ 385 mètres. Date traditionnelle.", rech('Diaulos')),
    (22403, JO, 'Le dolichos, course de fond', '-720', None, True, 1, False, "Course d'environ 4,6 kilomètres, soit 24 longueurs de stade. Date traditionnelle.", rech('Dolichos')),
    (22404, JO, 'La lutte et le pentathlon', '-708', None, True, 2, False, "Le pentathlon réunit course, saut, disque, javelot et lutte. Date traditionnelle.", rech('Pentathlon antique')),
    (22405, JO, 'Le pugilat', '-688', None, True, 1, False, "Les boxeurs se battent les poings entourés de lanières de cuir, sans catégorie de poids ni limite de temps. Date traditionnelle.", rech('Pugilat')),
    (22406, JO, 'La course de quadriges', '-680', None, True, 2, False, "Chars tirés par quatre chevaux dans l'hippodrome. La couronne revient au propriétaire de l'attelage, pas au cocher. Date traditionnelle.", rech('Tethrippon')),
    (22407, JO, 'Le pancrace', '-648', None, True, 2, False, "Mélange de lutte et de pugilat où presque tout est permis, sauf mordre et crever les yeux. Date traditionnelle.", rech('Pancrace')),
    (22408, JO, 'Les Héraia, jeux des jeunes filles', '-600', None, True, 1, False, "À Olympie, des courses réservées aux jeunes filles, en l'honneur d'Héra. Les femmes mariées n'ont pas le droit d'assister aux Jeux d'hommes. Date très approximative.", rech('Héraia')),
    (22409, JO, 'Le temple de Zeus à Olympie', '-470', '-456', True, 3, False, "Grand temple dorique au centre du sanctuaire, construit par l'architecte Libon d'Élis. Dates approximatives.", rech('Temple de Zeus à Olympie')),
    (22410, JO, 'Milon de Crotone', '-540', None, True, 2, False, "Lutteur de Grande-Grèce, six fois vainqueur à Olympie, une fois chez les enfants puis cinq fois chez les hommes. Date de sa première victoire, approximative.", rech('Milon de Crotone')),
    (22411, JO, 'La course en armes', '-520', None, True, 1, False, "L'hoplitodromos : on court avec casque et bouclier. Dernière course ajoutée, courue à la fin des Jeux. Date traditionnelle.", rech('Hoplitodromos')),
    (22412, JO, 'La statue de Zeus par Phidias', '-436', None, True, 3, False, "Statue d'or et d'ivoire de 12 mètres, assise dans le temple : l'une des Sept Merveilles du monde. Date approximative.", rech('Statue chryséléphantine de Zeus à Olympie')),
    (22413, JO, 'Cynisca, première femme couronnée', '-396', None, True, 2, False, "Princesse de Sparte, propriétaire d'un attelage vainqueur de la course de chars, en 396 puis en 392 av. J.-C. Les femmes ne pouvaient pas concourir, mais pouvaient posséder des chevaux.", rech('Cynisca')),
    (22414, JO, 'Le Philippeion', '-338', None, True, 1, False, "Édifice rond que Philippe II de Macédoine fait élever à Olympie après sa victoire de Chéronée ; Alexandre l'achève. Date approximative.", rech('Philippeion')),
    (22415, JO, 'Léonidas de Rhodes', '-164', None, True, 1, False, "Coureur vainqueur des trois courses, stade, diaulos et course en armes, à quatre Jeux de suite : douze couronnes, record de l'Antiquité. Date de sa première victoire.", rech('Léonidas de Rhodes')),
    (22416, JO, 'Néron aux Jeux', '67', None, False, 2, False, "L'empereur fait déplacer les Jeux pour y participer. Il tombe de son char mais est quand même déclaré vainqueur ; ses victoires seront effacées après sa mort.", rech('Néron Jeux olympiques 67')),
    (22417, JO, 'Varazdat, dernier vainqueur connu', '385', None, True, 1, False, "Prince arménien, ancien roi d'Arménie, vainqueur au pugilat. C'est la date la plus souvent retenue ; certains auteurs donnent 369.", rech('Varazdat')),
    (22418, JO, 'Olympie ensevelie', '551', None, True, 1, False, "Après l'abandon du sanctuaire, des séismes au VIe siècle renversent les colonnes du temple de Zeus ; les crues de l'Alphée recouvrent le site de limon. Date approximative.", rech('Olympie')),
    (22419, JO, "Chandler retrouve le site d'Olympie", '1766', None, False, 1, False, "Le voyageur anglais Richard Chandler identifie les ruines enfouies du sanctuaire.", rech('Richard Chandler')),
    (22420, JO, "Les fouilles allemandes d'Olympie", '1875', '1881', False, 2, False, "Dirigées par Ernst Curtius, elles dégagent le temple de Zeus, ses sculptures et le stade.", rech('Ernst Curtius')),
    (22421, JO, "Découverte de l'Hermès de Praxitèle", '1877-05-08', None, False, 1, False, "La statue d'Hermès portant Dionysos enfant est retrouvée dans le temple d'Héra, là où Pausanias l'avait décrite.", rech('Hermès portant Dionysos enfant')),
    (22422, JO, 'Première flamme allumée à Olympie', '1936-07-20', None, False, 2, False, "Pour les Jeux de Berlin, la flamme est allumée à Olympie et portée en relais jusqu'au stade : une tradition inventée en 1936.", rech('Flamme olympique')),
]


PAYS_OLY = """
22400 GR|22401 GR|22402 GR|22403 GR|22404 GR|22405 GR|22406 GR|22407 GR|22408 GR|22409 GR|22410 IT|22411 GR|22412 GR|22413 GR|22414 GR|22415 GR|22416 GR|22417 AM|22418 GR|22419 GB,GR|22420 DE,GR|22421 GR|22422 GR,DE
"""
