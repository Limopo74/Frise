# Premiers ministres de la Ve République et grandes figures politiques (numéros 6201 et suivants)
from urllib.parse import quote

PM = 'Premiers ministres français'
GF = 'Grandes figures politiques'


def wp(titre):
    return 'u:https://fr.wikipedia.org/wiki/' + quote(titre.replace(' ', '_'))


# (n°, nom, naissance, mort, importance, texte, article, début, fin à Matignon)
# Georges Pompidou et Jacques Chirac, déjà présents comme présidents, ne sont pas répétés.
_PM = [
    (6201, 'Michel Debré', '1912-01-15', '1996-08-02', 3, "Principal rédacteur de la Constitution de 1958, premier Premier ministre de la Ve République.", 'Michel Debré', '1959-01-08', '1962-04-14'),
    (6202, 'Maurice Couve de Murville', '1907-01-24', '1999-12-24', 1, "Longtemps ministre des Affaires étrangères du général de Gaulle, Premier ministre après Mai 68.", 'Maurice Couve de Murville', '1968-07-10', '1969-06-20'),
    (6203, 'Jacques Chaban-Delmas', '1915-03-07', '2000-11-10', 2, "Résistant, maire de Bordeaux pendant près de 50 ans ; projet de « nouvelle société ».", 'Jacques Chaban-Delmas', '1969-06-20', '1972-07-05'),
    (6204, 'Pierre Messmer', '1916-03-20', '2007-08-29', 1, "Ancien de la France libre ; lance le grand programme de centrales nucléaires en 1974.", 'Pierre Messmer', '1972-07-05', '1974-05-27'),
    (6205, 'Raymond Barre', '1924-04-12', '2007-08-25', 2, "Économiste, présenté par Giscard comme « le meilleur économiste de France » ; politique de rigueur.", 'Raymond Barre', '1976-08-25', '1981-05-21'),
    (6206, 'Pierre Mauroy', '1928-07-05', '2013-06-07', 2, "Premier Premier ministre de François Mitterrand : retraite à 60 ans, cinquième semaine de congés payés.", 'Pierre Mauroy', '1981-05-21', '1984-07-17'),
    (6207, 'Laurent Fabius', '1946-08-20', 'en cours', 2, "Plus jeune Premier ministre de son temps, à 37 ans ; plus tard président de la COP21 et du Conseil constitutionnel.", 'Laurent Fabius', '1984-07-17', '1986-03-20'),
    (6208, 'Michel Rocard', '1930-08-23', '2016-07-02', 3, "Crée le RMI et la CSG ; accords de Matignon sur la Nouvelle-Calédonie.", 'Michel Rocard', '1988-05-10', '1991-05-15'),
    (6209, 'Édith Cresson', '1934-01-27', 'en cours', 2, "Première et longtemps seule femme Premier ministre en France.", 'Édith Cresson', '1991-05-15', '1992-04-02'),
    (6210, 'Pierre Bérégovoy', '1925-12-23', '1993-05-01', 1, "Ancien ouvrier devenu Premier ministre ; il se donne la mort peu après la défaite de la gauche en 1993.", 'Pierre Bérégovoy', '1992-04-02', '1993-03-29'),
    (6211, 'Édouard Balladur', '1929-05-02', '2026-08-31', 2, "Deuxième cohabitation, avec Mitterrand ; battu à la présidentielle de 1995.", 'Édouard Balladur', '1993-03-29', '1995-05-17'),
    (6212, 'Alain Juppé', '1945-08-15', 'en cours', 2, "Son plan de réforme de la Sécurité sociale déclenche les grandes grèves de 1995. Plus tard maire de Bordeaux.", 'Alain Juppé', '1995-05-17', '1997-06-02'),
    (6213, 'Lionel Jospin', '1937-07-12', '2026-03-22', 3, "Troisième cohabitation : 35 heures, PACS, couverture maladie universelle. Éliminé au premier tour en 2002.", 'Lionel Jospin', '1997-06-02', '2002-05-06'),
    (6214, 'Jean-Pierre Raffarin', '1948-08-03', 'en cours', 1, "Réforme des retraites de 2003 et décentralisation.", 'Jean-Pierre Raffarin', '2002-05-06', '2005-05-31'),
    (6215, 'Dominique de Villepin', '1953-11-14', 'en cours', 2, "Connu pour son discours à l'ONU contre la guerre d'Irak en 2003 ; Premier ministre lors de la crise du CPE.", 'Dominique de Villepin', '2005-05-31', '2007-05-15'),
    (6216, 'François Fillon', '1954-03-04', 'en cours', 2, "Premier ministre pendant tout le mandat de Nicolas Sarkozy ; candidat à la présidentielle en 2017.", 'François Fillon', '2007-05-17', '2012-05-15'),
    (6217, 'Jean-Marc Ayrault', '1950-01-25', 'en cours', 1, "Ancien maire de Nantes ; loi sur le mariage pour tous en 2013.", 'Jean-Marc Ayrault', '2012-05-15', '2014-03-31'),
    (6218, 'Manuel Valls', '1962-08-13', 'en cours', 2, "Premier ministre pendant les attentats de 2015 ; loi Travail.", 'Manuel Valls', '2014-03-31', '2016-12-06'),
    (6219, 'Bernard Cazeneuve', '1963-06-02', 'en cours', 1, "Ancien ministre de l'Intérieur, dernier Premier ministre de François Hollande.", 'Bernard Cazeneuve', '2016-12-06', '2017-05-15'),
    (6220, 'Édouard Philippe', '1970-11-28', 'en cours', 2, "Premier Premier ministre d'Emmanuel Macron ; maire du Havre.", 'Édouard Philippe', '2017-05-15', '2020-07-03'),
    (6221, 'Jean Castex', '1965-06-25', 'en cours', 1, "Chargé du déconfinement et de la gestion du Covid-19.", 'Jean Castex', '2020-07-03', '2022-05-16'),
    (6222, 'Élisabeth Borne', '1961-04-18', 'en cours', 2, "Deuxième femme Premier ministre ; réforme des retraites de 2023 adoptée avec le 49.3.", 'Élisabeth Borne', '2022-05-16', '2024-01-09'),
    (6223, 'Gabriel Attal', '1989-03-16', 'en cours', 2, "Plus jeune Premier ministre de la Ve République, nommé à 34 ans.", 'Gabriel Attal', '2024-01-09', '2024-09-05'),
    (6224, 'Michel Barnier', '1951-01-09', 'en cours', 2, "Ancien négociateur européen du Brexit ; renversé par une motion de censure après trois mois.", 'Michel Barnier', '2024-09-05', '2024-12-13'),
    (6225, 'François Bayrou', '1951-05-25', 'en cours', 2, "Fondateur du MoDem ; il perd un vote de confiance à l'Assemblée en septembre 2025.", 'François Bayrou', '2024-12-13', '2025-09-09'),
    (6226, 'Sébastien Lecornu', '1986-06-11', 'en cours', 2, "Ancien ministre des Armées. Nommé en septembre 2025, il démissionne le 6 octobre et est renommé quatre jours plus tard.", 'Sébastien Lecornu', '2025-09-09', 'en cours'),
]

# (n°, nom, naissance, mort, vers, importance, texte, article, pays)
_GF = [
    (6301, 'Périclès', '-495', '-429', True, 4, "Grand dirigeant d'Athènes à son âge d'or : démocratie, Parthénon. Mort de la peste pendant la guerre du Péloponnèse.", 'Périclès', 'GR'),
    (6302, 'Cicéron', '-106-01-03', '-43-12-07', False, 3, "Avocat et orateur de Rome, défenseur de la République ; tué sur ordre de Marc Antoine.", 'Cicéron', 'IT'),
    (6303, 'Nicolas Machiavel', '1469-05-03', '1527-06-21', False, 3, "Diplomate de Florence, auteur du Prince, livre fondateur de la pensée politique moderne.", 'Nicolas Machiavel', 'IT'),
    (6304, 'Cardinal de Richelieu', '1585-09-09', '1642-12-04', False, 4, "Principal ministre de Louis XIII : il renforce le pouvoir du roi et fonde l'Académie française.", 'Armand Jean du Plessis de Richelieu', 'FR'),
    (6305, 'Cardinal Mazarin', '1602-07-14', '1661-03-09', False, 3, "Successeur de Richelieu, il gouverne pendant l'enfance de Louis XIV et affronte la Fronde.", 'Jules Mazarin', 'FR'),
    (6306, 'Jean-Baptiste Colbert', '1619-08-29', '1683-09-06', False, 3, "Ministre de Louis XIV : manufactures royales, marine, compagnies de commerce.", 'Jean-Baptiste Colbert', 'FR'),
    (6307, 'Benjamin Franklin', '1706-01-17', '1790-04-17', False, 4, "Imprimeur, savant inventeur du paratonnerre, signataire de la Déclaration d'indépendance, ambassadeur en France.", 'Benjamin Franklin', 'US'),
    (6308, 'Olympe de Gouges', '1748-05-07', '1793-11-03', False, 3, "Autrice de la Déclaration des droits de la femme et de la citoyenne ; guillotinée sous la Terreur.", 'Olympe de Gouges', 'FR'),
    (6309, 'Talleyrand', '1754-02-02', '1838-05-17', False, 3, "Diplomate qui sert la Révolution, Napoléon, Louis XVIII et Louis-Philippe ; acteur du congrès de Vienne.", 'Charles-Maurice de Talleyrand-Périgord', 'FR'),
    (6310, 'Maximilien de Robespierre', '1758-05-06', '1794-07-28', False, 4, "Figure de la Révolution, dirigeant pendant la Terreur ; guillotiné le 10 thermidor.", 'Maximilien de Robespierre', 'FR'),
    (6311, 'Georges Danton', '1759-10-26', '1794-04-05', False, 3, "Tribun de la Révolution, partisan de l'indulgence ; guillotiné sur ordre du Comité de salut public.", 'Georges Jacques Danton', 'FR'),
    (6312, 'Klemens von Metternich', '1773-05-15', '1859-06-11', False, 2, "Chancelier autrichien, architecte de l'Europe du congrès de Vienne après Napoléon.", 'Klemens Wenzel von Metternich', 'AT'),
    (6313, 'Giuseppe Garibaldi', '1807-07-04', '1882-06-02', False, 3, "Chef des Chemises rouges, héros de l'unité italienne.", 'Giuseppe Garibaldi', 'IT'),
    (6314, 'Otto von Bismarck', '1815-04-01', '1898-07-30', False, 4, "Chancelier qui réalise l'unité allemande par les armes en 1871 ; crée les premières assurances sociales.", 'Otto von Bismarck', 'DE'),
    (6315, 'Louise Michel', '1830-05-29', '1905-01-09', False, 2, "Institutrice et figure de la Commune de Paris, déportée en Nouvelle-Calédonie.", 'Louise Michel', 'FR'),
    (6316, 'Jules Ferry', '1832-04-05', '1893-03-17', False, 3, "École primaire gratuite, laïque et obligatoire (1881-1882) ; partisan de l'expansion coloniale.", 'Jules Ferry', 'FR'),
    (6317, 'Léon Gambetta', '1838-04-02', '1882-12-31', False, 2, "Il quitte Paris assiégé en ballon en 1870 pour organiser la défense ; fondateur de la République.", 'Léon Gambetta', 'FR'),
    (6318, 'Georges Clemenceau', '1841-09-28', '1929-11-24', False, 4, "Le « Tigre » : défenseur de Dreyfus, puis chef du gouvernement qui mène la France à la victoire de 1918.", 'Georges Clemenceau', 'FR'),
    (6319, 'Jean Jaurès', '1859-09-03', '1914-07-31', False, 4, "Fondateur de L'Humanité et de la SFIO, pacifiste ; assassiné à la veille de la guerre.", 'Jean Jaurès', 'FR'),
    (6320, 'Gandhi', '1869-10-02', '1948-01-30', False, 5, "Mène l'Inde à l'indépendance par la non-violence ; assassiné en 1948.", 'Mohandas Karamchand Gandhi', 'IN'),
    (6321, 'Lénine', '1870-04-22', '1924-01-21', False, 4, "Chef de la révolution bolchevique d'octobre 1917, fondateur de l'URSS.", 'Lénine', 'RU'),
    (6322, 'Léon Blum', '1872-04-09', '1950-03-30', False, 3, "Chef du Front populaire en 1936 : congés payés, semaine de 40 heures.", 'Léon Blum', 'FR'),
    (6323, 'Winston Churchill', '1874-11-30', '1965-01-24', False, 5, "Premier ministre britannique qui refuse de céder à Hitler en 1940 ; prix Nobel de littérature 1953.", 'Winston Churchill', 'GB'),
    (6324, 'Konrad Adenauer', '1876-01-05', '1967-04-19', False, 3, "Premier chancelier de l'Allemagne de l'Ouest, artisan de la réconciliation avec la France.", 'Konrad Adenauer', 'DE'),
    (6325, 'Joseph Staline', '1878-12-18', '1953-03-05', False, 5, "Maître absolu de l'URSS : industrialisation forcée, goulag, grandes purges, victoire sur l'Allemagne nazie.", 'Joseph Staline', 'RU'),
    (6326, 'Mustafa Kemal Atatürk', '1881', '1938-11-10', False, 3, "Fondateur de la Turquie moderne et laïque, son premier président.", 'Mustafa Kemal Atatürk', 'TR'),
    (6327, 'Benito Mussolini', '1883-07-29', '1945-04-28', False, 4, "Fondateur du fascisme, dictateur de l'Italie de 1922 à 1943 ; exécuté par des résistants.", 'Benito Mussolini', 'IT'),
    (6328, 'Robert Schuman', '1886-06-29', '1963-09-04', False, 3, "Sa déclaration du 9 mai 1950 lance la construction européenne.", 'Robert Schuman', 'FR'),
    (6329, 'Jean Monnet', '1888-11-09', '1979-03-16', False, 3, "Inspirateur de la Communauté européenne du charbon et de l'acier, « père de l'Europe ».", 'Jean Monnet', 'FR'),
    (6330, 'Adolf Hitler', '1889-04-20', '1945-04-30', False, 5, "Dictateur nazi de l'Allemagne : il déclenche la Seconde Guerre mondiale et la Shoah. Suicide dans Berlin assiégé.", 'Adolf Hitler', 'DE'),
    (6331, 'Jawaharlal Nehru', '1889-11-14', '1964-05-27', False, 3, "Premier chef du gouvernement de l'Inde indépendante.", 'Jawaharlal Nehru', 'IN'),
    (6332, 'Hô Chi Minh', '1890-05-19', '1969-09-02', False, 3, "Fondateur du Viêt Nam indépendant, chef du Nord pendant les guerres d'Indochine et du Viêt Nam.", 'Hô Chi Minh', 'VN'),
    (6333, 'Mao Zedong', '1893-12-26', '1976-09-09', False, 5, "Fondateur de la République populaire de Chine en 1949 ; Grand Bond en avant et Révolution culturelle, des dizaines de millions de morts.", 'Mao Zedong', 'CN'),
    (6334, 'Golda Meir', '1898-05-03', '1978-12-08', False, 2, "Première ministre d'Israël pendant la guerre du Kippour.", 'Golda Meir', 'IL'),
    (6335, 'Deng Xiaoping', '1904-08-22', '1997-02-19', False, 3, "Il ouvre la Chine à l'économie de marché après Mao ; répression de Tian'anmen en 1989.", 'Deng Xiaoping', 'CN'),
    (6336, 'Pierre Mendès France', '1907-01-11', '1982-10-18', False, 3, "Président du Conseil qui met fin à la guerre d'Indochine en 1954.", 'Pierre Mendès France', 'FR'),
    (6337, 'Gamal Abdel Nasser', '1918-01-15', '1970-09-28', False, 3, "Président de l'Égypte, il nationalise le canal de Suez en 1956.", 'Gamal Abdel Nasser', 'EG'),
    (6338, 'Nelson Mandela', '1918-07-18', '2013-12-05', False, 5, "Vingt-sept ans de prison contre l'apartheid, puis premier président noir de l'Afrique du Sud ; prix Nobel de la paix.", 'Nelson Mandela', 'ZA'),
    (6339, 'Margaret Thatcher', '1925-10-13', '2013-04-08', False, 4, "« La Dame de fer », première femme Premier ministre du Royaume-Uni ; privatisations et guerre des Malouines.", 'Margaret Thatcher', 'GB'),
    (6340, 'Fidel Castro', '1926-08-13', '2016-11-25', False, 3, "Chef de la révolution cubaine de 1959, il dirige Cuba pendant près de cinquante ans.", 'Fidel Castro', 'CU'),
    (6341, 'Simone Veil', '1927-07-13', '2017-06-30', False, 4, "Rescapée d'Auschwitz, elle fait voter la loi sur l'IVG en 1975 ; première présidente du Parlement européen élu.", 'Simone Veil', 'FR'),
    (6342, 'Helmut Kohl', '1930-04-03', '2017-06-16', False, 3, "Chancelier de la réunification allemande en 1990.", 'Helmut Kohl', 'DE'),
    (6343, 'Mikhaïl Gorbatchev', '1931-03-02', '2022-08-30', False, 4, "Dernier dirigeant de l'URSS : perestroïka, fin de la guerre froide ; prix Nobel de la paix 1990.", 'Mikhaïl Gorbatchev', 'RU'),
    (6344, 'Lula', '1945-10-27', 'en cours', False, 2, "Ancien ouvrier métallurgiste, président du Brésil de 2003 à 2010, puis réélu en 2022.", 'Luiz Inácio Lula da Silva', 'BR'),
    (6345, 'Vladimir Poutine', '1952-10-07', 'en cours', False, 4, "Ancien officier du KGB, au pouvoir en Russie depuis 1999 ; il lance l'invasion de l'Ukraine en 2022.", 'Vladimir Poutine', 'RU'),
    (6346, 'Xi Jinping', '1953-06-15', 'en cours', False, 3, "Dirigeant de la Chine depuis 2012, il concentre le pouvoir comme aucun dirigeant depuis Mao.", 'Xi Jinping', 'CN'),
    (6347, 'Angela Merkel', '1954-07-17', 'en cours', False, 4, "Première femme chancelière d'Allemagne, seize ans au pouvoir (2005-2021).", 'Angela Merkel', 'DE'),
    (6348, 'Volodymyr Zelensky', '1978-01-25', 'en cours', False, 3, "Ancien comédien élu président de l'Ukraine en 2019 ; il dirige le pays face à l'invasion russe.", 'Volodymyr Zelensky', 'UA'),
]

LOT_PM = [(k, PM, n, d, m, False, i, True, t, wp(a)) for (k, n, d, m, i, t, a, _, _) in _PM]
LOT_GF = [(k, GF, n, d, m, v, i, True, t, wp(a)) for (k, n, d, m, v, i, t, a, _) in _GF]

PERIODES_PM = {k: ('À Matignon', m1, m2) for (k, *_r, m1, m2) in _PM}

NOUVELLES_FAMILLES_PO = {PM: 'pol', GF: 'pol'}

PAYS_PO = '|'.join(str(r[0]) + ' FR' for r in _PM) + '|' + '|'.join(str(r[0]) + ' ' + r[8] for r in _GF)
