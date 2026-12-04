# Rois, reines et empereurs (numéros 6401 et suivants). Une barre par vie ; le règne est dans PERIODES_ROIS.
from urllib.parse import quote

RE = 'Rois, reines et empereurs'


def wp(titre):
    return 'u:https://fr.wikipedia.org/wiki/' + quote(titre.replace(' ', '_'))


# (n°, nom, naissance, mort, naissance approximative, importance, texte, article, pays, début du règne, fin du règne)
_RE = [
    (6401, 'Toutânkhamon', '-1345', '-1327', True, 3, "Pharaon mort vers 18 ans. Sa tombe, retrouvée presque intacte en 1922, l'a rendu célèbre.", 'Toutânkhamon', 'EG', '-1336', '-1327'),
    (6402, 'Ramsès II', '-1303', '-1213', True, 4, "Grand bâtisseur d'Égypte (Abou Simbel), vainqueur proclamé de Qadesh ; près de 67 ans de règne.", 'Ramsès II', 'EG', '-1279', '-1213'),
    (6403, 'Alexandre le Grand', '-356-07', '-323-06-11', False, 5, "Roi de Macédoine qui conquiert l'Empire perse jusqu'à l'Indus ; mort à 32 ans à Babylone.", 'Alexandre le Grand', 'GR', '-336', '-323-06-11'),
    (6404, 'Qin Shi Huang', '-259', '-210', False, 4, "Premier empereur de la Chine unifiée : écriture et mesures communes, armée de terre cuite dans son tombeau.", 'Qin Shi Huang', 'CN', '-221', '-210'),
    (6405, 'Cléopâtre VII', '-69', '-30-08-12', False, 4, "Dernière reine d'Égypte, alliée de César puis de Marc Antoine ; l'Égypte devient romaine à sa mort.", 'Cléopâtre VII', 'EG', '-51', '-30-08-12'),
    (6406, 'Auguste', '-63-09-23', '14-08-19', False, 5, "Fils adoptif de César, premier empereur romain ; ouvre deux siècles de paix romaine.", 'Auguste', 'IT', '-27-01-16', '14-08-19'),
    (6407, 'Néron', '37-12-15', '68-06-09', False, 3, "Empereur romain resté célèbre pour ses crimes et l'incendie de Rome en 64.", 'Néron', 'IT', '54-10-13', '68-06-09'),
    (6408, 'Constantin Ier', '272-02-27', '337-05-22', True, 4, "Premier empereur romain chrétien ; fonde Constantinople.", 'Constantin Ier (empereur romain)', 'IT,TR', '306-07-25', '337-05-22'),
    (6409, 'Justinien', '482', '565-11-14', True, 3, "Empereur byzantin : code de lois romain, reconquêtes en Occident, basilique Sainte-Sophie.", 'Justinien Ier', 'TR', '527-08-01', '565-11-14'),
    (6410, 'Clovis', '466', '511-11-27', True, 4, "Roi des Francs qui unifie une grande partie de la Gaule et se fait baptiser à Reims.", 'Clovis Ier', 'FR', '481', '511-11-27'),
    (6411, 'Charlemagne', '748', '814-01-28', True, 5, "Roi des Francs, couronné empereur à Rome le 25 décembre 800 ; il favorise les écoles et la culture.", 'Charlemagne', 'FR,DE', '768-10-09', '814-01-28'),
    (6412, 'Hugues Capet', '940', '996-10-24', True, 3, "Élu roi en 987, fondateur de la dynastie capétienne.", 'Hugues Capet', 'FR', '987-07-03', '996-10-24'),
    (6413, 'Guillaume le Conquérant', '1028', '1087-09-09', True, 4, "Duc de Normandie, il conquiert l'Angleterre en 1066 à Hastings.", 'Guillaume le Conquérant', 'FR,GB', '1066-12-25', '1087-09-09'),
    (6414, 'Philippe Auguste', '1165-08-21', '1223-07-14', False, 3, "Il agrandit le domaine royal et bat ses ennemis à Bouvines ; enceinte de Paris et premier Louvre.", 'Philippe II Auguste', 'FR', '1180-09-18', '1223-07-14'),
    (6415, 'Gengis Khan', '1162', '1227-08', True, 4, "Unificateur des Mongols, fondateur du plus grand empire continu de l'histoire.", 'Gengis Khan', 'MN', '1206', '1227-08'),
    (6416, 'Saint Louis (Louis IX)', '1214-04-25', '1270-08-25', False, 4, "Roi réputé juste, bâtisseur de la Sainte-Chapelle ; mort à Tunis pendant une croisade.", 'Louis IX', 'FR', '1226-11-08', '1270-08-25'),
    (6417, 'Philippe le Bel', '1268', '1314-11-29', False, 3, "Il affronte le pape et fait arrêter les Templiers.", 'Philippe IV le Bel', 'FR', '1285-10-05', '1314-11-29'),
    (6418, 'Mansa Moussa', '1280', '1337', True, 3, "Empereur du Mali, réputé l'homme le plus riche de son temps ; pèlerinage fastueux à La Mecque en 1324.", 'Mansa Moussa', 'ML', '1312', '1337'),
    (6419, 'Charles V le Sage', '1338-01-21', '1380-09-16', False, 2, "Il redresse le royaume pendant la guerre de Cent Ans avec du Guesclin ; fait bâtir la Bastille.", 'Charles V le Sage', 'FR', '1364-04-08', '1380-09-16'),
    (6420, 'Charles VII', '1403-02-22', '1461-07-22', False, 3, "Sacré à Reims grâce à Jeanne d'Arc ; il gagne la guerre de Cent Ans.", 'Charles VII', 'FR', '1422-10-21', '1461-07-22'),
    (6421, 'Louis XI', '1423-07-03', '1483-08-30', False, 2, "« L'universelle araignée » : il agrandit le royaume aux dépens de la Bourgogne.", 'Louis XI', 'FR', '1461-07-22', '1483-08-30'),
    (6422, 'Isabelle la Catholique', '1451-04-22', '1504-11-26', False, 3, "Reine de Castille ; prise de Grenade et voyage de Christophe Colomb en 1492.", 'Isabelle Ire de Castille', 'ES', '1474-12-11', '1504-11-26'),
    (6423, 'Henri VIII', '1491-06-28', '1547-01-28', False, 3, "Roi d'Angleterre aux six épouses ; il rompt avec Rome et crée l'Église anglicane.", 'Henri VIII', 'GB', '1509-04-22', '1547-01-28'),
    (6424, 'François Ier', '1494-09-12', '1547-03-31', False, 4, "Roi de la Renaissance : Marignan, Chambord, Léonard de Vinci à Amboise, ordonnance de Villers-Cotterêts.", 'François Ier (roi de France)', 'FR', '1515-01-01', '1547-03-31'),
    (6425, 'Soliman le Magnifique', '1494-11-06', '1566-09-07', False, 3, "Sultan ottoman à l'apogée de l'empire ; allié de François Ier.", 'Soliman le Magnifique', 'TR', '1520-09-30', '1566-09-07'),
    (6426, 'Charles Quint', '1500-02-24', '1558-09-21', False, 4, "Empereur et roi d'Espagne, maître d'un empire « où le soleil ne se couche jamais ».", 'Charles Quint', 'ES,DE,BE', '1519-06-28', '1556-01-16'),
    (6427, 'Henri II', '1519-03-31', '1559-07-10', False, 2, "Fils de François Ier ; il meurt blessé lors d'un tournoi.", 'Henri II (roi de France)', 'FR', '1547-03-31', '1559-07-10'),
    (6428, 'Philippe II d\'Espagne', '1527-05-21', '1598-09-13', False, 3, "Roi d'Espagne au temps de sa puissance ; l'Invincible Armada échoue contre l'Angleterre.", 'Philippe II (roi d\'Espagne)', 'ES', '1556-01-16', '1598-09-13'),
    (6429, 'Élisabeth Ire', '1533-09-07', '1603-03-24', False, 4, "La « reine vierge » d'Angleterre : victoire sur l'Armada, temps de Shakespeare.", 'Élisabeth Ire', 'GB', '1558-11-17', '1603-03-24'),
    (6430, 'Akbar', '1542-10-15', '1605-10-27', False, 3, "Grand empereur moghol de l'Inde, tolérant envers toutes les religions.", 'Akbar', 'IN', '1556-02-11', '1605-10-27'),
    (6431, 'Henri IV', '1553-12-13', '1610-05-14', False, 4, "Protestant converti, il met fin aux guerres de Religion par l'édit de Nantes ; assassiné par Ravaillac.", 'Henri IV (roi de France)', 'FR', '1589-08-02', '1610-05-14'),
    (6432, 'Louis XIII', '1601-09-27', '1643-05-14', False, 3, "Il gouverne avec Richelieu et renforce l'autorité royale.", 'Louis XIII', 'FR', '1610-05-14', '1643-05-14'),
    (6433, 'Louis XIV', '1638-09-05', '1715-09-01', False, 5, "Le Roi-Soleil : Versailles, monarchie absolue, nombreuses guerres. Plus long règne de l'histoire de France.", 'Louis XIV', 'FR', '1643-05-14', '1715-09-01'),
    (6434, 'Kangxi', '1654-05-04', '1722-12-20', False, 2, "Empereur de Chine pendant 61 ans, l'un des plus longs règnes de l'histoire chinoise.", 'Kangxi', 'CN', '1661-02-05', '1722-12-20'),
    (6435, 'Pierre le Grand', '1672-06-09', '1725-02-08', False, 4, "Tsar qui modernise la Russie sur le modèle européen et fonde Saint-Pétersbourg.", 'Pierre Ier le Grand', 'RU', '1682-05-07', '1725-02-08'),
    (6436, 'Louis XV', '1710-02-15', '1774-05-10', False, 3, "Roi à 5 ans ; perte du Canada après la guerre de Sept Ans.", 'Louis XV', 'FR', '1715-09-01', '1774-05-10'),
    (6437, 'Frédéric II de Prusse', '1712-01-24', '1786-08-17', False, 3, "Roi « philosophe », ami de Voltaire, qui fait de la Prusse une grande puissance.", 'Frédéric II (roi de Prusse)', 'DE', '1740-05-31', '1786-08-17'),
    (6438, 'Marie-Thérèse d\'Autriche', '1717-05-13', '1780-11-29', False, 3, "Souveraine des Habsbourg pendant 40 ans, mère de Marie-Antoinette.", 'Marie-Thérèse d\'Autriche', 'AT', '1740-10-20', '1780-11-29'),
    (6439, 'Catherine II', '1729-05-02', '1796-11-17', False, 4, "Impératrice de Russie, amie des philosophes ; elle étend l'empire jusqu'à la mer Noire.", 'Catherine II', 'RU', '1762-07-09', '1796-11-17'),
    (6440, 'Louis XVI', '1754-08-23', '1793-01-21', False, 4, "Roi pendant la Révolution ; suspendu le 10 août 1792, il est guillotiné en janvier 1793.", 'Louis XVI', 'FR', '1774-05-10', '1792-08-10'),
    (6441, 'Napoléon Ier', '1769-08-15', '1821-05-05', False, 5, "Général devenu empereur des Français : Code civil, conquêtes en Europe. Il revient pendant les Cent-Jours en 1815, puis meurt exilé à Sainte-Hélène.", 'Napoléon Ier', 'FR', '1804-05-18', '1814-04-06'),
    (6442, 'Louis XVIII', '1755-11-17', '1824-09-16', False, 2, "Frère de Louis XVI, roi de la Restauration après Napoléon.", 'Louis XVIII', 'FR', '1814-04-06', '1824-09-16'),
    (6443, 'Charles X', '1757-10-09', '1836-11-06', False, 2, "Dernier roi sacré à Reims, renversé par les Trois Glorieuses en 1830.", 'Charles X', 'FR', '1824-09-16', '1830-08-02'),
    (6444, 'Louis-Philippe Ier', '1773-10-06', '1850-08-26', False, 3, "Dernier roi des Français, renversé par la révolution de février 1848.", 'Louis-Philippe Ier', 'FR', '1830-08-09', '1848-02-24'),
    (6445, 'Victoria', '1819-05-24', '1901-01-22', False, 4, "Reine du Royaume-Uni et impératrice des Indes à l'apogée de l'Empire britannique.", 'Victoria (reine)', 'GB', '1837-06-20', '1901-01-22'),
    (6446, 'François-Joseph Ier', '1830-08-18', '1916-11-21', False, 3, "Empereur d'Autriche pendant 68 ans, époux de Sissi ; il déclare la guerre à la Serbie en 1914.", "François-Joseph Ier", 'AT', '1848-12-02', '1916-11-21'),
    (6447, 'Guillaume II', '1859-01-27', '1941-06-04', False, 3, "Dernier empereur allemand ; il abdique à la fin de la Première Guerre mondiale.", 'Guillaume II (empereur allemand)', 'DE', '1888-06-15', '1918-11-09'),
    (6448, 'Nicolas II', '1868-05-18', '1918-07-17', False, 3, "Dernier tsar de Russie, renversé en 1917 et exécuté avec sa famille par les bolcheviks.", 'Nicolas II', 'RU', '1894-11-01', '1917-03-15'),
    (6449, 'Hirohito', '1901-04-29', '1989-01-07', False, 3, "Empereur du Japon pendant la Seconde Guerre mondiale ; il annonce la capitulation à la radio en 1945.", 'Hirohito', 'JP', '1926-12-25', '1989-01-07'),
    (6450, 'Élisabeth II', '1926-04-21', '2022-09-08', False, 4, "Reine du Royaume-Uni pendant 70 ans, le plus long règne de l'histoire britannique.", 'Élisabeth II', 'GB', '1952-02-06', '2022-09-08'),
    (6451, 'Charles III', '1948-11-14', 'en cours', False, 3, "Fils d'Élisabeth II, roi du Royaume-Uni depuis 2022 après 70 ans comme héritier.", 'Charles III', 'GB', '2022-09-08', 'en cours'),
]

LOT_RE = [(k, RE, n, d, m, v, i, True, t, wp(a)) for (k, n, d, m, v, i, t, a, _p, _d, _f) in _RE]
PERIODES_ROIS = {k: ('Règne', d1, d2) for (k, *_r, d1, d2) in _RE}
PERIODES_ROIS[6441] = ('Empire', '1804-05-18', '1814-04-06')
NOUVELLES_FAMILLES_RE = {RE: 'pol'}
PAYS_RE = '|'.join(str(r[0]) + ' ' + r[8] for r in _RE)
PAYS_NOUVEAUX_RE = {'MN': 'Mongolie'}
