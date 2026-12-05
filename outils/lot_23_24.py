# Grandes épidémies (lot 23) et crises politiques (lot 24) : sources Wikipédia en français
from urllib.parse import quote

EP = 'Grandes épidémies'
CP = 'Crises politiques'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_EP = [
    (1492, EP, "Peste d'Athènes", '-430', '-426', False, 2, False, "Épidémie pendant la guerre du Péloponnèse, racontée par Thucydide ; Périclès en meurt.", wp("Peste d'Athènes")),
    (1493, EP, 'Peste antonine', '165', '180', False, 2, False, "Ramenée d'Orient par les légions, sans doute la variole ; des millions de morts dans l'Empire romain.", wp('Peste antonine')),
    (1494, EP, 'Peste de Cyprien', '249', '262', False, 1, False, "Épidémie qui ravage l'Empire romain pendant la crise du IIIe siècle.", wp('Peste de Cyprien')),
    (1495, EP, 'Peste de Justinien', '541', '549', False, 3, False, "Première grande pandémie de peste connue, partie de l'Égypte jusqu'à Constantinople.", wp('Peste de Justinien')),
    (1496, EP, 'Peste noire', '1347', '1352', False, 5, False, "Arrivée par les navires génois, elle tue entre un tiers et la moitié des Européens.", wp('Peste noire')),
    (1497, EP, 'Premier lazaret à Venise', '1423', None, False, 1, False, "Venise isole les malades sur une île : naissance de la quarantaine organisée.", wp('Lazzaretto Vecchio')),
    (1498, EP, 'Suette anglaise', '1485', '1551', False, 1, False, "Fièvre mystérieuse qui tue en quelques heures, par vagues, surtout en Angleterre ; elle disparaît sans qu'on sache pourquoi.", wp('Suette anglaise')),
    (1499, EP, 'Syphilis en Europe', '1495', None, False, 2, False, "Elle éclate pendant le siège de Naples par l'armée de Charles VIII et se répand partout.", wp('Syphilis histoire')),
    (1500, EP, 'Variole au Mexique', '1520', None, False, 3, False, "Apportée par les Espagnols, elle tue une grande partie des Aztèques de Tenochtitlan ; les maladies européennes déciment les peuples d'Amérique.", wp('Variole Tenochtitlan 1520')),
    (1501, EP, 'Cocoliztli', '1545', '1548', False, 1, False, "Fièvres hémorragiques au Mexique : peut-être 80 % de la population indigène meurt.", wp('Cocoliztli')),
    (1502, EP, 'Peste de Milan', '1629', '1631', False, 1, False, "Environ la moitié de la ville meurt ; Manzoni la raconte dans Les Fiancés.", wp('Peste de Milan 1630')),
    (1503, EP, 'Grande peste de Londres', '1665', '1666', False, 2, False, "Environ 100 000 morts, un quart de la ville, juste avant le grand incendie.", wp('Grande peste de Londres')),
    (1504, EP, 'Peste de Marseille', '1720', '1722', False, 3, False, "Apportée par le navire Grand-Saint-Antoine ; entre un tiers et la moitié des Marseillais meurent. Dernière grande peste en France.", wp('Peste de Marseille (1720)')),
    (1505, EP, 'Fièvre jaune à Philadelphie', '1793', None, False, 1, False, "Un dixième des habitants de la capitale des États-Unis meurt en trois mois.", wp('Épidémie de fièvre jaune de 1793 à Philadelphie')),
    (1506, EP, 'Premier vaccin, par Edward Jenner', '1796-05-14', None, False, 3, False, "Il inocule la vaccine des vaches à un enfant pour le protéger de la variole : le mot « vaccin » vient de là.", wp('Edward Jenner')),
    (1507, EP, 'Fièvre jaune à Saint-Domingue', '1802', '1803', False, 1, False, "Elle décime l'armée envoyée par Bonaparte et aide Haïti à gagner son indépendance.", wp('Expédition de Saint-Domingue')),
    (1508, EP, 'Première pandémie de choléra', '1817', '1824', False, 2, False, "Partie du Bengale, elle gagne l'Asie et le Moyen-Orient ; six autres suivront.", wp('Première pandémie de choléra')),
    (1509, EP, 'Choléra à Paris', '1832-03', '1832-09', False, 2, False, "Environ 18 000 morts, dont le chef du gouvernement Casimir Perier.", wp('Épidémie de choléra de 1832 à Paris')),
    (1510, EP, 'Semmelweis et le lavage des mains', '1847', None, False, 2, False, "À Vienne, il fait chuter la mortalité des accouchées en imposant le lavage des mains ; on se moque de lui.", wp('Ignace Philippe Semmelweis')),
    (1511, EP, 'John Snow et la pompe de Broad Street', '1854', None, False, 2, False, "À Londres, il montre que le choléra se transmet par l'eau en cartographiant les morts autour d'une pompe.", wp('Épidémie de choléra de Broad Street')),
    (1512, EP, 'Troisième pandémie de peste', '1855', '1960', False, 2, False, "Partie du Yunnan en Chine, elle atteint tous les continents par les ports ; plus de 12 millions de morts, surtout en Inde.", wp('Troisième pandémie de peste')),
    (1513, EP, 'Rougeole aux Fidji', '1875', None, False, 1, False, "Rapportée d'Australie, elle tue environ un tiers des habitants, jamais exposés à la maladie.", wp('Épidémie de rougeole aux Fidji 1875')),
    (1514, EP, 'Koch découvre le bacille de la tuberculose', '1882-03-24', None, False, 2, False, "La date est devenue la Journée mondiale de la tuberculose.", wp('Robert Koch')),
    (1515, EP, 'Pasteur et le vaccin contre la rage', '1885-07-06', None, False, 3, False, "Louis Pasteur sauve Joseph Meister, 9 ans, mordu par un chien enragé.", wp('Vaccin contre la rage')),
    (1516, EP, 'Grippe russe', '1889', '1890', False, 1, False, "Première pandémie suivie par le télégraphe et les journaux ; environ un million de morts.", wp('Grippe russe de 1889-1890')),
    (1517, EP, 'Yersin découvre le bacille de la peste', '1894', None, False, 2, False, "À Hong Kong, Alexandre Yersin identifie le microbe, qui porte son nom.", wp('Alexandre Yersin')),
    (1518, EP, 'Encéphalite léthargique', '1915', '1926', False, 1, False, "Maladie mystérieuse qui laisse des malades figés pendant des décennies.", wp('Encéphalite léthargique')),
    (1519, EP, 'Grippe espagnole', '1918', '1920', False, 5, False, "Pandémie de grippe qui fait entre 20 et 50 millions de morts, plus que la Première Guerre mondiale.", wp('Grippe espagnole')),
    (1520, EP, 'Typhus en Russie', '1918', '1922', False, 1, False, "Pendant la guerre civile, le typhus transmis par les poux tue environ trois millions de personnes.", wp('Typhus épidémique Russie 1918')),
    (1521, EP, 'Fleming découvre la pénicilline', '1928-09', None, False, 3, False, "Une moisissure tue ses cultures de bactéries : premier antibiotique, produit en masse à partir de 1943.", wp('Pénicilline')),
    (1522, EP, "Création de l'OMS", '1948-04-07', 'en cours', False, 2, False, "Organisation mondiale de la santé, à Genève ; le 7 avril est la Journée mondiale de la santé.", wp('Organisation mondiale de la santé')),
    (1523, EP, 'Vaccin Salk contre la polio', '1955-04-12', None, False, 2, False, "Annonce de son efficacité ; la poliomyélite paralysait des milliers d'enfants chaque été.", wp('Jonas Salk')),
    (1524, EP, 'Grippe asiatique', '1957', '1958', False, 2, False, "Pandémie partie de Chine, environ 1 à 2 millions de morts.", wp('Grippe asiatique de 1957')),
    (1525, EP, 'Grippe de Hong Kong', '1968', '1969', False, 2, False, "Environ un million de morts dans le monde, dont plus de 30 000 en France, presque sans écho dans la presse.", wp('Grippe de Hong Kong')),
    (1526, EP, 'Découverte du virus Ebola', '1976', None, False, 2, False, "Identifié lors d'une épidémie à Yambuku, au Zaïre, près de la rivière Ebola.", wp('Maladie à virus Ebola')),
    (1527, EP, 'Éradication de la variole', '1980-05-08', None, False, 3, False, "L'OMS déclare la variole disparue : la seule maladie humaine vaincue par la vaccination.", wp('Éradication de la variole')),
    (1528, EP, 'Épidémie de sida', '1981-06-05', 'en cours', False, 4, False, "Premiers cas décrits aux États-Unis ; plus de 40 millions de morts depuis.", wp('Pandémie de sida')),
    (1529, EP, 'Découverte du VIH', '1983-05-20', None, False, 2, False, "À l'Institut Pasteur, l'équipe de Luc Montagnier et Françoise Barré-Sinoussi isole le virus ; prix Nobel en 2008.", wp('Virus de l\'immunodéficience humaine')),
    (1530, EP, 'Trithérapies contre le sida', '1996', None, False, 2, False, "Trois médicaments associés : le sida cesse d'être mortel pour ceux qui y ont accès.", wp('Trithérapie')),
    (1531, EP, 'Crise de la vache folle', '1996-03-20', None, False, 2, False, "Le Royaume-Uni reconnaît que la maladie des bovins peut passer à l'homme ; le bœuf britannique est interdit à l'export.", wp('Crise de la vache folle')),
    (1532, EP, 'Grippe aviaire H5N1', '1997', None, False, 1, False, "Premiers cas humains à Hong Kong ; des millions de volailles sont abattues.", wp('Grippe aviaire H5N1')),
    (1533, EP, 'SRAS', '2002-11', '2003-07', False, 2, False, "Pneumonie partie du sud de la Chine, stoppée par l'isolement des malades ; environ 800 morts.", wp('Syndrome respiratoire aigu sévère')),
    (1534, EP, 'Grippe A (H1N1)', '2009-04', '2010-08-10', False, 1, False, "Pandémie partie du Mexique, moins grave que prévu ; la campagne de vaccination en France est critiquée.", wp('Pandémie de grippe A (H1N1) de 2009-2010')),
    (1535, EP, 'Choléra en Haïti', '2010-10', '2019', False, 1, False, "Apporté par des casques bleus après le séisme ; près de 10 000 morts.", wp('Épidémie de choléra en Haïti')),
    (1536, EP, "Ebola en Afrique de l'Ouest", '2013-12', '2016-06', False, 2, False, "Plus de 11 000 morts en Guinée, au Liberia et en Sierra Leone.", wp("Épidémie de maladie à virus Ebola en Afrique de l'Ouest")),
    (1537, EP, 'Zika', '2015', '2016', False, 1, False, "Virus transmis par les moustiques, surtout au Brésil ; il cause des malformations chez les bébés.", wp('Épidémie de Zika de 2015-2016')),
    (1538, EP, 'Choléra au Yémen', '2016-10', None, False, 1, False, "Pendant la guerre, plus de deux millions de malades : l'une des pires épidémies de choléra récentes.", wp('Épidémie de choléra au Yémen')),
    (1539, EP, 'Pandémie de Covid-19', '2019-12', '2023-05-05', False, 5, False, "Partie de Wuhan, en Chine ; confinements dans le monde entier et des millions de morts. L'OMS lève l'urgence en mai 2023.", wp('Pandémie de Covid-19')),
    (1540, EP, 'Premiers vaccins à ARN messager', '2020-12-02', None, False, 2, False, "Le Royaume-Uni autorise le premier vaccin contre le Covid, mis au point en moins d'un an.", wp('Vaccin à ARN')),
    (1541, EP, 'Mpox', '2022-05', '2023-05', False, 1, False, "La variole du singe se répand hors d'Afrique ; urgence de santé mondiale pendant un an.", wp('Épidémie de mpox de 2022')),
]

LOT_CP = [
    (1542, CP, 'La Fronde', '1648', '1653', False, 3, False, "Révolte des parlementaires puis des princes contre Mazarin pendant l'enfance de Louis XIV, qui ne l'oubliera pas.", wp('La Fronde')),
    (1543, CP, 'Affaire des poisons', '1679', '1682', False, 2, False, "Empoisonneuses et messes noires jusqu'à l'entourage de Louis XIV ; Mme de Montespan est soupçonnée.", wp('Affaire des poisons')),
    (1544, CP, 'Affaire du collier de la reine', '1785', '1786', False, 2, False, "Une escroquerie au nom de Marie-Antoinette, innocente, ruine pourtant sa réputation.", wp('Affaire du collier de la reine')),
    (1545, CP, 'Fuite à Varennes', '1791-06-21', None, False, 3, False, "Louis XVI, en fuite, est reconnu et ramené à Paris : la confiance dans le roi est brisée.", wp('Fuite de Louis XVI et arrestation à Varennes')),
    (1546, CP, 'Coup d\'État du 18 Brumaire', '1799-11-09', None, False, 3, False, "Bonaparte renverse le Directoire et prend le pouvoir comme Premier consul.", wp('Coup d\'État du 18 Brumaire')),
    (1547, CP, 'Les Cent-Jours', '1815-03-01', '1815-07-08', False, 2, False, "Napoléon revient de l'île d'Elbe et reprend le pouvoir jusqu'à Waterloo.", wp('Cent-Jours')),
    (1548, CP, 'Les Trois Glorieuses', '1830-07-27', '1830-07-29', False, 2, False, "Trois jours d'émeutes à Paris chassent Charles X ; Louis-Philippe devient roi.", wp('Trois Glorieuses')),
    (1549, CP, 'Coup d\'État du 2 décembre 1851', '1851-12-02', None, False, 2, False, "Le président Louis-Napoléon Bonaparte dissout l'Assemblée ; il devient Napoléon III un an plus tard.", wp('Coup d\'État du 2 décembre 1851')),
    (1550, CP, 'Commune de Paris', '1871-03-18', '1871-05-28', False, 3, False, "Paris se soulève après la défaite contre la Prusse ; la « semaine sanglante » écrase l'insurrection.", wp('Commune de Paris')),
    (1551, CP, 'Crise du 16 mai 1877', '1877-05-16', '1877-12-13', False, 2, False, "Le président Mac Mahon renvoie le gouvernement et dissout la Chambre, mais les républicains gagnent : le Parlement l'emporte sur le président.", wp('Crise du 16 mai 1877')),
    (1552, CP, 'Crise boulangiste', '1886', '1889', False, 1, False, "Le général Boulanger, très populaire, menace la République puis s'enfuit en Belgique.", wp('Boulangisme')),
    (1553, CP, 'Scandale de Panama', '1892-09', '1893', False, 2, False, "Des députés ont été payés pour soutenir la compagnie du canal de Panama, qui a ruiné les petits épargnants.", wp('Scandale de Panama')),
    (1554, CP, 'Affaire Dreyfus', '1894-10-15', '1906-07-12', False, 4, False, "Un officier juif est condamné à tort pour trahison ; la France se déchire, Zola publie « J'accuse… ! ».", wp('Affaire Dreyfus')),
    (1555, CP, 'Crise de Fachoda', '1898-07-10', '1898-11', False, 1, False, "Français et Britanniques se font face au Soudan ; la France recule.", wp('Crise de Fachoda')),
    (1556, CP, "Crise d'Agadir", '1911-07-01', '1911-11-04', False, 1, False, "L'Allemagne envoie un navire de guerre au Maroc ; la France obtient le Maroc contre une partie du Congo.", wp("Coup d'Agadir")),
    (1557, CP, 'Crise de juillet 1914', '1914-06-28', '1914-08-04', False, 3, False, "Après l'attentat de Sarajevo, les ultimatums et les alliances entraînent l'Europe dans la guerre en cinq semaines.", wp('Crise de juillet')),
    (1558, CP, 'Occupation de la Ruhr', '1923-01-11', '1925-08', False, 1, False, "La France et la Belgique occupent le cœur industriel allemand pour se faire payer les réparations.", wp('Occupation de la Ruhr')),
    (1559, CP, 'Incendie du Reichstag', '1933-02-27', None, False, 2, False, "Hitler s'en sert pour suspendre les libertés et arrêter les communistes.", wp('Incendie du Reichstag')),
    (1560, CP, 'Crise du 6 février 1934', '1934-02-06', None, False, 2, False, "Après l'affaire Stavisky, des ligues d'extrême droite manifestent devant la Chambre ; une quinzaine de morts.", wp('Crise du 6 février 1934')),
    (1561, CP, 'Accords de Munich', '1938-09-30', None, False, 3, False, "France et Royaume-Uni laissent Hitler prendre les Sudètes à la Tchécoslovaquie pour éviter la guerre.", wp('Accords de Munich')),
    (1562, CP, 'Blocus de Berlin', '1948-06-24', '1949-05-12', False, 3, False, "Staline coupe les accès à Berlin-Ouest ; les Alliés ravitaillent la ville par un pont aérien.", wp('Blocus de Berlin')),
    (1563, CP, 'Crise de Suez', '1956-10-29', '1956-11', False, 2, False, "Après la nationalisation du canal par Nasser, Israël, la France et le Royaume-Uni attaquent l'Égypte, puis reculent sous la pression américaine et soviétique.", wp('Crise du canal de Suez')),
    (1564, CP, 'Insurrection de Budapest', '1956-10-23', '1956-11-10', False, 2, False, "Les Hongrois se soulèvent contre le régime communiste ; les chars soviétiques écrasent la révolte.", wp('Insurrection de Budapest')),
    (1565, CP, 'Crise de mai 1958', '1958-05-13', '1958-06-01', False, 2, False, "Un soulèvement à Alger fait tomber la IVe République ; de Gaulle revient au pouvoir.", wp('Crise de mai 1958')),
    (1566, CP, 'Putsch des généraux', '1961-04-21', '1961-04-26', False, 1, False, "Quatre généraux tentent de prendre le pouvoir à Alger contre l'indépendance de l'Algérie ; échec en cinq jours.", wp("Putsch d'Alger (1961)")),
    (1567, CP, 'Construction du mur de Berlin', '1961-08-13', None, False, 3, False, "En une nuit, la RDA coupe Berlin en deux pour empêcher les départs vers l'Ouest.", wp('Mur de Berlin')),
    (1568, CP, 'Crise des missiles de Cuba', '1962-10-16', '1962-10-28', False, 4, False, "Des missiles soviétiques à Cuba : le monde n'a jamais été aussi près d'une guerre nucléaire.", wp('Crise des missiles de Cuba')),
    (1569, CP, 'Printemps de Prague', '1968-01-05', '1968-08-21', False, 2, False, "La Tchécoslovaquie tente un « socialisme à visage humain » ; les chars du pacte de Varsovie y mettent fin.", wp('Printemps de Prague')),
    (1570, CP, 'Mai 68', '1968-05-03', '1968-06-30', False, 3, False, "Révolte étudiante puis grève générale en France ; de Gaulle dissout l'Assemblée et gagne les élections.", wp('Mai 68')),
    (1571, CP, 'Coup d\'État au Chili', '1973-09-11', None, False, 2, False, "Le général Pinochet renverse le président Allende, qui meurt dans le palais présidentiel.", wp('Coup d\'État de 1973 au Chili')),
    (1572, CP, 'Révolution des Œillets', '1974-04-25', None, False, 2, False, "Des militaires renversent la dictature au Portugal presque sans violence.", wp('Révolution des Œillets')),
    (1573, CP, "Crise des otages en Iran", '1979-11-04', '1981-01-20', False, 2, False, "Des étudiants iraniens retiennent 52 Américains à l'ambassade de Téhéran pendant 444 jours.", wp('Crise iranienne des otages')),
    (1574, CP, 'État de guerre en Pologne', '1981-12-13', '1983-07-22', False, 1, False, "Le général Jaruzelski fait taire le syndicat Solidarność.", wp('Loi martiale en Pologne')),
    (1575, CP, 'Manifestations de Tian\'anmen', '1989-04-15', '1989-06-04', False, 3, False, "Les étudiants chinois réclament la démocratie ; l'armée tire sur la foule dans la nuit du 3 au 4 juin.", wp('Manifestations de la place Tian\'anmen')),
    (1576, CP, 'Chute du mur de Berlin', '1989-11-09', None, False, 4, False, "La frontière s'ouvre par surprise ; l'Allemagne est réunifiée moins d'un an plus tard.", wp('Chute du mur de Berlin')),
    (1577, CP, 'Putsch de Moscou', '1991-08-19', '1991-08-21', False, 2, False, "Des communistes conservateurs tentent de renverser Gorbatchev ; Eltsine, debout sur un char, les met en échec.", wp('Putsch de Moscou')),
    (1578, CP, "Fin de l'URSS", '1991-12-26', None, False, 4, False, "Gorbatchev a démissionné la veille ; l'Union soviétique se divise en quinze pays.", wp("Dislocation de l'URSS")),
    (1579, CP, 'Crise constitutionnelle russe', '1993-09-21', '1993-10-04', False, 1, False, "Eltsine dissout le Parlement, qui résiste ; l'armée bombarde la Maison-Blanche de Moscou.", wp('Crise constitutionnelle russe de 1993')),
    (1580, CP, 'Procès en destitution de Bill Clinton', '1998-12-19', '1999-02-12', False, 1, False, "Accusé de parjure dans l'affaire Lewinsky, il est acquitté par le Sénat.", wp('Procédure de destitution de Bill Clinton')),
    (1581, CP, 'Élection Bush contre Gore', '2000-11-07', '2000-12-12', False, 1, False, "Le résultat se joue à quelques centaines de voix en Floride ; la Cour suprême arrête le recomptage.", wp('Élection présidentielle américaine de 2000')),
    (1582, CP, '21 avril 2002', '2002-04-21', None, False, 2, False, "Jean-Marie Le Pen arrive au second tour de la présidentielle devant Lionel Jospin.", wp('Élection présidentielle française de 2002')),
    (1583, CP, 'Non au traité constitutionnel européen', '2005-05-29', None, False, 1, False, "Les Français votent non à 55 %, les Néerlandais trois jours après.", wp('Référendum français sur le traité établissant une constitution pour l\'Europe')),
    (1584, CP, 'Printemps arabe', '2010-12-17', '2012', False, 3, False, "Parti de Tunisie, un mouvement de révoltes renverse les dirigeants de Tunisie, d'Égypte, de Libye et du Yémen.", wp('Printemps arabe')),
    (1585, CP, 'Révolution de Maïdan', '2013-11-21', '2014-02-22', False, 2, False, "Les Ukrainiens manifestent pour l'Europe ; le président prorusse s'enfuit, la Russie annexe ensuite la Crimée.", wp('Euromaïdan')),
    (1586, CP, 'Brexit', '2016-06-23', '2020-01-31', False, 3, False, "Les Britanniques votent à 52 % pour quitter l'Union européenne ; la sortie prend trois ans et demi.", wp('Brexit')),
    (1587, CP, 'Crise catalane', '2017-10-01', '2017-10-27', False, 1, False, "Référendum interdit puis déclaration d'indépendance ; Madrid suspend l'autonomie de la Catalogne.", wp("Crise catalane de 2017")),
    (1588, CP, 'Gilets jaunes', '2018-11-17', '2019', False, 2, False, "Né contre la hausse des taxes sur les carburants, le mouvement occupe ronds-points et Champs-Élysées chaque samedi.", wp('Mouvement des Gilets jaunes')),
    (1589, CP, 'Assaut du Capitole', '2021-01-06', None, False, 2, False, "Des partisans de Donald Trump envahissent le Congrès américain pour empêcher la validation de sa défaite.", wp('Assaut du Capitole')),
    (1590, CP, "Dissolution de l'Assemblée nationale", '2024-06-09', None, False, 1, False, "Après les européennes, Emmanuel Macron dissout l'Assemblée ; aucune majorité ne sort des urnes.", wp("Dissolution de l'Assemblée nationale française de 2024")),
    (1591, CP, 'Loi martiale en Corée du Sud', '2024-12-03', '2025-04-04', False, 1, False, "Le président Yoon la proclame, les députés l'annulent dans la nuit ; il est destitué quatre mois plus tard.", wp('Loi martiale de 2024 en Corée du Sud')),
]

NOUVELLES_FAMILLES_5 = {EP: 'sci', CP: 'pol'}

PAYS_EP_CP = """
1492 GR|1493 IT|1494 IT|1495 TR|1497 IT|1498 GB|1499 IT|1500 MX|1501 MX|1502 IT|1503 GB|1504 FR|1505 US|1506 GB
1507 HT|1508 IN|1509 FR|1510 AT|1511 GB|1512 CN|1513 FJ|1514 DE|1515 FR|1517 FR|1520 RU|1521 GB|1523 US
1526 CD|1528 US|1529 FR|1531 GB|1532 CN|1533 CN|1534 MX|1535 HT|1536 GN|1537 BR|1538 YE|1539 CN|1540 GB
1542 FR|1543 FR|1544 FR|1545 FR|1546 FR|1547 FR|1548 FR|1549 FR|1550 FR|1551 FR|1552 FR|1553 FR|1554 FR
1555 FR,GB|1556 FR,DE|1558 DE|1559 DE|1560 FR|1561 DE|1562 DE|1563 EG|1564 HU|1565 FR|1566 FR|1567 DE
1568 CU,US,RU|1569 CZ|1570 FR|1571 CL|1572 PT|1573 IR,US|1574 PL|1575 CN|1576 DE|1577 RU|1578 RU|1579 RU
1580 US|1581 US|1582 FR|1583 FR|1584 TN|1585 UA|1586 GB|1587 ES|1588 FR|1589 US|1590 FR|1591 KR
"""
