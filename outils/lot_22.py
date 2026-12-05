# Grandes crises économiques (lot 22) : krachs, faillites, famines, inflations ; sources Wikipédia en français
from urllib.parse import quote

GC = 'Grandes crises économiques'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_GC = [
    (1442, GC, "Effondrement de l'âge du bronze", '-1200', '-1150', True, 2, False, "Les grands royaumes de Méditerranée orientale s'écroulent en quelques décennies : commerce coupé, villes détruites, écriture oubliée en Grèce.", wp("Effondrement de l'âge du bronze")),
    (1443, GC, 'Crise du IIIe siècle romain', '235', '284', False, 2, False, "Guerres civiles, invasions et monnaie dévaluée : l'Empire romain manque de se disloquer.", wp('Crise du troisième siècle')),
    (1444, GC, 'Grande famine de 1315-1317', '1315', '1317', False, 2, False, "Des pluies continuelles ruinent les récoltes du nord de l'Europe ; des millions de morts.", wp('Grande famine de 1315-1317')),
    (1445, GC, 'Faillite des banques Bardi et Peruzzi', '1343', '1346', False, 2, False, "Les grandes banques de Florence s'effondrent, en partie parce que le roi d'Angleterre ne rembourse pas ses dettes.", wp('Compagnie des Bardi')),
    (1446, GC, 'Révolution des prix', '1520', '1650', True, 1, False, "L'or et l'argent d'Amérique affluent en Europe : les prix sont multipliés par quatre environ en un siècle.", wp('Révolution des prix')),
    (1447, GC, "Première banqueroute de Philippe II d'Espagne", '1557', None, False, 1, False, "Le roi le plus riche d'Europe ne peut plus payer ses dettes ; il recommencera trois fois.", wp("Philippe II d'Espagne banqueroute")),
    (1448, GC, 'Tulipomanie', '1636', '1637-02', False, 2, False, "Aux Pays-Bas, un bulbe de tulipe se vend le prix d'une maison, puis le marché s'effondre d'un coup : la première bulle spéculative connue.", wp('Tulipomanie')),
    (1449, GC, 'Grande famine de 1693-1694', '1693', '1694', False, 2, False, "Après de mauvaises récoltes, environ 1,3 million de morts en France, sous Louis XIV.", wp('Grande famine de 1693-1694')),
    (1450, GC, 'Grand hiver de 1709', '1709', None, False, 1, False, "Un froid extrême gèle les semences ; la famine qui suit fait environ 600 000 morts en France.", wp('Grand hiver de 1709')),
    (1451, GC, 'Système de Law', '1716-05-02', '1720-12', False, 3, False, "L'Écossais John Law crée une banque et du papier-monnaie pour éponger la dette du royaume ; la spéculation s'emballe et tout s'effondre.", wp('Système de Law')),
    (1452, GC, 'Bulle des mers du Sud', '1720', None, False, 2, False, "À Londres, les actions de la Compagnie des mers du Sud s'envolent puis s'écroulent ; Newton y perd une fortune.", wp('Bulle des mers du Sud')),
    (1453, GC, 'Crise de 1788-1789', '1788', '1789', False, 2, False, "Récoltes ruinées par la grêle, pain hors de prix, caisses du royaume vides : la crise précède la Révolution.", wp('Crise économique 1788 Révolution française')),
    (1454, GC, 'Effondrement des assignats', '1790', '1796', False, 2, False, "Le papier-monnaie de la Révolution, imprimé en masse, perd presque toute sa valeur.", wp('Assignat')),
    (1455, GC, 'Panique de 1825', '1825-12', None, False, 1, False, "Après la spéculation sur les mines d'Amérique latine, des dizaines de banques anglaises font faillite.", wp('Crise de 1825')),
    (1456, GC, 'Panique de 1837', '1837-05-10', None, False, 1, False, "Les banques de New York suspendent les paiements ; plusieurs années de crise aux États-Unis.", wp('Panique de 1837')),
    (1457, GC, 'Grande famine en Irlande', '1845', '1852', False, 3, False, "Une maladie détruit les pommes de terre : environ un million de morts et un million d'émigrants.", wp('Grande famine en Irlande')),
    (1458, GC, 'Crise de 1847', '1846', '1848', False, 2, False, "Mauvaises récoltes et krach des chemins de fer ; la misère nourrit les révolutions de 1848.", wp('Crise de 1847')),
    (1459, GC, 'Panique de 1857', '1857-08', None, False, 1, False, "Partie de New York, c'est la première crise financière qui touche le monde entier.", wp('Panique de 1857')),
    (1460, GC, 'Crise du phylloxéra', '1863', '1890', True, 2, False, "Un puceron venu d'Amérique détruit une grande partie du vignoble français.", wp('Crise du phylloxéra')),
    (1461, GC, 'Faillite d\'Overend, Gurney', '1866-05-10', None, False, 1, False, "La chute de cette grande banque de Londres provoque la panique du « vendredi noir ».", wp('Overend, Gurney and Company')),
    (1462, GC, 'Krach de Vienne et Longue Dépression', '1873-05-09', '1896', False, 2, False, "La Bourse de Vienne s'effondre ; suivent vingt ans de prix en baisse et de croissance faible en Europe et en Amérique.", wp('Longue Dépression')),
    (1463, GC, "Krach de l'Union générale", '1882-01', None, False, 1, False, "La faillite de cette banque catholique fait plonger la Bourse de Paris.", wp('Union générale krach 1882')),
    (1464, GC, 'Crise Baring', '1890-11', None, False, 1, False, "La banque londonienne Baring, ruinée par ses prêts en Argentine, est sauvée par la Banque d'Angleterre.", wp('Crise de 1890 Baring')),
    (1465, GC, 'Panique de 1907', '1907-10', None, False, 2, False, "Le banquier J. P. Morgan doit sauver lui-même Wall Street ; elle mène à la création de la Réserve fédérale en 1913.", wp('Panique de 1907')),
    (1466, GC, 'Hyperinflation en Allemagne', '1921', '1923-11', False, 3, False, "En novembre 1923, un dollar vaut 4 200 milliards de marks ; les billets servent à allumer le feu.", wp('Hyperinflation de la république de Weimar')),
    (1467, GC, 'Jeudi noir à Wall Street', '1929-10-24', None, False, 3, False, "Début du krach de 1929 : les actions s'effondrent à la Bourse de New York.", wp('Krach de 1929')),
    (1468, GC, 'Grande Dépression', '1929', '1939', False, 3, False, "Chômage de masse et faillites dans le monde entier ; la crise aide à l'arrivée au pouvoir de Hitler.", wp('Grande Dépression')),
    (1469, GC, 'Dust Bowl', '1930', '1936', False, 1, False, "Sécheresse et tempêtes de poussière ruinent les fermes des Grandes Plaines américaines.", wp('Dust Bowl')),
    (1470, GC, 'Faillite de la Creditanstalt', '1931-05-11', None, False, 2, False, "La plus grande banque d'Autriche s'effondre ; la crise bancaire gagne toute l'Europe.", wp('Creditanstalt')),
    (1471, GC, 'Hyperinflation en Hongrie', '1945-08', '1946-07', False, 1, False, "Record mondial : les prix doublent environ toutes les quinze heures, avant l'arrivée du forint.", wp('Pengő hyperinflation')),
    (1472, GC, "Fin de la convertibilité du dollar en or", '1971-08-15', None, False, 2, False, "Nixon met fin au lien entre le dollar et l'or : fin du système de Bretton Woods.", wp('Choc Nixon')),
    (1473, GC, 'Premier choc pétrolier', '1973-10-17', '1974-03', False, 3, False, "Les pays arabes producteurs coupent le pétrole aux alliés d'Israël ; le prix du baril quadruple. Fin des Trente Glorieuses.", wp('Premier choc pétrolier')),
    (1474, GC, 'Second choc pétrolier', '1979', '1980', False, 2, False, "La révolution iranienne puis la guerre Iran-Irak font flamber le pétrole.", wp('Deuxième choc pétrolier')),
    (1475, GC, "Crise de la dette en Amérique latine", '1982-08', None, False, 2, False, "Le Mexique ne peut plus rembourser ; une « décennie perdue » pour l'Amérique latine.", wp('Crise de la dette latino-américaine')),
    (1476, GC, 'Lundi noir', '1987-10-19', None, False, 2, False, "Wall Street perd 22 % en une journée, la plus forte baisse de son histoire.", wp('Lundi noir 1987')),
    (1477, GC, 'Éclatement de la bulle japonaise', '1990', '2001', False, 2, False, "Après l'envolée de la Bourse et de l'immobilier, le Japon connaît dix ans de stagnation, la « décennie perdue ».", wp('Bulle spéculative japonaise')),
    (1478, GC, 'Mercredi noir', '1992-09-16', None, False, 1, False, "La livre sterling, attaquée par les spéculateurs, sort du système monétaire européen.", wp('Mercredi noir')),
    (1479, GC, 'Crise tequila', '1994-12-20', None, False, 1, False, "Le peso mexicain s'effondre ; les États-Unis et le FMI organisent un sauvetage.", wp('Crise économique mexicaine de 1994')),
    (1480, GC, 'Crise financière asiatique', '1997-07-02', '1998', False, 2, False, "Partie de la Thaïlande, elle fait chuter les monnaies de Corée du Sud, d'Indonésie et de Malaisie.", wp('Crise financière asiatique')),
    (1481, GC, 'Crise russe', '1998-08-17', None, False, 1, False, "La Russie dévalue le rouble et cesse de payer sa dette.", wp('Crise financière russe de 1998')),
    (1482, GC, 'Éclatement de la bulle Internet', '2000-03-10', '2002-10', False, 2, False, "Les actions des jeunes entreprises du Web s'effondrent ; le Nasdaq perd près de 80 %.", wp('Bulle Internet')),
    (1483, GC, 'Crise argentine', '2001-12', '2002', False, 1, False, "Comptes bancaires gelés, émeutes, défaut de paiement : l'Argentine s'effondre.", wp('Crise économique argentine')),
    (1484, GC, 'Hyperinflation au Zimbabwe', '2007', '2009', False, 1, False, "Les prix s'envolent ; en 2009, la banque centrale imprime un billet de 100 000 milliards de dollars zimbabwéens.", wp('Hyperinflation au Zimbabwe')),
    (1485, GC, 'Crise des subprimes', '2007-08-09', '2009', False, 3, False, "Des crédits immobiliers américains trop risqués font tomber les banques ; la pire crise depuis 1929.", wp('Crise des subprimes')),
    (1486, GC, 'Crise de la dette grecque', '2009-10', '2018-08-20', False, 2, False, "La Grèce cache l'ampleur de son déficit ; trois plans d'aide européens et des années d'austérité.", wp('Crise de la dette publique grecque')),
    (1487, GC, 'Hyperinflation au Venezuela', '2016', '2021', False, 1, False, "Après la chute du pétrole, les prix explosent ; des millions de Vénézuéliens émigrent.", wp('Crise au Venezuela hyperinflation')),
    (1488, GC, 'Récession du Covid-19', '2020-03', '2021', False, 3, False, "Les confinements arrêtent une grande partie de l'économie mondiale : la plus forte récession depuis 1945.", wp('Récession du Covid-19')),
    (1489, GC, 'Crise immobilière chinoise', '2021-12', 'en cours', False, 2, False, "Le promoteur Evergrande fait défaut ; la justice de Hong Kong ordonne sa liquidation en 2024.", wp('Crise immobilière chinoise Evergrande')),
    (1490, GC, "Retour de l'inflation et crise de l'énergie", '2021', '2023', False, 2, False, "Après le Covid puis l'invasion de l'Ukraine, les prix du gaz, de l'électricité et de l'alimentation flambent en Europe.", wp('Crise énergétique mondiale de 2021-2023')),
    (1491, GC, 'Faillite de Silicon Valley Bank', '2023-03-10', None, False, 1, False, "La banque des start-up californiennes tombe en deux jours, emportée par les retraits de ses clients.", wp('Silicon Valley Bank')),
]

NOUVELLES_FAMILLES_4 = {GC: 'pol'}

# Pays (codes ISO) ; les crises mondiales n'ont pas de drapeau
PAYS_GC = """
1443 IT|1444 EU|1445 IT|1447 ES|1448 NL|1449 FR|1450 FR|1451 FR|1452 GB|1453 FR|1454 FR|1455 GB|1456 US|1457 IE
1458 EU|1459 US|1460 FR|1461 GB|1462 AT|1463 FR|1464 GB|1465 US|1466 DE|1467 US|1469 US|1470 AT|1471 HU|1472 US
1475 MX|1476 US|1477 JP|1478 GB|1479 MX|1480 TH|1481 RU|1482 US|1483 AR|1484 ZW|1485 US|1486 GR|1487 VE|1489 CN
1490 EU|1491 US
"""
