# École et enfance (rubrique 85 du tableau des 100 catégories, famille Vie quotidienne) : écoles, universités, lois et droits de l'enfant.
# Les lois Ferry sont dans Droits et libertés, Malala dans Grandes femmes. Sources : Wikipédia en français.
# Numéros 20501 et suivants.
from urllib.parse import quote

EE = 'École et enfance'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_EE = [
    (20501, EE, 'Les maisons des tablettes de Sumer', '-2500', None, True, 2, False, "Premières écoles connues, pour former les scribes ; les élèves recopient des tablettes d'argile.", wp('Éducation en Mésopotamie')),
    (20502, EE, "L'Académie de Platon", '-387', None, False, 2, False, "Platon fonde à Athènes une école qui durera près de neuf siècles.", wp('Académie de Platon')),
    (20503, EE, "Le Lycée d'Aristote", '-335', None, False, 1, False, "Aristote enseigne en marchant sous les portiques ; le mot « lycée » vient de là.", wp('Lycée (Athènes)')),
    (20504, EE, 'Les examens impériaux', '605', None, False, 2, False, "En Chine, les fonctionnaires sont recrutés par concours ; le système dure 1 300 ans.", wp('Examens impériaux')),
    (20505, EE, "Charlemagne et les écoles", '789', None, False, 2, False, "Un capitulaire demande des écoles auprès des monastères et des évêchés.", wp('Admonitio generalis')),
    (20506, EE, "L'université al-Qarawiyyin", '859', None, False, 2, False, "Fondée à Fès par Fatima al-Fihri : la plus ancienne université encore en activité.", wp('Université al-Quaraouiyine')),
    (20507, EE, "Al-Azhar", '970', None, False, 1, False, "Au Caire, la mosquée devient un grand centre d'enseignement du monde musulman.", wp('Université al-Azhar')),
    (20508, EE, "L'université de Bologne", '1088', None, False, 2, False, "Première université d'Europe, née d'une association d'étudiants en droit.", wp('Université de Bologne')),
    (20509, EE, "L'université d'Oxford", '1096', None, True, 2, False, "On y enseigne dès la fin du XIe siècle ; la plus ancienne université anglophone.", wp("Université d'Oxford")),
    (20510, EE, "L'université de Paris", '1200', None, False, 2, False, "Philippe Auguste accorde des privilèges aux maîtres et étudiants ; Robert de Sorbon fondera son collège en 1257.", wp('Université de Paris (Moyen Âge)')),
    (20511, EE, 'Le Collège de France', '1530', None, False, 1, False, "François Ier crée des « lecteurs royaux » qui enseignent le grec et l'hébreu, gratuitement et à tous.", wp('Collège de France')),
    (20512, EE, "L'université Harvard", '1636-10-28', None, False, 2, False, "Première université des colonies anglaises d'Amérique.", wp('Université Harvard')),
    (20513, EE, 'Le programme des jésuites', '1599', None, False, 1, False, "La Ratio studiorum organise les collèges jésuites, qui forment les élites catholiques d'Europe.", wp('Ratio studiorum')),
    (20514, EE, 'Orbis pictus de Coménius', '1658', None, False, 2, False, "Premier livre d'école illustré pour enfants ; Coménius veut instruire « tout à tous ».", wp('Orbis sensualium pictus')),
    (20515, EE, "L'école obligatoire en Prusse", '1717', None, False, 2, False, "Frédéric-Guillaume Ier oblige les enfants à aller à l'école, parmi les premiers en Europe.", wp('Éducation en Prusse')),
    (20516, EE, "L'Émile de Rousseau", '1762', None, False, 2, False, "Il faut respecter l'enfance et laisser l'enfant apprendre par l'expérience ; le livre est brûlé à Paris.", wp('Émile ou De l\'éducation')),
    (20517, EE, "L'École polytechnique", '1794-03-11', None, False, 1, False, "La Convention crée une grande école pour former les ingénieurs de l'État.", wp('École polytechnique (France)')),
    (20518, EE, 'Les lycées', '1802-05-01', None, False, 2, False, "Bonaparte crée les lycées, à l'organisation presque militaire.", wp('Lycée en France')),
    (20519, EE, 'Le baccalauréat', '1808-03-17', None, False, 3, False, "Créé par Napoléon : une épreuve orale ; 31 bacheliers la première année.", wp('Baccalauréat en France')),
    (20520, EE, 'La loi Guizot', '1833-06-28', None, False, 2, False, "Chaque commune doit avoir une école de garçons.", wp('Loi Guizot')),
    (20521, EE, "Le jardin d'enfants", '1840', None, False, 2, False, "Friedrich Fröbel invente le Kindergarten : jouer pour apprendre.", wp('Friedrich Fröbel')),
    (20522, EE, 'Première loi sur le travail des enfants', '1841-03-22', None, False, 2, False, "En France, plus d'enfants de moins de 8 ans dans les usines ; 8 heures par jour jusqu'à 12 ans.", wp('Travail des enfants')),
    (20523, EE, 'La première crèche', '1844-11-14', None, False, 1, False, "Firmin Marbeau ouvre à Paris une crèche pour les enfants des ouvrières.", wp('Crèche (enfance)')),
    (20524, EE, 'La loi Falloux', '1850-03-15', None, False, 1, False, "Elle donne une grande place à l'Église dans l'enseignement.", wp('Loi Falloux')),
    (20525, EE, "L'école obligatoire au Massachusetts", '1852', None, False, 1, False, "Premier État américain à rendre l'école obligatoire.", wp('Éducation aux États-Unis')),
    (20526, EE, 'La première bachelière', '1861-08-17', None, False, 2, False, "Julie-Victoire Daubié, 37 ans, est la première femme reçue au baccalauréat en France.", wp('Julie-Victoire Daubié')),
    (20527, EE, 'La loi Duruy', '1867-04-10', None, False, 1, False, "Les communes de plus de 500 habitants doivent ouvrir une école de filles.", wp('Loi Duruy')),
    (20528, EE, "L'école au Japon", '1872', None, False, 1, False, "Le gouvernement Meiji crée un système scolaire pour tous les enfants, garçons et filles.", wp('Gakusei')),
    (20529, EE, 'Les lycées de jeunes filles', '1880-12-21', None, False, 1, False, "La loi Camille Sée ouvre l'enseignement secondaire public aux filles.", wp('Loi Camille Sée')),
    (20530, EE, 'Les écoles maternelles', '1881-08-02', None, False, 2, False, "Les salles d'asile deviennent les écoles maternelles, gratuites.", wp('École maternelle en France')),
    (20531, EE, 'La Maison des enfants de Montessori', '1907-01-06', None, False, 2, False, "À Rome, Maria Montessori accueille les enfants d'un quartier pauvre avec sa méthode.", wp('Maria Montessori')),
    (20532, EE, 'Le scoutisme', '1907-08', None, False, 2, False, "Robert Baden-Powell organise un camp pour garçons sur l'île de Brownsea.", wp('Scoutisme')),
    (20533, EE, 'La première école Steiner-Waldorf', '1919-09-07', None, False, 1, False, "Ouverte à Stuttgart pour les enfants des ouvriers d'une fabrique de cigarettes.", wp('Pédagogie Steiner-Waldorf')),
    (20534, EE, "L'imprimerie de Freinet", '1924', None, False, 1, False, "Célestin Freinet fait imprimer à ses élèves leurs propres textes.", wp('Célestin Freinet')),
    (20535, EE, "Déclaration de Genève des droits de l'enfant", '1924-09-26', None, False, 2, False, "La Société des Nations adopte le premier texte international sur les droits de l'enfant.", wp("Déclaration de Genève sur les droits de l'enfant")),
    (20536, EE, 'Les allocations familiales', '1932-03-11', None, False, 1, False, "La loi Landry oblige les employeurs à verser des allocations aux salariés ayant des enfants.", wp('Allocations familiales en France')),
    (20537, EE, "L'école jusqu'à 14 ans", '1936-08-09', None, False, 1, False, "Jean Zay prolonge l'obligation scolaire de 13 à 14 ans.", wp('Jean Zay')),
    (20538, EE, "Création de l'Unicef", '1946-12-11', None, False, 2, False, "L'ONU crée un fonds d'urgence pour les enfants d'après-guerre ; il devient permanent.", wp("Fonds des Nations unies pour l'enfance")),
    (20539, EE, 'Brown contre Board of Education', '1954-05-17', None, False, 2, False, "La Cour suprême américaine déclare illégale la séparation des élèves noirs et blancs.", wp('Brown v. Board of Education')),
    (20540, EE, "L'école jusqu'à 16 ans", '1959-01-06', None, False, 1, False, "La réforme Berthoin porte l'obligation scolaire à 16 ans.", wp('Réforme Berthoin')),
    (20541, EE, "L'Enfant et la vie familiale", '1960', None, False, 1, False, "Philippe Ariès montre que la place de l'enfant a beaucoup changé au cours des siècles.", wp('Philippe Ariès')),
    (20542, EE, 'Le collège unique', '1975-07-11', None, False, 1, False, "La loi Haby réunit tous les élèves dans le même collège.", wp('Loi Haby')),
    (20543, EE, 'Le plan Informatique pour tous', '1985-01-25', None, False, 1, False, "Des milliers d'ordinateurs Thomson installés dans les écoles françaises.", wp('Plan informatique pour tous')),
    (20544, EE, '80 % d\'une classe d\'âge au bac', '1985', None, False, 1, False, "Le ministre Jean-Pierre Chevènement fixe cet objectif ; le bac professionnel est créé.", wp('Baccalauréat professionnel')),
    (20545, EE, 'Le programme Erasmus', '1987-06-15', None, False, 2, False, "Les étudiants européens peuvent passer une année dans une autre université d'Europe.", wp('Programme Erasmus')),
    (20546, EE, "Convention internationale des droits de l'enfant", '1989-11-20', None, False, 3, False, "Adoptée par l'ONU : droit à l'éducation, à la santé, à être protégé et entendu.", wp("Convention relative aux droits de l'enfant")),
    (20547, EE, 'Première enquête PISA', '2000', None, False, 1, False, "L'OCDE compare les élèves de 15 ans de dizaines de pays.", wp('Programme international pour le suivi des acquis des élèves')),
    (20548, EE, 'Loi contre les violences éducatives', '2019-07-10', None, False, 1, False, "La France interdit la fessée et les gifles aux enfants.", wp('Violence éducative ordinaire')),
    (20549, EE, "L'école à 3 ans", '2019-07-26', None, False, 1, False, "L'instruction devient obligatoire dès 3 ans en France.", wp('Loi pour une école de la confiance')),
    (20550, EE, 'Les écoles fermées par le Covid', '2020-03', None, False, 2, False, "Plus d'un milliard et demi d'élèves dans le monde sont privés d'école en même temps.", wp("Conséquences de la pandémie de Covid-19 sur l'éducation")),
]

NOUVELLES_FAMILLES_EE = {EE: 'quo'}

PAYS_EE = """
20501 IQ|20502 GR|20503 GR|20504 CN|20505 FR|20506 MA|20507 EG|20508 IT|20509 GB|20510 FR|20511 FR|20512 US|20513 IT
20514 CZ|20515 DE|20516 FR|20517 FR|20518 FR|20519 FR|20520 FR|20521 DE|20522 FR|20523 FR|20524 FR|20525 US|20526 FR
20527 FR|20528 JP|20529 FR|20530 FR|20531 IT|20532 GB|20533 DE|20534 FR|20535 CH|20536 FR|20537 FR|20538 US|20539 US
20540 FR|20541 FR|20542 FR|20543 FR|20544 FR|20546 US|20547 FR|20548 FR|20549 FR
"""
