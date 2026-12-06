# Liens vérifiés entre fiches du catalogue : (personne, fiche liée) ou (personne, fiche liée, type).
# Lot 1 (5 décembre 2026) : la fiche liée nomme la personne en toutes lettres comme son auteur, son acteur ou son sujet.
# Écartés à la vérification : homonymes (Henri III d'Angleterre, Sadi Carnot président, Martin Luther King, Indira Gandhi,
# Eugène Christophe, Morris Michtom, Auguste Escoffier, Cabaret Voltaire, colonie de Victoria…) et liens sans rapport réel.
# Ajouter un lot : vérifier chaque paire à la main, puis lancer outils/liens.py.

LIENS = [
    (4520, 2, 'cree'),  # Carl Benz → Brevet de Carl Benz
    (4525, 6),  # Louis Renault → Louis Renault monte la rue Lepic
    (4523, 8, 'cree'),  # Henry Ford → Création de Ford Motor Company
    (4524, 15, 'cree'),  # Ferdinand Porsche → Volkswagen Coccinelle
    (4535, 19, 'cree'),  # Alec Issigonis → Mini
    (4528, 34, 'cree'),  # Ettore Bugatti → Bugatti Royale « Coupé Napoléon »
    (210, 265),  # Mick Jagger → The Rolling Stones
    (214, 269),  # Freddie Mercury → Queen
    (6413, 340, 'cree'),  # Guillaume le Conquérant → Tour de Londres
    (6424, 345, 'cree'),  # François Ier → Château de Chambord
    (6431, 346, 'cree'),  # Henri IV → Pont-Neuf
    (6433, 348, 'cree'),  # Louis XIV → Château de Versailles
    (6433, 349, 'cree'),  # Louis XIV → Hôtel des Invalides
    (102, 350, 'cree'),  # Claude-Nicolas Ledoux → Saline royale d'Arc-et-Senans
    (4511, 353, 'cree'),  # Ferdinand de Lesseps → Canal de Suez
    (105, 354, 'cree'),  # Charles Garnier → Opéra Garnier
    (4516, 357),  # Gustave Eiffel → Statue de la Liberté
    (123, 369, 'cree'),  # Jørn Utzon → Opéra de Sydney
    (122, 372, 'cree'),  # Ieoh Ming Pei → Pyramide du Louvre
    (124, 376, 'cree'),  # Frank Gehry → Musée Guggenheim de Bilbao
    (165, 391),  # Claude Monet → Cathédrale Notre-Dame de Rouen
    (116, 402, 'cree'),  # Le Corbusier → Chapelle Notre-Dame-du-Haut de Ronchamp
    (6409, 403),  # Justinien → Sainte-Sophie de Constantinople
    (140, 422, 'cree'),  # Michel-Ange → Basilique Saint-Pierre de Rome
    (99, 426, 'cree'),  # Christopher Wren → Cathédrale Saint-Paul de Londres
    (436, 498),  # Jesse Owens → Jeux d'été de Berlin 1936
    (438, 500),  # Fanny Blankers-Koen → Jeux d'été de Londres 1948
    (443, 509),  # Jean-Claude Killy → Jeux d'hiver de Grenoble 1968
    (447, 512),  # Mark Spitz → Jeux d'été de Munich 1972
    (458, 514),  # Nadia Comăneci → Jeux d'été de Montréal 1976
    (457, 518),  # Carl Lewis → Jeux d'été de Los Angeles 1984
    (461, 524),  # Marie-José Pérec → Jeux d'été d'Atlanta 1996
    (471, 530),  # Michael Phelps → Jeux d'été de Pékin 2008
    (474, 530),  # Usain Bolt → Jeux d'été de Pékin 2008
    (482, 538),  # Léon Marchand → Jeux d'été de Paris 2024
    (575, 588),  # Émile Reynaud → Pantomimes lumineuses d'Émile Reynaud
    (576, 589),  # Émile Cohl → Fantasmagorie
    (577, 590),  # Winsor McCay → Gertie le dinosaure
    (579, 602),  # Walt Disney → Le Livre de la jungle (Disney)
    (579, 604),  # Walt Disney → Les Aristochats
    (12622, 606),  # Jacques Prévert → Le Roi et l'Oiseau
    (580, 606),  # Paul Grimault → Le Roi et l'Oiseau
    (585, 607),  # Hayao Miyazaki → Création du studio Ghibli
    (584, 607),  # Isao Takahata → Création du studio Ghibli
    (585, 608),  # Hayao Miyazaki → Mon voisin Totoro
    (1330, 609, 'cree'),  # Katsuhiro Ōtomo → Akira
    (13611, 614),  # Robin Williams → Aladdin (Disney)
    (586, 618),  # Michel Ocelot → Kirikou et la Sorcière
    (587, 621),  # Sylvain Chomet → Les Triplettes de Belleville
    (1338, 623, 'cree'),  # Marjane Satrapi → Persepolis (film)
    (4037, 1001, 'cree'),  # Clément Ader → L'Éole de Clément Ader
    (5826, 1047),  # Bertrand Piccard → Tour du monde de Solar Impulse 2
    (6319, 663),  # Jean Jaurès → L'Humanité
    (8633, 682),  # Jean-Paul Sartre → Libération
    (6403, 686),  # Alexandre le Grand → Assassinat de Philippe II de Macédoine
    (6349, 687),  # Jules César → Assassinat de Jules César
    (6474, 695),  # Henri III → Assassinat d'Henri de Guise
    (6474, 696),  # Henri III → Assassinat d'Henri III
    (6431, 697),  # Henri IV → Assassinat d'Henri IV
    (6432, 698),  # Louis XIII → Assassinat de Concini
    (6116, 704),  # Abraham Lincoln → Assassinat d'Abraham Lincoln
    (6124, 710),  # William McKinley → Assassinat de William McKinley
    (6319, 712),  # Jean Jaurès → Assassinat de Jean Jaurès
    (6014, 715),  # Paul Doumer → Assassinat de Paul Doumer
    (6320, 719),  # Gandhi → Assassinat de Gandhi
    (6134, 722),  # John F. Kennedy → Assassinat de John F. Kennedy
    (585, 1261),  # Hayao Miyazaki → Horus, prince du soleil
    (584, 1261),  # Isao Takahata → Horus, prince du soleil
    (1324, 1262, 'cree'),  # Gō Nagai → Mazinger Z
    (1318, 1264, 'cree'),  # Leiji Matsumoto → Yamato, le cuirassé de l'espace
    (1318, 1266, 'cree'),  # Leiji Matsumoto → Albator, le corsaire de l'espace
    (585, 1268),  # Hayao Miyazaki → Le Château de Cagliostro
    (1331, 1271, 'cree'),  # Akira Toriyama → Dragon Ball et Dragon Ball Z
    (584, 1274),  # Isao Takahata → Le Tombeau des lucioles
    (1252, 1277),  # Hideaki Anno → Neon Genesis Evangelion
    (1251, 1278),  # Mamoru Oshii → Ghost in the Shell
    (1340, 1281, 'cree'),  # Eiichirō Oda → One Piece (série)
    (1254, 1284),  # Mamoru Hosoda → Les Enfants loups, Ame et Yuki
    (1255, 1287),  # Makoto Shinkai → Your Name
    (1254, 1288),  # Mamoru Hosoda → Miraï, ma petite sœur
    (1293, 1342, 'cree'),  # Rodolphe Töpffer → Histoire de M. Vieux Bois
    (1296, 1343, 'cree'),  # Wilhelm Busch → Max et Moritz
    (1297, 1344, 'cree'),  # Christophe → La Famille Fenouillard
    (577, 1347),  # Winsor McCay → Little Nemo
    (1300, 1349, 'cree'),  # George Herriman → Krazy Kat
    (1301, 1350, 'cree'),  # Alain Saint-Ogan → Zig et Puce
    (1302, 1356, 'cree'),  # Edgar P. Jacobs → Blake et Mortimer
    (1309, 1357, 'cree'),  # Morris → Lucky Luke
    (1308, 1358, 'cree'),  # Charles M. Schulz → Peanuts
    (1320, 1367, 'cree'),  # Jean-Claude Mézières → Valérian et Laureline
    (1312, 1368, 'cree'),  # Hugo Pratt → Corto Maltese
    (1319, 1371, 'cree'),  # Moebius → Métal hurlant
    (1327, 1374, 'cree'),  # Art Spiegelman → Maus
    (1330, 1376, 'cree'),  # Katsuhiro Ōtomo → Akira (manga)
    (1332, 1378, 'cree'),  # François Schuiten → Les Cités obscures
    (1331, 1380, 'cree'),  # Akira Toriyama → Dragon Ball (manga)
    (1335, 1381, 'cree'),  # Bill Watterson → Calvin et Hobbes
    (1340, 1384, 'cree'),  # Eiichirō Oda → One Piece (manga)
    (1338, 1387, 'cree'),  # Marjane Satrapi → Persepolis
    (1339, 1388, 'cree'),  # Joann Sfar → Le Chat du rabbin
    (1341, 1390, 'cree'),  # Riad Sattouf → L'Arabe du futur
    (1341, 1391, 'cree'),  # Riad Sattouf → Les Cahiers d'Esther
    (6429, 1394),  # Élisabeth Ire → Compagnie anglaise des Indes orientales
    (4349, 1430),  # Bill Gates → Microsoft
    (4348, 1431),  # Steve Jobs → Apple
    (6428, 1447),  # Philippe II d'Espagne → Première banqueroute de Philippe II d'Espagne
    (6433, 1449),  # Louis XIV → Grande famine de 1693-1694
    (6301, 1492),  # Périclès → Peste d'Athènes
    (6409, 1495),  # Justinien → Peste de Justinien
    (6470, 1499),  # Charles VIII → Syphilis en Europe
    (5213, 1506),  # Edward Jenner → Premier vaccin, par Edward Jenner
    (7037, 1515),  # Louis Pasteur → Pasteur et le vaccin contre la rage
    (5249, 1529),  # Françoise Barré-Sinoussi → Découverte du VIH
    (6433, 1542),  # Louis XIV → La Fronde
    (6433, 5909),  # Louis XIV → Procès de la Voisin (affaire des poisons)
    (6440, 1545),  # Louis XVI → Fuite à Varennes
    (6443, 1548),  # Charles X → Les Trois Glorieuses
    (6001, 1549),  # Louis-Napoléon Bonaparte → Coup d'État du 2 décembre 1851
    (6141, 1580),  # Bill Clinton → Procès en destitution de Bill Clinton
    (6213, 1582),  # Lionel Jospin → 21 avril 2002
    (6144, 1589),  # Donald Trump → Assaut du Capitole
    (6025, 1590),  # Emmanuel Macron → Dissolution de l'Assemblée nationale
    (4601, 4007, 'cree'),  # Galilée → La lunette astronomique
    (4029, 4011, 'cree'),  # Benjamin Franklin → Le paratonnerre
    (4031, 4013, 'cree'),  # Nicolas Appert → La conserve
    (4035, 4014, 'cree'),  # Louis Braille → L'alphabet braille
    (4033, 4015, 'cree'),  # Barthélemy Thimonnier → La machine à coudre
    (4036, 4016, 'cree'),  # Alfred Nobel → La dynamite
    (4038, 4017, 'cree'),  # Thomas Edison → Le phonographe
    (4042, 4021, 'cree'),  # Percy Spencer → Le four à micro-ondes
    (4043, 4022, 'cree'),  # George de Mestral → Le Velcro
    (4045, 4024, 'cree'),  # Roland Moreno → La carte à puce
    (116, 4106, 'cree'),  # Le Corbusier → Chaise longue LC4
    (116, 4107, 'cree'),  # Le Corbusier → Fauteuil Grand Confort LC2
    (117, 4109, 'cree'),  # Alvar Aalto → Fauteuil Paimio d'Alvar Aalto
    (120, 4120, 'cree'),  # Eero Saarinen → Chaise et table Tulipe d'Eero Saarinen
    (117, 4210),  # Alvar Aalto → Vase Savoy d'Alvar Aalto
    (4337, 4301),  # Blaise Pascal → La Pascaline
    (4339, 4304),  # Ada Lovelace → Le premier programme, par Ada Lovelace
    (4340, 4305),  # George Boole → L'algèbre de Boole
    (4344, 4307),  # Alan Turing → La machine de Turing
    (4343, 4308),  # Konrad Zuse → Le Z3 de Konrad Zuse
    (4345, 4316),  # Douglas Engelbart → La démonstration de la souris
    (4350, 4328),  # Tim Berners-Lee → Le World Wide Web
    (4351, 4329),  # Linus Torvalds → Linux
    (4348, 4334),  # Steve Jobs → L'iPhone
    (201, 4411),  # Elvis Presley → BMW 507
    (4534, 4413, 'cree'),  # Dante Giacosa → Fiat 500
    (454, 4439),  # Ayrton Senna → Honda NSX
    (4528, 4441),  # Ettore Bugatti → Bugatti EB110
    (4718, 4719),  # Mahomet → L'Hégire
    (4718, 4721),  # Mahomet → Bataille de Karbala
    (4729, 4728),  # Martin Luther → Les 95 thèses de Luther
    (6423, 4731),  # Henri VIII → Naissance de l'Église d'Angleterre
    (6433, 4733),  # Louis XIV → Édit de Nantes
    (6431, 4733),  # Henri IV → Édit de Nantes
    (4901, 4902),  # Ian Fleming → Casino Royale, premier roman de James Bond
    (208, 4910),  # Paul McCartney → Vivre et laisser mourir
    (12622, 5006),  # Jacques Prévert → Quai des brumes
    (12622, 5008),  # Jacques Prévert → Les Enfants du paradis
    (190, 5011),  # Yves Montand → Le Salaire de la peur
    (8549, 5016),  # Marguerite Duras → Hiroshima mon amour
    (190, 5027),  # Yves Montand → Jean de Florette
    (7107, 5308, 'courant'),  # Paul Poiret → La fin du corset
    (7122, 5317, 'courant'),  # Mary Quant → La minijupe et le Swinging London
    (7128, 5319, 'courant'),  # Yves Saint Laurent → Le smoking pour femme
    (7132, 10123, 'courant'),  # Vivienne Westwood → Le punk
    (7134, 5323, 'courant'),  # Rei Kawakubo → Les créateurs japonais à Paris
    (7136, 5323, 'courant'),  # Yohji Yamamoto → Les créateurs japonais à Paris
    (7135, 5327, 'courant'),  # Calvin Klein → Le minimalisme des années 1990
    (201, 7221),  # Elvis Presley → Rockabilly
    (215, 7229),  # David Bowie → Glam rock
    (140, 5409, 'courant'),  # Michel-Ange → La Haute Renaissance
    (138, 5409, 'courant'),  # Léonard de Vinci → La Haute Renaissance
    (141, 5409, 'courant'),  # Raphaël → La Haute Renaissance
    (142, 5411, 'courant'),  # Titien → L'école de Venise
    (151, 5415, 'courant'),  # Rembrandt → Le Siècle d'or hollandais
    (111, 5519, 'courant'),  # Frank Lloyd Wright → L'architecture organique
    (116, 5523, 'courant'),  # Le Corbusier → Le Mouvement moderne
    (8602, 5901),  # Socrate → Procès de Socrate
    (6417, 5902),  # Philippe le Bel → Procès des Templiers
    (9215, 5905),  # Thomas More → Procès de Thomas More
    (6423, 5905),  # Henri VIII → Procès de Thomas More
    (4601, 5906),  # Galilée → Procès de Galilée
    (6433, 5908),  # Louis XIV → Procès de Fouquet
    (8616, 5911),  # Voltaire → Affaire Calas
    (6440, 5912),  # Louis XVI → Procès de Louis XVI
    (8537, 5916),  # Oscar Wilde → Procès d'Oscar Wilde
    (6338, 5929),  # Nelson Mandela → Procès de Rivonia
    (10431, 5930),  # Gisèle Halimi → Procès de Bobigny
    (453, 8212),  # Yannick Noah → Yannick Noah gagne Roland-Garros
    (462, 8213),  # Steffi Graf → Le Grand Chelem doré de Steffi Graf
    (463, 8312),  # Michael Schumacher → Cinquième titre de Fangio
    (454, 8316),  # Ayrton Senna → Mort d'Ayrton Senna
    (469, 8317),  # Lewis Hamilton → Septième titre de Michael Schumacher
    (463, 8317),  # Michael Schumacher → Septième titre de Michael Schumacher
    (433, 8405),  # Babe Ruth → Yankee Stadium
    (4530, 8701, 'cree'),  # Robert Goddard → Première fusée à carburant liquide
    (6308, 8807, 'cree'),  # Olympe de Gouges → Déclaration des droits de la femme
    (6316, 8814, 'cree'),  # Jules Ferry → École gratuite, obligatoire et laïque
    (6321, 9816),  # Lénine → Révolution d'Octobre
    (6340, 9817),  # Fidel Castro → La révolution cubaine
    (11515, 9817),  # Che Guevara → La révolution cubaine
    (6402, 10005),  # Ramsès II → Nouvel Empire égyptien
    (10401, 10005),  # Hatchepsout → Nouvel Empire égyptien
    (6401, 10005),  # Toutânkhamon → Nouvel Empire égyptien
    (6406, 10007),  # Auguste → République romaine
    (6406, 10012),  # Auguste → Empire romain
    (6411, 10019),  # Charlemagne → Empire carolingien
    (6415, 10023),  # Gengis Khan → Empire mongol
    (6418, 10024),  # Mansa Moussa → Empire du Mali
    (5707, 10026),  # Zheng He → Dynastie Ming
    (6435, 10033),  # Pierre le Grand → Empire russe
    (6447, 10037),  # Guillaume II → Empire allemand
    (249, 10113, 'courant'),  # Chuck Berry → Le rock'n'roll
    (201, 10113, 'courant'),  # Elvis Presley → Le rock'n'roll
    (209, 10115, 'courant'),  # Johnny Hallyday → Les yé-yé
    (212, 10115, 'courant'),  # Françoise Hardy → Les yé-yé
    (198, 10116, 'courant'),  # Ray Charles → La soul
    (207, 10116, 'courant'),  # Aretha Franklin → La soul
    (213, 10117, 'courant'),  # Bob Marley → Le reggae
    (6402, 10201),  # Ramsès II → Traité de Qadesh
    (6411, 10202),  # Charlemagne → Traité de Verdun
    (6403, 10306),  # Alexandre le Grand → Fondation d'Alexandrie
    (5719, 10316),  # Samuel de Champlain → Fondation de Québec
    (6435, 10319),  # Pierre le Grand → Fondation de Saint-Pétersbourg
    (119, 10326),  # Oscar Niemeyer → Inauguration de Brasília
    (134, 10501, 'cree'),  # Jan van Eyck → Les Époux Arnolfini
    (138, 10503, 'cree'),  # Léonard de Vinci → La Cène
    (137, 10504, 'cree'),  # Jérôme Bosch → Le Jardin des délices
    (138, 10505, 'cree'),  # Léonard de Vinci → La Joconde
    (140, 10506, 'cree'),  # Michel-Ange → Le plafond de la chapelle Sixtine
    (141, 10507, 'cree'),  # Raphaël → L'École d'Athènes
    (143, 10508, 'cree'),  # Pieter Bruegel l'Ancien → Les Chasseurs dans la neige
    (151, 10509, 'cree'),  # Rembrandt → La Ronde de nuit
    (1292, 10518),  # Hokusai → La Grande Vague de Kanagawa
    (179, 10534, 'cree'),  # Frida Kahlo → Les Deux Frida
    (6439, 10604),  # Catherine II → Musée de l'Ermitage
    (111, 10614, 'cree'),  # Frank Lloyd Wright → Musée Guggenheim de New York
    (190, 10805, 'cree'),  # Yves Montand → Les Feuilles mortes
    (185, 10806, 'cree'),  # Charles Trenet → La Mer
    (186, 10807, 'cree'),  # Édith Piaf → La Vie en rose
    (437, 10808),  # Marcel Cerdan → Hymne à l'amour
    (196, 10811, 'cree'),  # Jacques Brel → Ne me quitte pas
    (212, 10813, 'cree'),  # Françoise Hardy → Tous les garçons et les filles
    (195, 10814, 'cree'),  # Serge Gainsbourg → La Javanaise
    (194, 10814),  # Juliette Gréco → La Javanaise
    (197, 10815, 'cree'),  # Barbara → Göttingen
    (193, 10816, 'cree'),  # Charles Aznavour → La Bohème d'Aznavour
    (203, 10817, 'cree'),  # Claude François → Comme d'habitude
    (188, 10817),  # Frank Sinatra → Comme d'habitude
    (209, 10819, 'cree'),  # Johnny Hallyday → Que je t'aime
    (197, 10821, 'cree'),  # Barbara → L'Aigle noir
    (203, 10823, 'cree'),  # Claude François → Alexandrie Alexandra
    (217, 10825, 'cree'),  # Michel Sardou → Les Lacs du Connemara
    (189, 10827),  # Ella Fitzgerald → Ella, elle l'a
    (232, 10829, 'cree'),  # Stromae → Alors on danse
    (8501, 11003),  # Homère → L'Iliade et l'Odyssée
    (8555, 11126, 'cree'),  # J. K. Rowling → Harry Potter à l'école des sorciers
    (9103, 11202, 'cree'),  # Boccace → Le Décaméron
    (8515, 11209, 'cree'),  # Molière → Tartuffe
    (8616, 11214, 'cree'),  # Voltaire → Candide
    (8519, 11215, 'cree'),  # Jane Austen → Orgueil et Préjugés
    (8520, 11217, 'cree'),  # Stendhal → Le Rouge et le Noir
    (8523, 11221, 'cree'),  # Victor Hugo → Les Misérables
    (8532, 11224, 'cree'),  # Jules Verne → Vingt Mille Lieues sous les mers
    (6320, 11409),  # Gandhi → La marche du sel
    (6410, 11601),  # Clovis → Baptême de Clovis
    (6424, 11603),  # François Ier → Ordonnance de Villers-Cotterêts
    (6433, 11604),  # Louis XIV → La cour s'installe à Versailles
    (6442, 11609),  # Louis XVIII → La Restauration
    (6443, 11609),  # Charles X → La Restauration
    (6021, 11620),  # François Mitterrand → Première alternance de la Ve République
    (8515, 12105, 'cree'),  # Molière → Dom Juan
    (8515, 12106, 'cree'),  # Molière → Le Misanthrope
    (8515, 12107, 'cree'),  # Molière → Le Malade imaginaire
    (6440, 12110),  # Louis XVI → Le Mariage de Figaro
    (8523, 12111, 'cree'),  # Victor Hugo → Hernani et sa « bataille »
    (8523, 12113, 'cree'),  # Victor Hugo → Ruy Blas
    (6301, 12301, 'cree'),  # Périclès → Oraison funèbre de Périclès
    (6302, 12302, 'cree'),  # Cicéron → Première Catilinaire de Cicéron
    (8523, 12304, 'cree'),  # Victor Hugo → Victor Hugo contre la misère
    (6320, 12309, 'cree'),  # Gandhi → « Quit India » de Gandhi
    (12706, 12314),  # Jean Moulin → Malraux accueille Jean Moulin au Panthéon
    (6022, 12317, 'cree'),  # Jacques Chirac → Discours du Vél' d'Hiv de Jacques Chirac
    (459, 12407),  # Michael Jordan → Le sixième titre de Michael Jordan
    (468, 12408),  # Tony Parker → La France championne d'Europe
    (6433, 12501),  # Louis XIV → Académie royale de danse
    (223, 12514),  # Michael Jackson → Le moonwalk de Michael Jackson
    (12706, 12705),  # Jean Moulin → Fondation du Conseil national de la Résistance
    (6339, 12918),  # Margaret Thatcher → Grève des mineurs britanniques
    (10428, 13009),  # Eva Perón → Evita
    (436, 13101),  # Jesse Owens → Jesse Owens bat cinq records en 45 minutes
    (457, 13105),  # Carl Lewis → Premiers championnats du monde d'athlétisme
    (474, 13109),  # Usain Bolt → Usain Bolt court le 100 m en 9 s 58
    (460, 13110),  # Sergueï Bubka → Lavillenie bat le record de Bubka
    (6433, 13210),  # Louis XIV → La fête de Vaux-le-Vicomte
    (7128, 13215),  # Yves Saint Laurent → Jardin Majorelle
    (4036, 13302),  # Alfred Nobel → Premiers prix Nobel
    (5824, 13511),  # Philippe Petit → Philippe Petit entre les tours jumelles
    (211, 13705),  # Janis Joplin → Festival de Monterey
    (255, 13705),  # Jimi Hendrix → Festival de Monterey
    (255, 13707),  # Jimi Hendrix → Festival de l'île de Wight 1970
    (6401, 14010),  # Toutânkhamon → Toutânkhamon au Petit Palais
    (6413, 14102),  # Guillaume le Conquérant → Château de Windsor
    (10409, 14107),  # Catherine de Médicis → Château de Chenonceau
    (6424, 14108),  # François Ier → Château de Fontainebleau
    (6403, 3003),  # Alexandre le Grand → Conquêtes d'Alexandre le Grand
    (6349, 3005),  # Jules César → Guerre des Gaules
    (6431, 3009),  # Henri IV → Guerres de Religion en France
    (6433, 3011),  # Louis XIV → Guerre de Succession d'Espagne
    (5222, 3015),  # Florence Nightingale → Guerre de Crimée
    (6332, 3022),  # Hô Chi Minh → Guerre d'Indochine
    (6144, 3038),  # Donald Trump → Guerre des douze jours
    (6402, 3051),  # Ramsès II → Bataille de Qadesh
    (6403, 3055),  # Alexandre le Grand → Bataille de Gaugamèles
    (6488, 3058),  # Charles Martel → Bataille de Poitiers (732)
    (6413, 3059),  # Guillaume le Conquérant → Bataille de Hastings
    (6414, 3061),  # Philippe Auguste → Bataille de Bouvines
    (6420, 3063),  # Charles VII → Jeanne d'Arc délivre Orléans
    (6428, 3067),  # Philippe II d'Espagne → Défaite de l'Invincible Armada
    (7001, 9304, 'cree'),  # Thalès → Théorème de Thalès
    (7005, 9307, 'cree'),  # Euclide → Les Éléments d'Euclide
    (4026, 9308, 'cree'),  # Archimède → Archimède encadre π
    (5202, 9313, 'cree'),  # Brahmagupta → Le zéro comme nombre, en Inde
    (7010, 9314, 'cree'),  # Al-Khwârizmî → L'algèbre d'Al-Khwârizmî
    (7012, 9315, 'cree'),  # Fibonacci → Liber abaci de Fibonacci
    (5205, 9320, 'cree'),  # John Napier → Les logarithmes
    (5228, 9334),  # Sofia Kovalevskaïa → Sofia Kovalevskaïa, docteure
    (5230, 9335, 'cree'),  # David Hilbert → Les 23 problèmes de Hilbert
    (4628, 9337, 'cree'),  # Emmy Noether → Théorème de Noether
    (5238, 9338, 'cree'),  # Kurt Gödel → Théorèmes d'incomplétude de Gödel
    (5245, 9342, 'cree'),  # Benoît Mandelbrot → Les fractales
    (5250, 9345, 'cree'),  # Andrew Wiles → Démonstration du théorème de Fermat
    (5251, 9348, 'cree'),  # Grigori Perelman → Conjecture de Poincaré démontrée
    (5252, 9350),  # Maryam Mirzakhani → Maryam Mirzakhani, médaille Fields
    (7001, 9403),  # Thalès → L'éclipse de Thalès
    (5201, 9405, 'cree'),  # Hipparque → Hipparque et le catalogue des étoiles
    (7007, 9406, 'cree'),  # Ptolémée → L'Almageste de Ptolémée
    (4601, 9414, 'cree'),  # Galilée → Galilée découvre les lunes de Jupiter
    (5210, 9422, 'cree'),  # Charles Messier → Catalogue de Messier
    (5212, 9423, 'cree'),  # William Herschel → Découverte d'Uranus
    (5233, 9431, 'cree'),  # Henrietta Leavitt → Henrietta Leavitt et les céphéides
    (5235, 9434, 'cree'),  # Cecilia Payne → Cecilia Payne : de quoi sont faites les étoiles
    (5246, 9442, 'cree'),  # Vera Rubin → Vera Rubin et la matière noire
    (5248, 9444, 'cree'),  # Michel Mayor → Première exoplanète
    (7008, 9506),  # Galien → Paracelse et les remèdes chimiques
    (5207, 9507, 'cree'),  # Robert Boyle → Le Chimiste sceptique de Boyle
    (4610, 9519, 'cree'),  # Michael Faraday → Découverte du benzène
    (5218, 9520, 'cree'),  # Friedrich Wöhler → Synthèse de l'urée
    (4034, 9521, 'cree'),  # Charles Goodyear → Vulcanisation du caoutchouc
    (4623, 9532, 'cree'),  # Marie Curie → Polonium et radium
    (5232, 9534, 'cree'),  # Fritz Haber → Synthèse de l'ammoniac
    (5236, 9540, 'cree'),  # Linus Pauling → La Nature de la liaison chimique
    (7004, 9701, 'cree'),  # Aristote → Aristote classe les animaux
    (7004, 9702),  # Aristote → Théophraste, père de la botanique
    (7025, 9711, 'cree'),  # Buffon → Histoire naturelle de Buffon
    (5229, 9726, 'cree'),  # Santiago Ramón y Cajal → Cajal et les neurones
    (5237, 9733, 'cree'),  # Barbara McClintock → Barbara McClintock et les gènes sauteurs
    (7046, 9734, 'cree'),  # Rosalind Franklin → La double hélice de l'ADN
    (7048, 9735, 'cree'),  # Jane Goodall → Jane Goodall arrive à Gombe
    (7045, 9738, 'cree'),  # Rachel Carson → Printemps silencieux
    (7050, 9749, 'cree'),  # Emmanuelle Charpentier → Les ciseaux génétiques CRISPR
    (7003, 9904, 'cree'),  # Hippocrate → Le serment d'Hippocrate
    (7011, 9907, 'cree'),  # Avicenne → Le Canon de la médecine d'Avicenne
    (7008, 9910),  # Galien → La Fabrica de Vésale
    (7014, 9911, 'cree'),  # Ambroise Paré → Ambroise Paré et la ligature
    (5222, 9919),  # Florence Nightingale → Florence Nightingale à Scutari
    (5244, 9937, 'cree'),  # Christiaan Barnard → Première greffe du cœur
    (4029, 19008, 'cree'),  # Benjamin Franklin → Carte du Gulf Stream
    (7025, 19010, 'cree'),  # Buffon → Buffon et l'âge de la Terre
    (5215, 19014, 'cree'),  # Joseph Fourier → L'effet de serre
    (6349, 19108),  # Jules César → Le calendrier julien
    (5203, 19112, 'cree'),  # Omar Khayyam → Le calendrier d'Omar Khayyam
    (6473, 19120),  # Charles IX → L'année commence le 1er janvier
    (4601, 19123, 'cree'),  # Galilée → Galilée et le pendule
    (4509, 19204, 'cree'),  # George Stephenson → Ligne Stockton–Darlington
    (138, 19302),  # Léonard de Vinci → Les machines volantes de Léonard de Vinci
    (5806, 19317),  # Roland Garros → Roland Garros traverse la Méditerranée
    (4532, 19324, 'cree'),  # Igor Sikorsky → L'hélicoptère de Sikorsky
    (5826, 19332),  # Bertrand Piccard → Tour du monde en ballon
    (4030, 19406, 'cree'),  # James Watt → La machine à vapeur de Watt
    (4607, 19407, 'cree'),  # Alessandro Volta → La pile de Volta
    (4610, 19409, 'cree'),  # Michael Faraday → L'induction électromagnétique
    (4515, 19414, 'cree'),  # Zénobe Gramme → La dynamo de Gramme
    (4636, 19424, 'cree'),  # Enrico Fermi → Premier réacteur nucléaire
    (4620, 19516, 'cree'),  # Heinrich Hertz → Les ondes de Hertz
    (4044, 19527, 'cree'),  # Hedy Lamarr → Le brevet d'Hedy Lamarr
    (6431, 19615),  # Henri IV → Théâtre d'agriculture d'Olivier de Serres
    (6440, 19618),  # Louis XVI → Parmentier et la pomme de terre
    (6335, 19747),  # Deng Xiaoping → Les terres rares chinoises
    (9224, 19820),  # Adam Smith → La Richesse des nations
    (4026, 19901, 'cree'),  # Archimède → La poussée d'Archimède
    (4601, 19904, 'cree'),  # Galilée → Galilée et la chute des corps
    (4609, 19916, 'cree'),  # Augustin Fresnel → La lentille de Fresnel
    (4611, 19917, 'cree'),  # Sadi Carnot → Les Réflexions de Sadi Carnot
    (4617, 19926, 'cree'),  # Wilhelm Röntgen → Les rayons X
    (4618, 19927, 'cree'),  # Henri Becquerel → La radioactivité
    (4621, 19929, 'cree'),  # Max Planck → Les quanta de Planck
    (4624, 19931, 'cree'),  # Ernest Rutherford → Le noyau atomique
    (4631, 19935, 'cree'),  # Louis de Broglie → Les ondes de matière
    (4637, 19936, 'cree'),  # Werner Heisenberg → Le principe d'incertitude
    (4623, 19937),  # Marie Curie → Le congrès Solvay de 1927
    (4634, 19940, 'cree'),  # Frédéric Joliot-Curie → La radioactivité artificielle
    (4626, 19941, 'cree'),  # Lise Meitner → La fission nucléaire
    (8616, 20016),  # Voltaire → Le café Procope
    (13609, 20042),  # Coluche → Les Restos du cœur
    (5610, 20119),  # Jacob Riis → How the Other Half Lives
    (116, 20131),  # Le Corbusier → La Cité radieuse
    (6429, 20211),  # Élisabeth Ire → La chasse d'eau de Harington
    (4718, 20308),  # Mahomet → Premier Aïd el-Fitr
    (6473, 20316),  # Charles IX → Le muguet du 1er mai
    (6445, 20322),  # Victoria → La robe de mariée blanche
    (10420, 20334),  # Clara Zetkin → Journée internationale des femmes
    (6401, 20401),  # Toutânkhamon → Le senet
    (6428, 20408),  # Philippe II d'Espagne → Le jeu de l'oie
    (6125, 20415),  # Theodore Roosevelt → L'ours en peluche
    (8603, 20502),  # Platon → L'Académie de Platon
    (7004, 20503),  # Aristote → Le Lycée d'Aristote
    (6411, 20505),  # Charlemagne → Charlemagne et les écoles
    (6414, 20510),  # Philippe Auguste → L'université de Paris
    (6424, 20511),  # François Ier → Le Collège de France
    (6440, 20606),  # Louis XVI → Turgot supprime les corporations
    (4523, 20623),  # Henry Ford → Les 5 dollars par jour de Ford

    # Lot 2 (5 décembre 2026) : noms cités dans les fiches d'architectes, peintres, musiciens, écrivains, dessinateurs,
    # inventeurs, savants, stylistes et dans les courants, relus un par un. Troisième valeur : type du lien
    # (cree : la personne en est l'auteur ; courant : elle en est une figure ; sans type : lié à).
    # Architectes
    (84, 336, 'cree'),  # Ictinos → Parthénon
    (88, 403, 'cree'),  # Isidore de Milet → Sainte-Sophie de Constantinople
    (98, 348, 'cree'),  # Louis Le Vau → Château de Versailles
    (100, 348, 'cree'),  # Jules Hardouin-Mansart → Château de Versailles
    (100, 349, 'cree'),  # Jules Hardouin-Mansart → Hôtel des Invalides
    (87, 403, 'cree'),  # Anthémius de Tralles → Sainte-Sophie de Constantinople
    (90, 415, 'lie'),  # Filippo Brunelleschi → Cathédrale de Florence
    (90, 5508, 'courant'),  # Filippo Brunelleschi → L'architecture de la Renaissance
    (92, 422, 'cree'),  # Donato Bramante → Basilique Saint-Pierre de Rome
    (94, 5512, 'influence'),  # Andrea Palladio → Le palladianisme
    (96, 422, 'lie'),  # Gian Lorenzo Bernini (le Bernin) → Basilique Saint-Pierre de Rome
    (96, 5510, 'courant'),  # Gian Lorenzo Bernini (le Bernin) → L'architecture baroque
    (97, 5510, 'courant'),  # Francesco Borromini → L'architecture baroque
    (104, 386),  # Eugène Viollet-le-Duc → Notre-Dame de Paris (restauration)
    (104, 5514, 'courant'),  # Eugène Viollet-le-Duc → Le néogothique
    (107, 428, 'cree'),  # Antoni Gaudí → Sagrada Família
    (107, 5518, 'courant'),  # Antoni Gaudí → L'Art nouveau
    (109, 5518, 'courant'),  # Victor Horta → L'Art nouveau
    (110, 5518, 'courant'),  # Hector Guimard → L'Art nouveau
    (113, 5520, 'courant'),  # Walter Gropius → Le Bauhaus
    (114, 4108, 'cree'),  # Ludwig Mies van der Rohe → Fauteuil Barcelona
    (114, 5523, 'courant'),  # Ludwig Mies van der Rohe → Le Mouvement moderne
    (124, 5528, 'courant'),  # Frank Gehry → Le déconstructivisme
    (125, 370, 'cree'),  # Richard Rogers → Centre Pompidou
    (126, 381, 'cree'),  # Norman Foster → Viaduc de Millau
    (127, 370, 'cree'),  # Renzo Piano → Centre Pompidou
    (131, 10617, 'cree'),  # Jean Nouvel → Musée du quai Branly
    (131, 10619, 'cree'),  # Jean Nouvel → Louvre Abu Dhabi
    (132, 5528, 'courant'),  # Zaha Hadid → Le déconstructivisme
    # Aventuriers
    (5821, 19332),  # Steve Fossett → Tour du monde en ballon
    # Chanteuses et chanteurs
    (186, 10808, 'cree'),  # Édith Piaf → Hymne à l'amour
    (186, 10809, 'cree'),  # Édith Piaf → Sous le ciel de Paris
    (186, 10812, 'cree'),  # Édith Piaf → Non, je ne regrette rien
    (195, 10818, 'cree'),  # Serge Gainsbourg → Je t'aime… moi non plus
    (204, 10113, 'courant'),  # Tina Turner → Le rock'n'roll
    # Compositeurs
    (286, 10103, 'cree'),  # Claudio Monteverdi → Naissance de l'opéra : l'Orfeo
    (287, 10104, 'courant'),  # Jean-Baptiste Lully → La musique baroque
    (291, 10104, 'courant'),  # Antonio Vivaldi → La musique baroque
    (292, 10104, 'courant'),  # Jean-Philippe Rameau → La musique baroque
    (293, 10104, 'courant'),  # Jean-Sébastien Bach → La musique baroque
    (294, 10104, 'courant'),  # Georg Friedrich Haendel → La musique baroque
    (297, 10105, 'courant'),  # Joseph Haydn → La musique classique (période)
    (298, 10105, 'courant'),  # Wolfgang Amadeus Mozart → La musique classique (période)
    (298, 10701, 'cree'),  # Wolfgang Amadeus Mozart → Les Noces de Figaro
    (298, 10702, 'cree'),  # Wolfgang Amadeus Mozart → Don Giovanni
    (298, 10703, 'cree'),  # Wolfgang Amadeus Mozart → La Flûte enchantée
    (298, 13701),  # Wolfgang Amadeus Mozart → Premier festival de Salzbourg
    (299, 10105, 'courant'),  # Ludwig van Beethoven → La musique classique (période)
    (303, 10106, 'courant'),  # Frédéric Chopin → La musique romantique
    (305, 10106, 'courant'),  # Franz Liszt → La musique romantique
    (306, 10708, 'cree'),  # Richard Wagner → Tristan et Isolde
    (307, 10106, 'courant'),  # Giuseppe Verdi → La musique romantique
    (307, 10706, 'cree'),  # Giuseppe Verdi → Rigoletto
    (307, 10707, 'cree'),  # Giuseppe Verdi → La Traviata
    (307, 10709, 'cree'),  # Giuseppe Verdi → Aïda
    (313, 10710, 'cree'),  # Georges Bizet → Carmen
    (314, 10712, 'cree'),  # Piotr Ilitch Tchaïkovski → Le Lac des cygnes
    (314, 10713, 'cree'),  # Piotr Ilitch Tchaïkovski → La Belle au bois dormant
    (314, 10714, 'cree'),  # Piotr Ilitch Tchaïkovski → Casse-Noisette
    (318, 10715, 'cree'),  # Giacomo Puccini → La Bohème
    (318, 10716, 'cree'),  # Giacomo Puccini → Tosca
    (318, 10718, 'cree'),  # Giacomo Puccini → Madame Butterfly
    (320, 10107, 'courant'),  # Claude Debussy → L'impressionnisme musical
    (320, 10717, 'cree'),  # Claude Debussy → Pelléas et Mélisande
    (323, 10107, 'courant'),  # Maurice Ravel → L'impressionnisme musical
    (323, 10722, 'cree'),  # Maurice Ravel → Boléro
    (324, 10720, 'cree'),  # Igor Stravinsky → L'Oiseau de feu
    (324, 10721, 'cree'),  # Igor Stravinsky → Le Sacre du printemps
    (326, 10723, 'cree'),  # George Gershwin → Porgy and Bess
    (330, 10724, 'cree'),  # Leonard Bernstein → West Side Story (comédie musicale)
    # Danse et chorégraphes
    (12502, 10712, 'cree'),  # Marius Petipa → Le Lac des cygnes
    (12502, 10713, 'cree'),  # Marius Petipa → La Belle au bois dormant
    (12506, 10721, 'cree'),  # Vaslav Nijinski → Le Sacre du printemps
    (12511, 10722, 'cree'),  # Maurice Béjart → Boléro
    # Dessinateurs
    (1299, 1346, 'cree'),  # Joseph Pinchon → Bécassine
    (1303, 1351, 'cree'),  # Hergé → Tintin
    (1305, 1354, 'cree'),  # Jijé → Spirou
    (1310, 1354, 'cree'),  # André Franquin → Spirou
    (1310, 1359, 'cree'),  # André Franquin → Gaston Lagaffe
    (1311, 1361, 'cree'),  # Albert Uderzo → Pilote
    (1311, 1362, 'cree'),  # Albert Uderzo → Astérix
    (1313, 1360, 'cree'),  # Peyo → Les Schtroumpfs
    (1315, 1366, 'cree'),  # Quino → Mafalda
    (1316, 1372, 'cree'),  # Marcel Gotlib → Fluide glacial
    (1319, 1365, 'cree'),  # Moebius → Blueberry
    (1323, 1371, 'cree'),  # Philippe Druillet → Métal hurlant
    (1328, 1370),  # Florence Cestac → Festival d'Angoulême
    (1337, 1383, 'cree'),  # Zep → Titeuf
    # Explorateurs
    (5749, 8707),  # Youri Gagarine → Vostok 1 : Gagarine en orbite
    # Grandes femmes
    (10423, 8819),  # Eleanor Roosevelt → Déclaration universelle des droits de l'homme
    # Grandes figures politiques
    (6301, 336),  # Périclès → Parthénon
    (6308, 9809),  # Olympe de Gouges → La Terreur
    (6309, 10212),  # Talleyrand → Congrès de Vienne
    (6310, 9809),  # Maximilien de Robespierre → La Terreur
    (6312, 10212),  # Klemens von Metternich → Congrès de Vienne
    (6319, 12306, 'cree'),  # Jean Jaurès → Discours à la jeunesse de Jaurès
    (6322, 5923),  # Léon Blum → Procès de Riom
    (6323, 12307, 'cree'),  # Winston Churchill → « Du sang, de la peine, des larmes et de la sueur »
    (6324, 10225),  # Konrad Adenauer → Traité de l'Élysée
    (6325, 5922),  # Joseph Staline → Procès de Moscou
    (6325, 10220),  # Joseph Staline → Pacte germano-soviétique
    (6330, 10220),  # Adolf Hitler → Pacte germano-soviétique
    (6331, 12311, 'cree'),  # Jawaharlal Nehru → « Rendez-vous avec le destin »
    (6333, 9818),  # Mao Zedong → La Révolution culturelle
    (6337, 353),  # Gamal Abdel Nasser → Canal de Suez
    (6338, 8828),  # Nelson Mandela → Fin de l'apartheid : premières élections libres
    (6341, 8825, 'cree'),  # Simone Veil → Loi Veil sur l'IVG
    (6343, 12316),  # Mikhaïl Gorbatchev → « Abattez ce mur ! »
    # Ingénieurs
    (4505, 1, 'cree'),  # Nicolas-Joseph Cugnot → Fardier de Cugnot
    (4507, 19503, 'cree'),  # Claude Chappe → Le télégraphe de Chappe
    (4509, 19206, 'cree'),  # George Stephenson → Le concours de Rainhill
    (4513, 355, 'cree'),  # John Augustus Roebling → Pont de Brooklyn
    (4514, 19222, 'cree'),  # Werner von Siemens → Le premier train électrique
    (4516, 359, 'cree'),  # Gustave Eiffel → Tour Eiffel
    (4519, 355),  # Emily Roebling → Pont de Brooklyn
    (4520, 3),  # Carl Benz → Premier long trajet en voiture : Bertha Benz
    (4523, 9, 'cree'),  # Henry Ford → Ford T
    (4526, 14, 'cree'),  # André Citroën → Citroën Traction Avant
    (4528, 38, 'cree'),  # Ettore Bugatti → Bugatti Type 57SC Atlantic
    (4528, 4402, 'cree'),  # Ettore Bugatti → Bugatti Type 35
    (4529, 362, 'cree'),  # Albert Caquot → Christ Rédempteur
    (4533, 1123, 'cree'),  # Marcel Dassault → Dassault Ouragan
    (4533, 1128, 'cree'),  # Marcel Dassault → Dassault Mirage III
    (4533, 1130, 'cree'),  # Marcel Dassault → Dassault Mirage IV
    (4533, 1139, 'cree'),  # Marcel Dassault → Dassault Super-Étendard
    (4533, 1141, 'cree'),  # Marcel Dassault → Dassault Mirage 2000
    (4540, 19323, 'cree'),  # Hans von Ohain → Premier avion à réaction
    (4544, 381, 'cree'),  # Michel Virlogeux → Viaduc de Millau
    # Inventeurs
    (4027, 4005, 'cree'),  # Johannes Gutenberg → L'imprimerie à caractères mobiles
    (4032, 4012, 'cree'),  # Joseph Marie Jacquard → Le métier à tisser Jacquard
    (4038, 4018, 'cree'),  # Thomas Edison → L'ampoule électrique
    (4038, 19416),  # Thomas Edison → Exposition internationale d'électricité
    (4038, 19417, 'cree'),  # Thomas Edison → Centrale de Pearl Street
    (4038, 19419),  # Thomas Edison → La centrale du Niagara
    (4039, 19512, 'cree'),  # Alexander Graham Bell → Le téléphone
    (4040, 19419),  # Nikola Tesla → La centrale du Niagara
    (4044, 19540),  # Hedy Lamarr → Le Bluetooth
    # Peintres
    (134, 5407, 'courant'),  # Jan van Eyck → Les primitifs flamands
    (136, 5408, 'courant'),  # Sandro Botticelli → La Renaissance italienne (Quattrocento)
    (136, 10502, 'cree'),  # Sandro Botticelli → La Naissance de Vénus
    (139, 5410, 'courant'),  # Albrecht Dürer → La Renaissance du Nord
    (146, 5413, 'courant'),  # Pierre Paul Rubens → Le baroque
    (147, 5413, 'courant'),  # Artemisia Gentileschi → Le baroque
    (149, 5416, 'courant'),  # Nicolas Poussin → Le classicisme français en peinture
    (150, 10510, 'cree'),  # Diego Velázquez → Les Ménines
    (152, 5415, 'courant'),  # Johannes Vermeer → Le Siècle d'or hollandais
    (152, 10511, 'cree'),  # Johannes Vermeer → La Jeune Fille à la perle
    (153, 5417, 'courant'),  # Antoine Watteau → Le rococo
    (154, 5417, 'courant'),  # Jean-Honoré Fragonard → Le rococo
    (155, 10514, 'cree'),  # Francisco de Goya → Tres de mayo
    (156, 5418, 'courant'),  # Jacques-Louis David → Le néoclassicisme
    (156, 10512, 'cree'),  # Jacques-Louis David → Le Serment des Horaces
    (156, 10513, 'cree'),  # Jacques-Louis David → La Mort de Marat
    (158, 5423),  # William Turner → L'impressionnisme
    (159, 5418, 'courant'),  # Jean-Auguste-Dominique Ingres → Le néoclassicisme
    (160, 5419, 'courant'),  # Eugène Delacroix → Le romantisme
    (160, 10517, 'cree'),  # Eugène Delacroix → La Liberté guidant le peuple
    (161, 5421, 'courant'),  # Gustave Courbet → Le réalisme
    (161, 10519, 'cree'),  # Gustave Courbet → Un enterrement à Ornans
    (162, 5423, 'courant'),  # Édouard Manet → L'impressionnisme
    (162, 10520, 'cree'),  # Édouard Manet → Le Déjeuner sur l'herbe
    (162, 10521, 'cree'),  # Édouard Manet → Olympia
    (163, 5423, 'courant'),  # Edgar Degas → L'impressionnisme
    (164, 5430),  # Paul Cézanne → Le cubisme
    (165, 5423, 'courant'),  # Claude Monet → L'impressionnisme
    (165, 10522, 'cree'),  # Claude Monet → Impression, soleil levant
    (165, 10529, 'cree'),  # Claude Monet → Les Nymphéas
    (166, 5423, 'courant'),  # Berthe Morisot → L'impressionnisme
    (167, 5423, 'courant'),  # Pierre-Auguste Renoir → L'impressionnisme
    (167, 10523, 'cree'),  # Pierre-Auguste Renoir → Bal du moulin de la Galette
    (169, 10525, 'cree'),  # Vincent van Gogh → La Nuit étoilée
    (170, 10528, 'cree'),  # Gustav Klimt → Le Baiser de Klimt
    (171, 5429, 'courant'),  # Edvard Munch → L'expressionnisme
    (171, 10526, 'cree'),  # Edvard Munch → Le Cri
    (173, 5432, 'courant'),  # Wassily Kandinsky → La naissance de l'abstraction
    (174, 5428, 'courant'),  # Henri Matisse → Le fauvisme
    (175, 5430, 'courant'),  # Pablo Picasso → Le cubisme
    (175, 10527, 'cree'),  # Pablo Picasso → Les Demoiselles d'Avignon
    (175, 10533, 'cree'),  # Pablo Picasso → Guernica
    (176, 354),  # Marc Chagall → Opéra Garnier
    (176, 5427, 'courant'),  # Marc Chagall → L'École de Paris
    (177, 5436, 'courant'),  # René Magritte → Le surréalisme
    (177, 10531, 'cree'),  # René Magritte → La Trahison des images
    (178, 5436, 'courant'),  # Salvador Dalí → Le surréalisme
    (178, 10532, 'cree'),  # Salvador Dalí → La Persistance de la mémoire
    (180, 5437, 'courant'),  # Jackson Pollock → L'expressionnisme abstrait
    (182, 5438, 'courant'),  # Andy Warhol → Le pop art
    (182, 10536, 'cree'),  # Andy Warhol → Marilyn Diptych
    # Philosophes
    (8633, 12123, 'cree'),  # Jean-Paul Sartre → Huis clos
    (8634, 5928),  # Hannah Arendt → Procès Eichmann
    # Photographes
    (5606, 5423),  # Nadar → L'impressionnisme
    # Physiciens
    (4602, 19004, 'cree'),  # Evangelista Torricelli → Le baromètre de Torricelli
    (4603, 4008, 'cree'),  # Christian Huygens → L'horloge à pendule
    (4603, 9415, 'cree'),  # Christian Huygens → Huygens découvre Titan
    (4603, 19124, 'cree'),  # Christian Huygens → Le spiral réglant
    (4603, 19909, 'cree'),  # Christian Huygens → Le Traité de la lumière de Huygens
    (4606, 19911, 'cree'),  # Charles-Augustin Coulomb → La loi de Coulomb
    (4608, 19915, 'cree'),  # André-Marie Ampère → L'électrodynamique d'Ampère
    (4612, 19920, 'cree'),  # James Prescott Joule → L'équivalent mécanique de la chaleur
    (4615, 19923, 'cree'),  # James Clerk Maxwell → Les équations de Maxwell
    (4616, 19924, 'cree'),  # Ludwig Boltzmann → L'entropie de Boltzmann
    (4617, 9923, 'cree'),  # Wilhelm Röntgen → Première radiographie
    (4627, 9330),  # Albert Einstein → Géométries non euclidiennes
    (4627, 9432),  # Albert Einstein → L'éclipse d'Eddington
    (4627, 9448),  # Albert Einstein → Premières ondes gravitationnelles
    (4627, 19925),  # Albert Einstein → L'expérience de Michelson et Morley
    (4627, 19930, 'cree'),  # Albert Einstein → L'année miraculeuse d'Einstein
    (4627, 19934, 'cree'),  # Albert Einstein → La relativité générale
    (4627, 19937),  # Albert Einstein → Le congrès Solvay de 1927
    (4627, 19946, 'influence'),  # Prédit en 1924-1925, obtenu en 1995 : Albert Einstein → Le condensat de Bose-Einstein
    (4629, 19933, 'cree'),  # Niels Bohr → L'atome de Bohr
    (4629, 19937),  # Niels Bohr → Le congrès Solvay de 1927
    (4632, 19946, 'influence'),  # Prédit en 1924-1925, obtenu en 1995 : Satyendranath Bose → Le condensat de Bose-Einstein
    (4633, 19940, 'cree'),  # Irène Joliot-Curie → La radioactivité artificielle
    (4634, 19424),  # Frédéric Joliot-Curie → Premier réacteur nucléaire
    (4638, 19928),  # Paul Dirac → L'électron
    (4638, 19939, 'cree'),  # Paul Dirac → L'antimatière
    (4645, 19949, 'cree'),  # Peter Higgs → Le boson de Higgs
    # Premiers ministres français
    (6215, 12318, 'cree'),  # Dominique de Villepin → Villepin à l'ONU contre la guerre en Irak
    # Présidents américains
    (6116, 12305, 'cree'),  # Abraham Lincoln → Discours de Gettysburg
    (6125, 361),  # Theodore Roosevelt → Canal de Panama
    (6130, 366),  # Herbert Hoover → Barrage Hoover
    (6134, 12313, 'cree'),  # John F. Kennedy → « Ich bin ein Berliner »
    (6138, 10227),  # Jimmy Carter → Accords de Camp David
    (6139, 12316, 'cree'),  # Ronald Reagan → « Abattez ce mur ! »
    # Présidents français
    (6008, 10216),  # Émile Loubet → Entente cordiale
    (6018, 5924),  # Charles de Gaulle → Procès de Pétain
    (6018, 10225),  # Charles de Gaulle → Traité de l'Élysée
    (6018, 12310, 'cree'),  # Charles de Gaulle → Discours de Bayeux
    (6018, 12315, 'cree'),  # Charles de Gaulle → « Vive le Québec libre ! »
    (6019, 370),  # Georges Pompidou → Centre Pompidou
    (6020, 8825),  # Valéry Giscard d'Estaing → Loi Veil sur l'IVG
    (6021, 10229),  # François Mitterrand → Traité de Maastricht
    (6024, 10232),  # François Hollande → Accord de Paris sur le climat
    # Rois, reines et empereurs
    (6455, 10202),  # Charles le Chauve → Traité de Verdun
    (6469, 10204),  # Charles VI le Fou → Traité de Troyes
    # Savantes et savants
    (5206, 9310),  # Pierre de Fermat → Arithmétique de Diophante
    (5206, 9322, 'cree'),  # Pierre de Fermat → Le dernier théorème de Fermat
    (5206, 9323, 'cree'),  # Pierre de Fermat → Naissance du calcul des probabilités
    (5206, 9345),  # Pierre de Fermat → Démonstration du théorème de Fermat
    (5207, 19907, 'cree'),  # Robert Boyle → La loi de Boyle
    (5209, 9408),  # Edmond Halley → La comète de Halley sur la tapisserie de Bayeux
    (5209, 9421),  # Edmond Halley → Retour de la comète de Halley
    (5209, 19006, 'cree'),  # Edmond Halley → Carte des vents de Halley
    (5211, 9328),  # Joseph-Louis Lagrange → Système métrique
    (5214, 9515, 'cree'),  # John Dalton → Théorie atomique de Dalton
    (5219, 9349),  # Niels Henrik Abel → Premier prix Abel
    (5220, 9427, 'cree'),  # Urbain Le Verrier → Découverte de Neptune
    (5220, 19019, 'cree'),  # Urbain Le Verrier → Le Verrier et le réseau météo
    (5224, 9332, 'cree'),  # Bernhard Riemann → Hypothèse de Riemann
    (5226, 9333, 'cree'),  # Georg Cantor → Cantor et les infinis
    (5227, 9728, 'cree'),  # Ivan Pavlov → Pavlov et le réflexe conditionné
    (5234, 9336),  # Srinivasa Ramanujan → Ramanujan arrive à Cambridge
    (5242, 9734, 'cree'),  # Francis Crick → La double hélice de l'ADN
    (5250, 9322),  # Andrew Wiles → Le dernier théorème de Fermat
    (7013, 9411, 'cree'),  # Nicolas Copernic → Copernic publie le système héliocentrique
    (7015, 9910, 'cree'),  # André Vésale → La Fabrica de Vésale
    (7017, 9346, 'lie'),  # Johannes Kepler → Conjecture de Kepler
    (7017, 9413, 'cree'),  # Johannes Kepler → Lois de Kepler
    (7018, 9705, 'cree'),  # William Harvey → Harvey et la circulation du sang
    (7019, 9321, 'cree'),  # René Descartes → Géométrie analytique
    (7020, 9709, 'cree'),  # Antoni van Leeuwenhoek → Leeuwenhoek voit les « animalcules »
    (7021, 4302, 'cree'),  # Gottfried Wilhelm Leibniz → La machine à calculer de Leibniz
    (7021, 9324, 'cree'),  # Gottfried Wilhelm Leibniz → Calcul infinitésimal
    (7023, 9325, 'lie'),  # Leonhard Euler → Le symbole π
    (7023, 9326, 'cree'),  # Leonhard Euler → Les ponts de Königsberg
    (7023, 9327, 'cree'),  # Leonhard Euler → L'identité d'Euler
    (7024, 9710, 'cree'),  # Carl von Linné → Systema Naturae de Linné
    (7026, 9510),  # Antoine Lavoisier → Découverte de l'hydrogène
    (7026, 9512, 'cree'),  # Antoine Lavoisier → Méthode de nomenclature chimique
    (7026, 9513, 'cree'),  # Antoine Lavoisier → Traité élémentaire de chimie
    (7027, 9714, 'cree'),  # Jean-Baptiste de Lamarck → Philosophie zoologique de Lamarck
    (7030, 9329, 'cree'),  # Carl Friedrich Gauss → Disquisitiones arithmeticae
    (7033, 9717),  # Charles Darwin → Le voyage du Beagle
    (7033, 9719),  # Charles Darwin → Darwin et Wallace à la Société linnéenne
    (7033, 9720, 'cree'),  # Charles Darwin → L'Origine des espèces
    (7033, 9721),  # Charles Darwin → Découverte de l'archéoptéryx
    (7033, 9731),  # Charles Darwin → Synthèse moderne de l'évolution
    (7033, 19015),  # Charles Darwin → Principes de géologie de Lyell
    (7034, 9331, 'cree'),  # Évariste Galois → La lettre de Galois
    (7036, 9723, 'cree'),  # Gregor Mendel → Les lois de Mendel
    (7036, 9727),  # Gregor Mendel → Redécouverte des lois de Mendel
    (7037, 9523, 'cree'),  # Louis Pasteur → Pasteur et les molécules miroirs
    (7037, 9722, 'cree'),  # Louis Pasteur → Pasteur et la génération spontanée
    (7038, 9527, 'cree'),  # Dmitri Mendeleïev → Tableau périodique de Mendeleïev
    (7042, 19028, 'cree'),  # Alfred Wegener → Wegener présente la dérive des continents
    (7042, 19043, 'influence'),  # Dérive des continents (1912), théorie des plaques en 1968 : Alfred Wegener → La tectonique des plaques
    (7044, 8722),  # Edwin Hubble → Lancement du télescope Hubble
    (7044, 9433, 'cree'),  # Edwin Hubble → Hubble : d'autres galaxies
    # Sculpteurs
    (12001, 336, 'cree'),  # Phidias → Parthénon
    (12010, 5418, 'courant'),  # Antonio Canova → Le néoclassicisme
    (12012, 354, 'cree'),  # Jean-Baptiste Carpeaux → Opéra Garnier
    (12013, 357, 'cree'),  # Auguste Bartholdi → Statue de la Liberté
    (12018, 362, 'cree'),  # Paul Landowski → Christ Rédempteur
    # Stylistes
    (7114, 5313, 'courant'),  # Christian Dior → Le New Look de Dior
    (7119, 5318, 'courant'),  # Pierre Cardin → La mode de l'ère spatiale
    (7120, 5317, 'courant'),  # André Courrèges → La minijupe et le Swinging London
    (7120, 5318, 'courant'),  # André Courrèges → La mode de l'ère spatiale
    (7125, 5318, 'courant'),  # Paco Rabanne → La mode de l'ère spatiale
    # Écrivains
    (8506, 11201, 'cree'),  # Dante → La Divine Comédie
    (8509, 11203, 'cree'),  # François Rabelais → Gargantua
    (8510, 11204, 'cree'),  # Michel de Montaigne → Les Essais
    (8511, 11206, 'cree'),  # Miguel de Cervantès → Don Quichotte
    (8512, 11205, 'cree'),  # William Shakespeare → Hamlet
    (8512, 12103, 'cree'),  # William Shakespeare → Roméo et Juliette
    (8513, 11207, 'cree'),  # Pierre Corneille → Le Cid
    (8514, 11208, 'cree'),  # Jean de La Fontaine → Les Fables de La Fontaine
    (8517, 11210, 'cree'),  # Jean Racine → Phèdre
    (8521, 11218, 'cree'),  # Honoré de Balzac → Le Père Goriot
    (8524, 11219, 'cree'),  # Alexandre Dumas → Les Trois Mousquetaires
    (8524, 11220, 'cree'),  # Alexandre Dumas → Le Comte de Monte-Cristo
    (8528, 5914),  # Gustave Flaubert → Procès de Madame Bovary
    (8529, 5915),  # Charles Baudelaire → Procès des Fleurs du mal
    (8530, 11223, 'cree'),  # Fiodor Dostoïevski → Crime et Châtiment
    (8531, 11222, 'cree'),  # Léon Tolstoï → Guerre et Paix
    (8534, 5917),  # Émile Zola → Procès de Zola
    (8534, 11225, 'cree'),  # Émile Zola → Germinal
    (8538, 11228, 'cree'),  # Marcel Proust → À la recherche du temps perdu
    (8542, 11230, 'cree'),  # Franz Kafka → Le Procès de Kafka
    (8545, 11233, 'cree'),  # George Orwell → 1984
    (8548, 11232, 'cree'),  # Albert Camus → L'Étranger
    (8550, 11235, 'cree'),  # Gabriel García Márquez → Cent ans de solitude
    (9108, 11101, 'cree'),  # Charles Perrault → Les Contes de Perrault
    (9119, 11103, 'cree'),  # Hans Christian Andersen → Les Contes d'Andersen
    (9135, 11229, 'cree'),  # James Joyce → Ulysse de Joyce
    (9138, 11115, 'cree'),  # J. R. R. Tolkien → Le Hobbit
    (9138, 11234, 'cree'),  # J. R. R. Tolkien → Le Seigneur des anneaux
    # Lot 2 (5 décembre 2026) : batailles, traités et grands moments rattachés à leur guerre, vérifiés à la main
    # (épisode de, met fin à, déclenche). Sans guerre dans la frise, pas de lien : Qadesh, Poitiers, Hastings, Bouvines, Lépante, Armada, Vienne, Valmy.
    (3052, 3001, 'episode'),  # Bataille de Marathon → Guerres médiques
    (3053, 3001, 'episode'),  # Bataille des Thermopyles → Guerres médiques
    (3054, 3001, 'episode'),  # Bataille de Salamine → Guerres médiques
    (3055, 3003, 'episode'),  # Bataille de Gaugamèles → Conquêtes d'Alexandre le Grand
    (3056, 3004, 'episode'),  # Bataille de Cannes → Guerres puniques
    (3057, 3005, 'episode'),  # Siège d'Alésia → Guerre des Gaules
    (3060, 3006, 'episode'),  # Prise de Jérusalem par les croisés → Croisades
    (3062, 3007, 'episode'),  # Bataille d'Azincourt → Guerre de Cent Ans
    (3063, 3007, 'episode'),  # Jeanne d'Arc délivre Orléans → Guerre de Cent Ans
    (10204, 3007, 'episode'),  # Traité de Troyes → Guerre de Cent Ans
    (3066, 3009, 'episode'),  # Massacre de la Saint-Barthélemy → Guerres de Religion en France
    (3068, 3010, 'fin'),  # Traités de Westphalie → Guerre de Trente Ans
    (10208, 3011, 'fin'),  # Traités d'Utrecht → Guerre de Succession d'Espagne
    (10209, 3012, 'fin'),  # Traité de Paris de 1763 → Guerre de Sept Ans
    (3070, 3013, 'episode'),  # Siège de Yorktown → Guerre d'indépendance des États-Unis
    (10210, 3013, 'fin'),  # Traité de Paris de 1783 → Guerre d'indépendance des États-Unis
    (3072, 3014, 'episode'),  # Bataille de Trafalgar → Guerres napoléoniennes
    (3073, 3014, 'episode'),  # Bataille d'Austerlitz → Guerres napoléoniennes
    (3074, 3014, 'episode'),  # Passage de la Bérézina → Guerres napoléoniennes
    (3075, 3014, 'episode'),  # Bataille de Waterloo → Guerres napoléoniennes
    (10212, 3014, 'fin'),  # Congrès de Vienne → Guerres napoléoniennes
    (3076, 3016, 'episode'),  # Bataille de Gettysburg → Guerre de Sécession
    (3077, 3017, 'episode'),  # Bataille de Sedan → Guerre franco-allemande de 1870
    (10214, 3017, 'fin'),  # Traité de Francfort → Guerre franco-allemande de 1870
    (3079, 3018, 'episode'),  # Première bataille de la Marne → Première Guerre mondiale
    (3080, 3018, 'episode'),  # Bataille de Verdun → Première Guerre mondiale
    (3081, 3018, 'episode'),  # Bataille de la Somme → Première Guerre mondiale
    (10217, 3018, 'episode'),  # Traité de Brest-Litovsk → Première Guerre mondiale
    (3082, 3018, 'fin'),  # Armistice du 11 novembre 1918 → Première Guerre mondiale
    (3083, 3018, 'fin'),  # Traité de Versailles → Première Guerre mondiale
    (3084, 3020, 'episode'),  # Bombardement de Guernica → Guerre d'Espagne
    (10220, 3021, 'lie'),  # Pacte germano-soviétique → Seconde Guerre mondiale
    (3085, 3021, 'debut'),  # Invasion de la Pologne → Seconde Guerre mondiale
    (3086, 3021, 'episode'),  # Évacuation de Dunkerque → Seconde Guerre mondiale
    (3087, 3021, 'episode'),  # Appel du 18 Juin → Seconde Guerre mondiale
    (3088, 3021, 'episode'),  # Bataille d'Angleterre → Seconde Guerre mondiale
    (3089, 3021, 'episode'),  # Opération Barbarossa → Seconde Guerre mondiale
    (3090, 3021, 'episode'),  # Siège de Leningrad → Seconde Guerre mondiale
    (3091, 3021, 'episode'),  # Attaque de Pearl Harbor → Seconde Guerre mondiale
    (3092, 3021, 'episode'),  # Bataille de Midway → Seconde Guerre mondiale
    (3093, 3021, 'episode'),  # Bataille de Stalingrad → Seconde Guerre mondiale
    (3094, 3021, 'episode'),  # Seconde bataille d'El Alamein → Seconde Guerre mondiale
    (3095, 3021, 'episode'),  # Débarquement de Normandie → Seconde Guerre mondiale
    (3096, 3021, 'episode'),  # Libération de Paris → Seconde Guerre mondiale
    (3097, 3021, 'episode'),  # Libération d'Auschwitz → Seconde Guerre mondiale
    (3098, 3021, 'fin'),  # Capitulation de l'Allemagne → Seconde Guerre mondiale
    (3099, 3021, 'episode'),  # Bombardements atomiques de Hiroshima et Nagasaki → Seconde Guerre mondiale
    (3100, 3021, 'fin'),  # Capitulation du Japon → Seconde Guerre mondiale
    (3102, 3022, 'fin'),  # Bataille de Diên Biên Phu → Guerre d'Indochine
    (10222, 3023, 'episode'),  # Traité de l'Atlantique Nord → Guerre froide
    (3104, 3025, 'fin'),  # Accords d'Évian → Guerre d'Algérie
    (3105, 3026, 'episode'),  # Offensive du Têt → Guerre du Viêt Nam
    (3106, 3026, 'fin'),  # Chute de Saïgon → Guerre du Viêt Nam
    (3108, 3032, 'episode'),  # Siège de Sarajevo → Guerres de Yougoslavie
    (3109, 3032, 'episode'),  # Massacre de Srebrenica → Guerres de Yougoslavie
    (10231, 3032, 'fin'),  # Accords de Dayton → Guerres de Yougoslavie
    (3110, 3033, 'debut'),  # Attentats du 11 septembre 2001 → Guerre d'Afghanistan (2001-2021)
    (3111, 3036, 'episode'),  # Siège de Marioupol → Invasion de l'Ukraine par la Russie
    (3112, 3037, 'debut'),  # Attaque du Hamas contre Israël → Guerre Israël-Hamas
    (3113, 3039, 'episode'),  # Mémorandum d'entente États-Unis-Iran → Guerre d'Iran de 2026
    # Lot 3 (5 décembre 2026) : huit guerres créées (3040 à 3047) pour rattacher les batailles qui n'en avaient pas, et leurs chefs.
    (3051, 3040, 'episode'),  # Bataille de Qadesh → Guerre entre l'Égypte et les Hittites
    (10201, 3040, 'fin'),  # Traité de Qadesh → Guerre entre l'Égypte et les Hittites
    (6402, 3040, 'lie'),  # Ramsès II → Guerre entre l'Égypte et les Hittites
    (3058, 3041, 'episode'),  # Bataille de Poitiers (732) → Invasion omeyyade en Gaule
    (6488, 3041, 'lie'),  # Charles Martel → Invasion omeyyade en Gaule
    (6453, 3041, 'lie'),  # Pépin le Bref → Invasion omeyyade en Gaule
    (3059, 3042, 'episode'),  # Bataille de Hastings → Conquête normande de l'Angleterre
    (6413, 3042, 'lie'),  # Guillaume le Conquérant → Conquête normande de l'Angleterre
    (3061, 3043, 'fin'),  # Bataille de Bouvines → Guerre franco-anglaise de 1202-1214
    (6414, 3043, 'lie'),  # Philippe Auguste → Guerre franco-anglaise de 1202-1214
    (3065, 3044, 'episode'),  # Bataille de Lépante → Guerre de Chypre
    (3067, 3045, 'episode'),  # Défaite de l'Invincible Armada → Guerre anglo-espagnole (1585-1604)
    (6429, 3045, 'lie'),  # Élisabeth Ire → Guerre anglo-espagnole (1585-1604)
    (6428, 3045, 'lie'),  # Philippe II d'Espagne → Guerre anglo-espagnole (1585-1604)
    (3069, 3046, 'episode'),  # Bataille de Vienne → Grande guerre turque
    (3071, 3047, 'episode'),  # Bataille de Valmy → Guerres de la Révolution française
    # Lot 4 (5 décembre 2026) : chefs de guerre, résistants, espions et avions militaires rattachés à leur guerre ou à leur bataille, vérifiés à la main.
    (14302, 3004, 'lie'),  # Hannibal Barca → Guerres puniques
    (14302, 3056, 'lie'),  # Hannibal Barca → Bataille de Cannes
    (14303, 3004, 'lie'),  # Scipion l'Africain → Guerres puniques
    (14305, 3005, 'lie'),  # Vercingétorix → Guerre des Gaules
    (14305, 3057, 'lie'),  # Vercingétorix → Siège d'Alésia
    (14307, 3006, 'lie'),  # Saladin → Croisades
    (14308, 3007, 'lie'),  # Bertrand du Guesclin → Guerre de Cent Ans
    (14311, 3010, 'lie'),  # Turenne → Guerre de Trente Ans
    (14311, 6433, 'lie'),  # Turenne → Louis XIV
    (14312, 3072, 'lie'),  # Horatio Nelson → Bataille de Trafalgar
    (14312, 3014, 'lie'),  # Horatio Nelson → Guerres napoléoniennes
    (14313, 3075, 'lie'),  # Duc de Wellington → Bataille de Waterloo
    (14313, 3014, 'lie'),  # Duc de Wellington → Guerres napoléoniennes
    (14315, 3018, 'lie'),  # Ferdinand Foch → Première Guerre mondiale
    (14315, 3082, 'lie'),  # Ferdinand Foch → Armistice du 11 novembre 1918
    (14316, 3021, 'lie'),  # George Patton → Seconde Guerre mondiale
    (14317, 3021, 'lie'),  # Jean de Lattre de Tassigny → Seconde Guerre mondiale
    (14317, 3098, 'lie'),  # Jean de Lattre de Tassigny → Capitulation de l'Allemagne
    (14318, 3021, 'lie'),  # Erwin Rommel → Seconde Guerre mondiale
    (14318, 3094, 'lie'),  # Erwin Rommel → Seconde bataille d'El Alamein
    (14319, 3021, 'lie'),  # Gueorgui Joukov → Seconde Guerre mondiale
    (14319, 3093, 'lie'),  # Gueorgui Joukov → Bataille de Stalingrad
    (14320, 3021, 'lie'),  # Leclerc → Seconde Guerre mondiale
    (14320, 3096, 'lie'),  # Leclerc → Libération de Paris
    (14321, 3022, 'lie'),  # Võ Nguyên Giáp → Guerre d'Indochine
    (14321, 3102, 'lie'),  # Võ Nguyên Giáp → Bataille de Diên Biên Phu
    (12709, 3021, 'lie'),  # Marc Bloch → Seconde Guerre mondiale
    (12703, 3021, 'lie'),  # Berty Albrecht → Seconde Guerre mondiale
    (12706, 3021, 'lie'),  # Jean Moulin → Seconde Guerre mondiale
    (12714, 3021, 'lie'),  # Witold Pilecki → Seconde Guerre mondiale
    (12701, 3021, 'lie'),  # Honoré d'Estienne d'Orves → Seconde Guerre mondiale
    (12708, 3021, 'lie'),  # Pierre Brossolette → Seconde Guerre mondiale
    (12707, 3021, 'lie'),  # Missak Manouchian → Seconde Guerre mondiale
    (12717, 3021, 'lie'),  # Henri Rol-Tanguy → Seconde Guerre mondiale
    (12704, 3021, 'lie'),  # Danielle Casanova → Seconde Guerre mondiale
    (12715, 3021, 'lie'),  # Marie-Madeleine Fourcade → Seconde Guerre mondiale
    (12711, 3021, 'lie'),  # Noor Inayat Khan → Seconde Guerre mondiale
    (12716, 3021, 'lie'),  # Jan Karski → Seconde Guerre mondiale
    (12718, 3021, 'lie'),  # Raymond Aubrac → Seconde Guerre mondiale
    (12713, 3021, 'lie'),  # Colonel Fabien → Seconde Guerre mondiale
    (12719, 3021, 'lie'),  # Daniel Cordier → Seconde Guerre mondiale
    (12712, 3021, 'lie'),  # Hannah Szenes → Seconde Guerre mondiale
    (12702, 3021, 'lie'),  # Guy Môquet → Seconde Guerre mondiale
    (12719, 12706, 'lie'),  # Daniel Cordier → Jean Moulin
    (12717, 3096, 'lie'),  # Henri Rol-Tanguy → Libération de Paris
    (12705, 3021, 'episode'),  # Fondation du Conseil national de la Résistance → Seconde Guerre mondiale
    (12710, 3021, 'episode'),  # Le maquis du Vercors → Seconde Guerre mondiale
    (13801, 3014, 'lie'),  # Charles Schulmeister → Guerres napoléoniennes
    (13802, 3089, 'lie'),  # Richard Sorge → Opération Barbarossa
    (13802, 3021, 'lie'),  # Richard Sorge → Seconde Guerre mondiale
    (13803, 3021, 'lie'),  # Virginia Hall → Seconde Guerre mondiale
    (13804, 3095, 'lie'),  # Juan Pujol, dit Garbo → Débarquement de Normandie
    (13805, 3021, 'episode'),  # Opération Mincemeat → Seconde Guerre mondiale
    (13806, 3023, 'episode'),  # Fuite de Burgess et Maclean → Guerre froide
    (13807, 3023, 'episode'),  # Échange de Glienicke → Guerre froide
    (13808, 3023, 'episode'),  # Kim Philby disparaît à Moscou → Guerre froide
    (13809, 3023, 'episode'),  # Affaire Farewell → Guerre froide
    (13810, 3023, 'episode'),  # Exfiltration d'Oleg Gordievski → Guerre froide
    (13811, 3023, 'lie'),  # Mitrokhine livre les archives du KGB → Guerre froide
    (1126, 13807, 'lie'),  # Lockheed U-2 → Échange de Glienicke
    (1101, 3018, 'lie'),  # Fokker Eindecker → Première Guerre mondiale
    (1102, 3018, 'lie'),  # Breguet 14 → Première Guerre mondiale
    (1103, 3018, 'lie'),  # Sopwith Camel → Première Guerre mondiale
    (1104, 3018, 'lie'),  # SPAD S.XIII → Première Guerre mondiale
    (1105, 3018, 'lie'),  # Fokker Dr.I → Première Guerre mondiale
    (1106, 3021, 'lie'),  # Gloster Meteor → Seconde Guerre mondiale
    (1107, 3021, 'lie'),  # Messerschmitt Bf 109 → Seconde Guerre mondiale
    (1108, 3021, 'lie'),  # Boeing B-17 Flying Fortress → Seconde Guerre mondiale
    (1109, 3021, 'lie'),  # Junkers Ju 87 Stuka → Seconde Guerre mondiale
    (1110, 3021, 'lie'),  # Hawker Hurricane → Seconde Guerre mondiale
    (1111, 3021, 'lie'),  # Supermarine Spitfire → Seconde Guerre mondiale
    (1112, 3021, 'lie'),  # Dewoitine D.520 → Seconde Guerre mondiale
    (1113, 3021, 'lie'),  # Lockheed P-38 Lightning → Seconde Guerre mondiale
    (1114, 3021, 'lie'),  # Mitsubishi A6M Zero → Seconde Guerre mondiale
    (1115, 3021, 'lie'),  # North American P-51 Mustang → Seconde Guerre mondiale
    (1116, 3021, 'lie'),  # Avro Lancaster → Seconde Guerre mondiale
    (1117, 3021, 'lie'),  # Douglas C-47 Dakota → Seconde Guerre mondiale
    (1118, 3021, 'lie'),  # Messerschmitt Me 262 → Seconde Guerre mondiale
    (1119, 3021, 'lie'),  # Boeing B-29 Superfortress → Seconde Guerre mondiale
    (1110, 3088, 'lie'),  # Hawker Hurricane → Bataille d'Angleterre
    (1111, 3088, 'lie'),  # Supermarine Spitfire → Bataille d'Angleterre
    (1114, 3091, 'lie'),  # Mitsubishi A6M Zero → Attaque de Pearl Harbor
    (1117, 3095, 'lie'),  # Douglas C-47 Dakota → Débarquement de Normandie
    (1119, 3099, 'lie'),  # Boeing B-29 Superfortress → Bombardements atomiques de Hiroshima et Nagasaki
    (1121, 3024, 'lie'),  # North American F-86 Sabre → Guerre de Corée
    (1122, 3024, 'lie'),  # Mikoyan-Gourevitch MiG-15 → Guerre de Corée
    (1126, 3023, 'lie'),  # Lockheed U-2 → Guerre froide
    (1128, 3027, 'lie'),  # Dassault Mirage III → Guerre des Six Jours
    (1129, 3026, 'lie'),  # McDonnell F-4 Phantom II → Guerre du Viêt Nam
    (1132, 3023, 'lie'),  # Lockheed SR-71 Blackbird → Guerre froide
    (1139, 3030, 'lie'),  # Dassault Super-Étendard → Guerre des Malouines
    # Lot 5 (5 décembre 2026) : œuvres et musées qui les conservent, bâtisseurs et monuments, jardins, vérifiés à la main.
    (10505, 10606, 'conserve'),  # La Joconde → Musée du Louvre
    (10516, 10606, 'conserve'),  # Le Radeau de La Méduse → Musée du Louvre
    (12010, 10606, 'conserve'),  # Antonio Canova → Musée du Louvre
    (146, 10606, 'lie'),  # Pierre Paul Rubens → Musée du Louvre
    (10502, 10605, 'conserve'),  # La Naissance de Vénus → Galerie des Offices
    (10504, 10608, 'conserve'),  # Le Jardin des délices → Musée du Prado
    (10510, 10608, 'conserve'),  # Les Ménines → Musée du Prado
    (10509, 10607, 'conserve'),  # La Ronde de nuit → Rijksmuseum
    (14013, 10607, 'lie'),  # Rétrospective Vermeer à Amsterdam → Rijksmuseum
    (4406, 10613, 'lie'),  # Cisitalia 202 → Museum of Modern Art (MoMA)
    (4426, 10606, 'lie'),  # Range Rover → Musée du Louvre
    (6414, 10606, 'lie'),  # Philippe Auguste → Musée du Louvre
    (372, 10606, 'lie'),  # Pyramide du Louvre → Musée du Louvre
    (10619, 10606, 'lie'),  # Louvre Abu Dhabi → Musée du Louvre
    (343, 10612, 'lie'),  # Cité interdite → Musée du palais impérial de Pékin
    (10026, 343, 'lie'),  # Dynastie Ming → Cité interdite
    (13208, 348, 'lie'),  # André Le Nôtre → Château de Versailles
    (13208, 13210, 'lie'),  # André Le Nôtre → La fête de Vaux-le-Vicomte
    (165, 13213, 'cree'),  # Claude Monet → Le jardin de Monet à Giverny
    (13202, 341, 'lie'),  # Jardins du Generalife → Alhambra de Grenade
    (351, 6441, 'lie'),  # Arc de Triomphe de l'Étoile → Napoléon Ier
    (351, 3073, 'lie'),  # Arc de Triomphe de l'Étoile → Bataille d'Austerlitz
    (6416, 395, 'lie'),  # Saint Louis (Louis IX) → Sainte-Chapelle
    (360, 551, 'lie'),  # Grand Palais → Exposition universelle de Paris 1900
    (374, 19244, 'lie'),  # Tunnel sous la Manche → L'Eurostar
    # Lot 6 (5 décembre 2026) : épidémies reliées à leur découverte, leur remède ou la guerre où elles frappent, vérifiés à la main.
    (1506, 1527, 'lie'),  # Premier vaccin, par Edward Jenner → Éradication de la variole
    (1517, 1512, 'lie'),  # Yersin découvre le bacille de la peste → Troisième pandémie de peste
    (1514, 9927, 'lie'),  # Koch découvre le bacille de la tuberculose → Premier vaccin BCG
    (1514, 9930, 'lie'),  # Koch découvre le bacille de la tuberculose → La streptomycine
    (1529, 1528, 'lie'),  # Découverte du VIH → Épidémie de sida
    (1530, 1528, 'lie'),  # Trithérapies contre le sida → Épidémie de sida
    (1540, 1539, 'lie'),  # Premiers vaccins à ARN messager → Pandémie de Covid-19
    (1526, 1536, 'lie'),  # Découverte du virus Ebola → Ebola en Afrique de l'Ouest
    (1497, 1496, 'lie'),  # Premier lazaret à Venise → Peste noire
    (9926, 1499, 'lie'),  # Le Salvarsan → Syphilis en Europe
    (1510, 9921, 'lie'),  # Semmelweis et le lavage des mains → L'antisepsie de Lister
    (1522, 1527, 'lie'),  # Création de l'OMS → Éradication de la variole
    (9919, 3015, 'lie'),  # Florence Nightingale à Scutari → Guerre de Crimée
    (1507, 9810, 'lie'),  # Fièvre jaune à Saint-Domingue → La révolution haïtienne
    (1520, 3019, 'lie'),  # Typhus en Russie → Guerre civile russe
    (1519, 3018, 'lie'),  # Grippe espagnole → Première Guerre mondiale
    (1492, 3002, 'lie'),  # Peste d'Athènes → Guerre du Péloponnèse
    (8408, 498, 'lie'),  # Stade olympique de Berlin → Jeux d'été de Berlin 1936
    (20102, 10301, 'lie'),  # Les maisons rondes de Jéricho → Jéricho
    # Lot 7 (5 décembre 2026) : bâtisseurs créés (16001 à 16021) reliés aux monuments qu'ils ont fait bâtir ou conçus.
    (16001, 334, 'bati'),  # Khéops → Pyramide de Khéops
    (16002, 13201, 'bati'),  # Nabuchodonosor II → Jardins suspendus de Babylone
    (16003, 338, 'bati'),  # Vespasien → Colisée
    (16004, 339, 'bati'),  # Hadrien → Panthéon de Rome
    (16005, 404, 'bati'),  # Abd al-Malik → Dôme du Rocher
    (16006, 405, 'bati'),  # Al-Walid Ier → Grande Mosquée des Omeyyades de Damas
    (16005, 16006, 'lie'),  # Abd al-Malik → Al-Walid Ier
    (16007, 383, 'bati'),  # Suger → Basilique Saint-Denis
    (16008, 343, 'bati'),  # Yongle → Cité interdite
    (16009, 423, 'bati'),  # Ivan le Terrible → Cathédrale Saint-Basile de Moscou
    (16010, 13206, 'bati'),  # Marie de Médicis → Jardin du Luxembourg
    (16010, 6431, 'lie'),  # Marie de Médicis → Henri IV
    (16011, 347, 'bati'),  # Shah Jahan → Taj Mahal
    (16011, 13209, 'bati'),  # Shah Jahan → Jardins de Shalimar à Lahore
    (16012, 425, 'cree'),  # Sedefkâr Mehmed Ağa → Mosquée bleue
    (93, 16012, 'maitre'),  # Mimar Sinan → Sedefkâr Mehmed Ağa
    (16013, 352, 'cree'),  # Charles Barry → Palais de Westminster
    (16014, 401, 'cree'),  # Paul Abadie → Basilique du Sacré-Cœur
    (16015, 13212, 'cree'),  # Frederick Law Olmsted → Central Park
    (16016, 356, 'bati'),  # Louis II de Bavière → Château de Neuschwanstein
    (16017, 363, 'cree'),  # Gutzon Borglum → Mont Rushmore
    (16018, 364, 'cree'),  # William Van Alen → Chrysler Building
    (16019, 377, 'cree'),  # César Pelli → Tours Petronas
    (16020, 10615, 'lie'),  # Gae Aulenti → Musée d'Orsay
    (16021, 373, 'cree'),  # Johan Otto von Spreckelsen → Grande Arche de la Défense
    # Lot 8 (5 décembre 2026) : religions, fêtes et papes reliés entre eux et à leurs lieux, vérifiés à la main.
    (16002, 4703, 'lie'),  # Nabuchodonosor II → Destruction du Temple de Jérusalem par Babylone
    (4703, 4707, 'lie'),  # Destruction du Temple de Jérusalem par Babylone → Second Temple de Jérusalem
    (4706, 4709, 'lie'),  # Bouddha → Ashoka diffuse le bouddhisme
    (4706, 4717, 'lie'),  # Bouddha → Le bouddhisme arrive au Japon
    (4706, 407, 'lie'),  # Bouddha → Borobudur
    (4710, 4711, 'lie'),  # Jésus de Nazareth → Paul de Tarse
    (4710, 20307, 'lie'),  # Jésus de Nazareth → Noël le 25 décembre
    (4710, 20306, 'lie'),  # Jésus de Nazareth → La date de Pâques
    (4713, 20306, 'lie'),  # Concile de Nicée → La date de Pâques
    (4718, 4720, 'lie'),  # Mahomet → Le Coran mis par écrit sous Othman
    (4729, 4730, 'lie'),  # Martin Luther → Jean Calvin
    (4728, 4732, 'lie'),  # Les 95 thèses de Luther → Concile de Trente
    (14611, 4740, 'lie'),  # Jean XXIII → Concile Vatican II
    (4727, 424, 'lie'),  # Guru Nanak, fondateur du sikhisme → Temple d'or d'Amritsar
    (20304, 4707, 'lie'),  # Hanoukka → Second Temple de Jérusalem
    (20315, 20307, 'lie'),  # Le sapin de Noël → Noël le 25 décembre
    (20323, 20307, 'lie'),  # Première carte de Noël → Noël le 25 décembre
    (20332, 20307, 'lie'),  # Le calendrier de l'Avent → Noël le 25 décembre
    (20321, 20336, 'lie'),  # Le Père Noël en traîneau → Le Père Noël en rouge de Coca-Cola
    (20327, 20306, 'lie'),  # Les œufs de Pâques en chocolat → La date de Pâques
    (20328, 9807, 'lie'),  # Le 14 Juillet, fête nationale → Prise de la Bastille
    (20329, 20316, 'lie'),  # Le 1er Mai → Le muguet du 1er mai
    (20350, 8813, 'lie'),  # Juneteenth, fête fédérale → Abolition de l'esclavage aux États-Unis
    (20350, 3016, 'lie'),  # Juneteenth, fête fédérale → Guerre de Sécession
    (20318, 20342, 'lie'),  # Le premier Thanksgiving → Le Black Friday
    (14601, 4710, 'lie'),  # Martyre de l'apôtre Pierre → Jésus de Nazareth
    (14601, 6407, 'lie'),  # Martyre de l'apôtre Pierre → Néron
    (14602, 14306, 'lie'),  # Léon le Grand face à Attila → Attila
    (14606, 342, 'lie'),  # La papauté d'Avignon → Palais des papes d'Avignon
    (14606, 14607, 'lie'),  # La papauté d'Avignon → Grand Schisme d'Occident
    (14608, 10506, 'lie'),  # Jules II → Le plafond de la chapelle Sixtine
    (14608, 422, 'lie'),  # Jules II → Basilique Saint-Pierre de Rome
    (14610, 6327, 'lie'),  # Accords du Latran → Benito Mussolini
    (14605, 3006, 'lie'),  # Innocent III → Croisades
    # Lot 9 (5 décembre 2026) : journaux, télécommunications, informatique et grands discours, vérifiés à la main.
    (628, 6349, 'lie'),  # Acta diurna → Jules César
    (6304, 630, 'lie'),  # Cardinal de Richelieu → La Gazette de Renaudot
    (638, 701, 'lie'),  # L'Ami du peuple → Assassinat de Marat
    (660, 661, 'lie'),  # L'Aurore → « J’accuse…! » de Zola
    (8534, 661, 'cree'),  # Émile Zola → « J’accuse…! » de Zola
    (661, 1554, 'lie'),  # « J’accuse…! » de Zola → Affaire Dreyfus
    (661, 5917, 'lie'),  # « J’accuse…! » de Zola → Procès de Zola
    (6318, 660, 'lie'),  # Georges Clemenceau → L'Aurore
    (662, 8103, 'lie'),  # L'Auto → Premier Tour de France
    (662, 8105, 'lie'),  # L'Auto → Le premier maillot jaune
    (681, 654, 'lie'),  # Affaire du Watergate → The Washington Post
    (681, 6136, 'lie'),  # Affaire du Watergate → Richard Nixon
    (679, 685, 'lie'),  # Charlie Hebdo → Attentat contre Charlie Hebdo
    (19509, 19511, 'lie'),  # Câble sous la Manche → Câble transatlantique
    (19516, 19520, 'lie'),  # Les ondes de Hertz → Marconi traverse l'Atlantique
    (19517, 19520, 'lie'),  # Le cohéreur de Branly → Marconi traverse l'Atlantique
    (19519, 19520, 'lie'),  # La radio de Popov → Marconi traverse l'Atlantique
    (19523, 1207, 'lie'),  # Le SOS du Titanic → Naufrage du Titanic
    (19525, 359, 'lie'),  # Radio Tour Eiffel → Tour Eiffel
    (19529, 19531, 'lie'),  # Telstar → Early Bird
    (19533, 19534, 'lie'),  # Premier appel avec un portable → Premier réseau de téléphones mobiles
    (19536, 19537, 'lie'),  # Premier appel GSM → Itinéris, le portable en France
    (19542, 19546, 'lie'),  # La 3G → La 4G
    (19546, 19549, 'lie'),  # La 4G → La 5G
    (19547, 4324, 'fin'),  # Fin du Minitel → Le Minitel
    (19548, 19504, 'lie'),  # Fin du télégramme en France → Le télégraphe électrique anglais (invention ponctuelle : pas « met fin à »)
    (19545, 4330, 'lie'),  # WhatsApp → Premier SMS
    (19541, 19550, 'lie'),  # Les téléphones satellites Iridium → Starlink
    (19528, 19535, 'lie'),  # Câble téléphonique TAT-1 → Câble en fibre optique TAT-8
    (19532, 19535, 'lie'),  # La fibre optique → Câble en fibre optique TAT-8
    (4330, 19536, 'lie'),  # Premier SMS → Premier appel GSM
    (4338, 4303, 'cree'),  # Charles Babbage → La machine analytique de Babbage
    (4339, 4303, 'lie'),  # Ada Lovelace → La machine analytique de Babbage
    (4304, 4303, 'lie'),  # Le premier programme, par Ada Lovelace → La machine analytique de Babbage
    (4342, 4312, 'lie'),  # Grace Hopper → UNIVAC I
    (4346, 4325, 'lie'),  # Louis Pouzin → Internet adopte TCP/IP
    (4347, 8713, 'lie'),  # Margaret Hamilton → Apollo 11 : premiers pas sur la Lune
    (4348, 4322, 'lie'),  # Steve Jobs → L'Apple II
    (4348, 4326, 'lie'),  # Steve Jobs → Le Macintosh
    (4348, 4333, 'lie'),  # Steve Jobs → L'iPod
    (4349, 4327, 'lie'),  # Bill Gates → Windows 1.0
    (4328, 4325, 'lie'),  # Le World Wide Web → Internet adopte TCP/IP
    (4317, 4325, 'lie'),  # Premier message sur ARPANET → Internet adopte TCP/IP
    (4318, 4317, 'lie'),  # Le courriel et l'arobase → Premier message sur ARPANET
    (4311, 4314, 'lie'),  # Le transistor → Le circuit intégré
    (4314, 4319, 'lie'),  # Le circuit intégré → Le microprocesseur Intel 4004
    (4331, 4335, 'lie'),  # Deep Blue bat Kasparov → AlphaGo bat Lee Sedol
    (4335, 4336, 'lie'),  # AlphaGo bat Lee Sedol → ChatGPT
    (4306, 1413, 'lie'),  # Les cartes perforées de Hollerith → IBM
    (4323, 1413, 'lie'),  # L'IBM PC → IBM
    (12303, 3006, 'debut'),  # Appel d'Urbain II à Clermont → Croisades
    (12303, 3060, 'lie'),  # Appel d'Urbain II à Clermont → Prise de Jérusalem par les croisés
    (12308, 3091, 'lie'),  # Discours de l'infamie → Attaque de Pearl Harbor
    (12308, 6131, 'lie'),  # Discours de l'infamie → Franklin D. Roosevelt
    (12312, 720, 'lie'),  # Discours de Lumumba à l'indépendance → Assassinat de Patrice Lumumba
    (12316, 1576, 'lie'),  # « Abattez ce mur ! » → Chute du mur de Berlin
    (12318, 3034, 'lie'),  # Villepin à l'ONU contre la guerre en Irak → Guerre d'Irak
    (10438, 12319, 'lie'),  # Malala Yousafzai → Malala à l'ONU
    (12305, 3076, 'lie'),  # Discours de Gettysburg → Bataille de Gettysburg
    (12305, 3016, 'lie'),  # Discours de Gettysburg → Guerre de Sécession
    (12301, 3002, 'lie'),  # Oraison funèbre de Périclès → Guerre du Péloponnèse
    # Contrôle d'ensemble (5 décembre 2026) : Brunelleschi, le Bernin, Kepler et Euler passent de « auteur de » à « lié à »
    # (coupole, colonnade, conjecture démontrée en 1998, symbole π introduit par William Jones) ; Palladio « a influencé » le palladianisme, né après lui.
    # Lot 10 : indépendance de l'Inde et émeutes de Stonewall (fiche créée, 16022).
    (6320, 11412, 'lie'),  # Gandhi → Indépendance et partition de l'Inde
    (6331, 11412, 'lie'),  # Jawaharlal Nehru → Indépendance et partition de l'Inde
    (12311, 11412, 'lie'),  # « Rendez-vous avec le destin » → Indépendance et partition de l'Inde
    (12309, 11412, 'lie'),  # « Quit India » de Gandhi → Indépendance et partition de l'Inde
    (16022, 20345, 'debut'),  # Émeutes de Stonewall → Première marche des fiertés
    # Lot 11 (5 décembre 2026) : noms complets cités dans les fiches ajoutées depuis le lot 1 (cinéastes, acteurs, chanteurs, peintres, sportifs…),
    # relus un par un ; écartés : homonymes (l'empereur Henri IV à Canossa, etc.) et ceux déjà refusés au lot 1.
    (15410, 506, 'lie'),  # Abebe Bikila → Jeux d'été de Rome 1960
    (16010, 698, 'lie'),  # Marie de Médicis → Assassinat de Concini
    (14418, 4827, 'lie'),  # Paul Newman → Rolex Daytona
    (14201, 5002, 'cree'),  # Georges Méliès → Le Voyage dans la Lune
    (14409, 5005, 'lie'),  # Jean Gabin → La Grande Illusion
    (14207, 5005, 'cree'),  # Jean Renoir → La Grande Illusion
    (14211, 5006, 'cree'),  # Marcel Carné → Quai des brumes
    (14409, 5006, 'lie'),  # Jean Gabin → Quai des brumes
    (14207, 5007, 'cree'),  # Jean Renoir → La Règle du jeu
    (14211, 5008, 'cree'),  # Marcel Carné → Les Enfants du paradis
    (14405, 5008, 'lie'),  # Arletty → Les Enfants du paradis
    (14212, 5010, 'cree'),  # Jacques Tati → Jour de fête
    (14415, 5012, 'lie'),  # Simone Signoret → Les Diaboliques
    (14212, 5014, 'cree'),  # Jacques Tati → Mon oncle
    (14221, 5015, 'cree'),  # François Truffaut → Les Quatre Cents Coups
    (14425, 5017, 'lie'),  # Jean-Paul Belmondo → À bout de souffle
    (14220, 5017, 'cree'),  # Jean-Luc Godard → À bout de souffle
    (14221, 5018, 'cree'),  # François Truffaut → Jules et Jim
    (14420, 5018, 'lie'),  # Jeanne Moreau → Jules et Jim
    (14411, 5020, 'lie'),  # Louis de Funès → Le Corniaud
    (14412, 5020, 'lie'),  # Bourvil → Le Corniaud
    (14411, 5022, 'lie'),  # Louis de Funès → La Grande Vadrouille
    (14412, 5022, 'lie'),  # Bourvil → La Grande Vadrouille
    (14426, 5023, 'lie'),  # Alain Delon → Le Samouraï
    (14913, 5027, 'lie'),  # Marcel Pagnol → Jean de Florette
    (14204, 5101, 'cree'),  # D. W. Griffith → Naissance d'une nation
    (14403, 5102, 'cree'),  # Charlie Chaplin → Le Kid
    (14214, 5109, 'cree'),  # Orson Welles → Citizen Kane
    (14406, 5110, 'lie'),  # Humphrey Bogart → Casablanca
    (14209, 5113, 'cree'),  # Alfred Hitchcock → Fenêtre sur cour
    (14422, 5113, 'lie'),  # Grace Kelly → Fenêtre sur cour
    (14419, 5115, 'lie'),  # Marilyn Monroe → Certains l'aiment chaud
    (14219, 5119, 'cree'),  # Stanley Kubrick → 2001, l'Odyssée de l'espace
    (14417, 5120, 'lie'),  # Marlon Brando → Le Parrain
    (15113, 5425, 'courant'),  # Gustave Moreau → Le symbolisme
    (15419, 8210, 'lie'),  # Billie Jean King → La bataille des sexes
    (15422, 8313, 'lie'),  # Niki Lauda → Accident de Niki Lauda
    (15325, 10120, 'courant'),  # Fela Kuti → L'afrobeat
    (15109, 10515, 'cree'),  # Caspar David Friedrich → Le Voyageur contemplant une mer de nuages
    (15123, 10535, 'cree'),  # Edward Hopper → Nighthawks
    (14419, 10536, 'lie'),  # Marilyn Monroe → Marilyn Diptych
    (15308, 10810, 'cree'),  # Boris Vian → Le Déserteur
    (15330, 10818, 'lie'),  # Jane Birkin → Je t'aime… moi non plus
    (15324, 10820, 'lie'),  # Joe Dassin → Aux Champs-Élysées
    (15333, 10824, 'cree'),  # Michel Berger → Résiste
    (15332, 10824, 'lie'),  # France Gall → Résiste
    (15332, 10827, 'lie'),  # France Gall → Ella, elle l'a
    (14901, 11108, 'cree'),  # Robert Louis Stevenson → L'Île au trésor
    (14904, 11109, 'cree'),  # Rudyard Kipling → Le Livre de la jungle
    (14501, 11207, 'lie'),  # Le Cid Campeador → Le Cid (Corneille)
    (15221, 12121, 'cree'),  # Kurt Weill → L'Opéra de quat'sous
    (14417, 12125, 'lie'),  # Marlon Brando → Un tramway nommé Désir
    (15421, 12409, 'lie'),  # Kareem Abdul-Jabbar → LeBron James dépasse Kareem Abdul-Jabbar
    (15333, 13010, 'cree'),  # Michel Berger → Starmania
    (140, 14608, 'lie'),  # Michel-Ange → Jules II
    (6020, 14705, 'lie'),  # Valéry Giscard d'Estaing → Premier sommet du G6 à Rambouillet
    (6433, 20910, 'lie'),  # Louis XIV → La perruque
    (6433, 20911, 'lie'),  # Louis XIV → La coiffure à la Fontange
    (14417, 20920, 'lie'),  # Marlon Brando → Le tee-shirt sort des dessous
    # Lot 12 (5 décembre 2026) : proposés par outils/candidats_liens.py, relus un par un.
    (15509, 714, 'lie'),  # Rosa Luxemburg → Assassinat de Rosa Luxemburg
    (15511, 717, 'lie'),  # Léon Trotski → Assassinat de Léon Trotski
    (15525, 723, 'lie'),  # Malcolm X → Assassinat de Malcolm X
    (15527, 725, 'lie'),  # Martin Luther King → Assassinat de Martin Luther King
    (15523, 732, 'lie'),  # Anouar el-Sadate → Assassinat d'Anouar el-Sadate
    (15522, 733, 'lie'),  # Indira Gandhi → Assassinat d'Indira Gandhi
    (15524, 738, 'lie'),  # Yitzhak Rabin → Assassinat d'Yitzhak Rabin
    (15526, 5931, 'lie'),  # Robert Badinter → Procès de Patrick Henry
    (15527, 8821, 'lie'),  # Martin Luther King → La marche sur Washington
    (15526, 8826, 'lie'),  # Robert Badinter → Abolition de la peine de mort en France
    (15530, 9820, 'lie'),  # Václav Havel → La révolution de Velours
    (15532, 11910, 'lie'),  # Lech Wałęsa → Solidarność
    (15609, 5903, 'lie'),  # Jeanne d'Arc → Procès de Jeanne d'Arc
    (15609, 5904, 'lie'),  # Jeanne d'Arc → Procès de Gilles de Rais
    (15609, 10204, 'lie'),  # Jeanne d'Arc → Traité de Troyes
    (15609, 3063, 'lie'),  # Jeanne d'Arc → Jeanne d'Arc délivre Orléans
    # Lot 13 (5 décembre 2026) : assassinats, crises économiques, expositions universelles et crises politiques reliés à leur guerre, leur cause ou leurs acteurs, vérifiés à la main.
    (711, 3018, 'debut'),  # Attentat de Sarajevo → Première Guerre mondiale
    (711, 1557, 'lie'),  # Attentat de Sarajevo → Crise de juillet 1914
    (699, 3010, 'episode'),  # Assassinat de Wallenstein → Guerre de Trente Ans
    (692, 3007, 'episode'),  # Assassinat de Louis d'Orléans → Guerre de Cent Ans
    (693, 3007, 'episode'),  # Assassinat de Jean sans Peur → Guerre de Cent Ans
    (692, 693, 'lie'),  # Assassinat de Louis d'Orléans → Assassinat de Jean sans Peur
    (718, 3021, 'episode'),  # Assassinat de l'amiral Darlan → Seconde Guerre mondiale
    (721, 3026, 'episode'),  # Assassinat de Ngô Đình Diệm → Guerre du Viêt Nam
    (737, 11320, 'debut'),  # Avion du président Habyarimana → Génocide des Tutsi au Rwanda
    (739, 3110, 'lie'),  # Assassinat d'Ahmed Chah Massoud → Attentats du 11 septembre 2001
    (726, 6134, 'lie'),  # Assassinat de Robert Kennedy → John F. Kennedy
    (703, 6442, 'lie'),  # Assassinat du duc de Berry → Louis XVIII
    (713, 6448, 'lie'),  # Assassinat de Raspoutine → Nicolas II
    (724, 8828, 'lie'),  # Assassinat de Hendrik Verwoerd → Fin de l'apartheid : premières élections libres
    (1467, 1468, 'debut'),  # Jeudi noir à Wall Street → Grande Dépression
    (1468, 6330, 'lie'),  # Grande Dépression → Adolf Hitler
    (1470, 1468, 'lie'),  # Faillite de la Creditanstalt → Grande Dépression
    (1469, 1468, 'lie'),  # Dust Bowl → Grande Dépression
    (1466, 1558, 'lie'),  # Hyperinflation en Allemagne → Occupation de la Ruhr
    (1462, 544, 'lie'),  # Krach de Vienne et Longue Dépression → Exposition universelle de Vienne 1873
    (1451, 1452, 'lie'),  # Système de Law → Bulle des mers du Sud
    (1453, 9806, 'lie'),  # Crise de 1788-1789 → La Révolution française
    (1454, 9806, 'lie'),  # Effondrement des assignats → La Révolution française
    (1458, 9812, 'lie'),  # Crise de 1847 → Révolution de février 1848 et Printemps des peuples
    (1472, 6136, 'lie'),  # Fin de la convertibilité du dollar en or → Richard Nixon
    (3028, 1473, 'debut'),  # Guerre du Kippour → Premier choc pétrolier
    (1474, 9819, 'lie'),  # Second choc pétrolier → La révolution iranienne
    (1474, 3029, 'lie'),  # Second choc pétrolier → Guerre Iran-Irak
    (1485, 1486, 'lie'),  # Crise des subprimes → Crise de la dette grecque
    (1488, 1539, 'lie'),  # Récession du Covid-19 → Pandémie de Covid-19
    (1490, 3036, 'lie'),  # Retour de l'inflation et crise de l'énergie → Invasion de l'Ukraine par la Russie
    (1443, 1494, 'lie'),  # Crise du IIIe siècle romain → Peste de Cyprien
    (1450, 6433, 'lie'),  # Grand hiver de 1709 → Louis XIV
    (548, 359, 'lie'),  # Exposition universelle de Paris 1889 → Tour Eiffel
    (545, 19512, 'lie'),  # Exposition du Centenaire de Philadelphie 1876 → Le téléphone
    (546, 357, 'lie'),  # Exposition universelle de Paris 1878 → Statue de la Liberté
    (552, 487, 'lie'),  # Exposition de Saint-Louis 1904 → Jeux d'été de Saint-Louis 1904
    (552, 10211, 'lie'),  # Exposition de Saint-Louis 1904 → Vente de la Louisiane
    (555, 361, 'lie'),  # Exposition Panama-Pacifique de San Francisco 1915 → Canal de Panama
    (557, 10533, 'lie'),  # Exposition internationale de Paris 1937 → Guernica
    (559, 368, 'lie'),  # Expo 58 de Bruxelles → Atomium
    (566, 5709, 'lie'),  # Expo 92 de Séville → Christophe Colomb
    (543, 6001, 'lie'),  # Exposition universelle de Paris 1867 → Louis-Napoléon Bonaparte
    (541, 6001, 'lie'),  # Exposition universelle de Paris 1855 → Louis-Napoléon Bonaparte
    (573, 1539, 'lie'),  # Expo 2020 de Dubaï → Pandémie de Covid-19
    (1544, 5913, 'lie'),  # Affaire du collier de la reine → Procès de Marie-Antoinette
    (1546, 6441, 'lie'),  # Coup d'État du 18 Brumaire → Napoléon Ier
    (1546, 9806, 'fin'),  # Coup d'État du 18 Brumaire → La Révolution française
    (1547, 6441, 'lie'),  # Les Cent-Jours → Napoléon Ier
    (1547, 3075, 'lie'),  # Les Cent-Jours → Bataille de Waterloo
    (1550, 3017, 'lie'),  # Commune de Paris → Guerre franco-allemande de 1870
    (1551, 6003, 'lie'),  # Crise du 16 mai 1877 → Patrice de Mac Mahon
    (1553, 361, 'lie'),  # Scandale de Panama → Canal de Panama
    (1557, 3018, 'debut'),  # Crise de juillet 1914 → Première Guerre mondiale
    (1558, 3083, 'lie'),  # Occupation de la Ruhr → Traité de Versailles
    (1559, 6330, 'lie'),  # Incendie du Reichstag → Adolf Hitler
    (1561, 3021, 'lie'),  # Accords de Munich → Seconde Guerre mondiale
    (1561, 6330, 'lie'),  # Accords de Munich → Adolf Hitler
    (1562, 3023, 'episode'),  # Blocus de Berlin → Guerre froide
    (1564, 3023, 'episode'),  # Insurrection de Budapest → Guerre froide
    (1563, 6337, 'lie'),  # Crise de Suez → Gamal Abdel Nasser
    (1565, 3025, 'episode'),  # Crise de mai 1958 → Guerre d'Algérie
    (1565, 6018, 'lie'),  # Crise de mai 1958 → Charles de Gaulle
    (1566, 3025, 'episode'),  # Putsch des généraux → Guerre d'Algérie
    (1567, 3023, 'episode'),  # Construction du mur de Berlin → Guerre froide
    (1567, 1576, 'lie'),  # Construction du mur de Berlin → Chute du mur de Berlin
    (1567, 12313, 'lie'),  # Construction du mur de Berlin → « Ich bin ein Berliner »
    (1568, 3023, 'episode'),  # Crise des missiles de Cuba → Guerre froide
    (1568, 6134, 'lie'),  # Crise des missiles de Cuba → John F. Kennedy
    (1569, 3023, 'episode'),  # Printemps de Prague → Guerre froide
    (1570, 6018, 'lie'),  # Mai 68 → Charles de Gaulle
    (1571, 11514, 'lie'),  # Coup d'État au Chili → Salvador Allende
    (1574, 11910, 'lie'),  # État de guerre en Pologne → Solidarność
    (1577, 1578, 'lie'),  # Putsch de Moscou → Fin de l'URSS
    (1577, 6343, 'lie'),  # Putsch de Moscou → Mikhaïl Gorbatchev
    (1578, 3023, 'fin'),  # Fin de l'URSS → Guerre froide
    (1579, 15529, 'lie'),  # Crise constitutionnelle russe → Boris Eltsine
    (1584, 9823, 'lie'),  # Printemps arabe → La révolution tunisienne
    (1584, 3035, 'lie'),  # Printemps arabe → Guerre civile syrienne
    (1585, 3036, 'lie'),  # Révolution de Maïdan → Invasion de l'Ukraine par la Russie
    (1573, 9819, 'lie'),  # Crise des otages en Iran → La révolution iranienne
    (1581, 6142, 'lie'),  # Élection Bush contre Gore → George W. Bush
    # Inventions et inventeurs, lot 2
    (21330, 21301, 'cree'),  # John Kay → La navette volante
    (21331, 21302, 'cree'),  # James Hargreaves → La spinning jenny
    (21333, 21303, 'cree'),  # Jouffroy d'Abbans → Le Pyroscaphe
    (21334, 21304, 'cree'),  # Eli Whitney → L'égreneuse à coton
    (21336, 21306, 'cree'),  # Karl Drais → La draisienne
    (21339, 21307, 'cree'),  # Samuel Colt → Le revolver Colt
    (21342, 21312, 'cree'),  # Emile Berliner → Le gramophone
    (21341, 21313, 'cree'),  # John Boyd Dunlop → Le pneu de Dunlop
    (21343, 21314, 'cree'),  # George Eastman → L'appareil Kodak
    (14202, 21315, 'cree'),  # Louis Lumière → Le cinématographe
    (21346, 21317, 'cree'),  # John Logie Baird → La télévision de Baird
    (21348, 21319, 'cree'),  # Chester Carlson → La photocopie
    (5745, 21320, 'cree'),  # Jacques-Yves Cousteau → Le scaphandre autonome
    (21349, 21321, 'cree'),  # Edwin Land → Le Polaroid
    (21350, 21323, 'cree'),  # Shuji Nakamura → La LED bleue
    (21327, 4002, 'cree'),  # Cai Lun → Le papier
    (21328, 4005, 'lie'),  # Bi Sheng → L'imprimerie à caractères mobiles
    (21329, 19114, 'cree'),  # Al-Jazari → L'horloge éléphant
    (21332, 20605, 'cree'),  # Richard Arkwright → L'usine de Cromford
    (21335, 19408, 'lie'),  # Philippe Lebon → L'éclairage au gaz
    (21337, 19507, 'cree'),  # Samuel Morse → Le message de Morse
    (21338, 20116, 'cree'),  # Elisha Otis → L'ascenseur pour passagers
    (21340, 20720, 'cree'),  # Josephine Cochrane → Le lave-vaisselle
    (21344, 19520, 'cree'),  # Guglielmo Marconi → Marconi traverse l'Atlantique
    (21345, 20727, 'cree'),  # Willis Carrier → La climatisation
    (21347, 20737, 'cree'),  # László Bíró → Le stylo à bille
    # Automobile, Aviation et Expositions universelles
    (5810, 21424, 'lie'),  # Jean Mermoz → Mermoz traverse l'Atlantique Sud
    (5807, 21425, 'lie'),  # Amelia Earhart → traversée de l'Atlantique en solitaire
    (5809, 21427, 'lie'),  # Antoine de Saint-Exupéry → Disparition de Saint-Exupéry
    (116, 21441, 'lie'),  # Le Corbusier → Exposition des arts décoratifs 1925
    (114, 21443, 'lie'),  # Mies van der Rohe → Exposition de Barcelone 1929 (pavillon allemand)
    (1419, 21417, 'lie'),  # Volkswagen → Le scandale du diesel
    # Montres, ingénieurs et inventeurs (lot 2)
    (21513, 20222, 'cree'),  # Eugène Belgrand → Les égouts de Belgrand
    (21514, 20224, 'lie'),  # Joseph Bazalgette → La Grande Puanteur
    (21520, 19730, 'cree'),  # Joseph Monier → Le béton armé
    (21521, 4017, 'lie'),  # Charles Cros → Le phonographe
    (21517, 369, 'lie'),  # Ove Arup → Opéra de Sydney
    (21517, 370, 'lie'),  # Ove Arup → Centre Pompidou
    # Lot 0 (5 décembre 2026) : dernières propositions de candidats_liens.py, relues une par une.
    (6435, 15905, 'lie'),  # Pierre le Grand → Bataille de Poltava
    (8502, 16102, 'cree'),  # Virgile → L'Énéide de Virgile
    (8603, 16111, 'cree'),  # Platon → L'Atlantide de Platon
    (6401, 16115, 'lie'),  # Toutânkhamon → La malédiction de Toutânkhamon
    (468, 16128, 'lie'),  # Tony Parker → Tony Parker meilleur joueur des finales
    (15419, 16233, 'lie'),  # Billie Jean King → Première Fed Cup
    (15419, 16235, 'lie'),  # Billie Jean King → Naissance de la WTA
    (453, 16236, 'lie'),  # Yannick Noah → La France gagne la Coupe Davis
    (6450, 21447, 'lie'),  # Élisabeth II → Expo 88 de Brisbane
    # Lot 2 (5 décembre 2026) : grands repères (importance 4 et 5) sans lien ou presque. Liens de connaissance vérifiés :
    # auteur, maître et élève, rivaux, épisodes datés dans leur période. Aucun ajout à la Seconde Guerre mondiale.
    (5401, 5402, 'lie'),  # Peintures de la grotte Chauvet → Peintures de la grotte de Lascaux
    (19601, 9801, 'episode'),  # Domestication du blé → La révolution néolithique
    (19602, 9801, 'episode'),  # Domestication des chèvres et des moutons → La révolution néolithique
    (19603, 9801, 'episode'),  # Domestication du riz → La révolution néolithique
    (20103, 9801, 'episode'),  # Çatal Höyük → La révolution néolithique
    (10301, 9801, 'episode'),  # Jéricho → La révolution néolithique
    (83, 5501, 'courant'),  # Imhotep → L'architecture de l'Égypte pharaonique
    (10304, 10007, 'lie'),  # Fondation de Rome → République romaine
    (10304, 10012, 'lie'),  # Fondation de Rome → Empire romain
    (19804, 19805, 'lie'),  # Premières pièces de monnaie → Les pièces de Crésus
    (4705, 10011, 'influence'),  # Confucius → Dynastie Han
    (6404, 10010, 'cree'),  # Qin Shi Huang → Dynastie Qin
    (6404, 9603, 'bati'),  # Qin Shi Huang → L'armée de terre cuite
    (6404, 19808, 'cree'),  # Qin Shi Huang → La monnaie unique de l'empereur Qin
    (6404, 335, 'lie'),  # Qin Shi Huang → Grande Muraille de Chine
    (6405, 6349, 'lie'),  # Cléopâtre VII → Jules César
    (6408, 4712, 'cree'),  # Constantin Ier → Édit de Milan
    (6408, 10309, 'cree'),  # Constantin Ier → Fondation de Constantinople
    (6408, 4713, 'lie'),  # Constantin Ier → Concile de Nicée
    (6409, 10015, 'lie'),  # Justinien → Empire byzantin
    (10405, 10015, 'lie'),  # Théodora → Empire byzantin
    (403, 10015, 'lie'),  # Sainte-Sophie de Constantinople → Empire byzantin
    (5504, 10015, 'courant'),  # L'architecture byzantine → Empire byzantin
    (5404, 10015, 'courant'),  # L'icône byzantine → Empire byzantin
    (3064, 10015, 'fin'),  # Prise de Constantinople → Empire byzantin
    (8801, 8802, 'influence'),  # La Grande Charte (Magna Carta) → L'Habeas Corpus
    (3043, 8801, 'lie'),  # Guerre franco-anglaise de 1202-1214 → La Grande Charte (Magna Carta)
    (5705, 10314, 'lie'),  # Marco Polo → Pékin, capitale de Kubilai Khan
    (6425, 10025, 'lie'),  # Soliman le Magnifique → Empire ottoman
    (3064, 10025, 'episode'),  # Prise de Constantinople → Empire ottoman
    (3065, 10025, 'episode'),  # Bataille de Lépante → Empire ottoman
    (3069, 10025, 'episode'),  # Bataille de Vienne → Empire ottoman
    (11905, 10025, 'episode'),  # Bataille de Mohács → Empire ottoman
    (11702, 10025, 'episode'),  # La révolte arabe → Empire ottoman
    (93, 10025, 'lie'),  # Mimar Sinan → Empire ottoman
    (6326, 10025, 'lie'),  # Mustafa Kemal Atatürk → Empire ottoman
    (3064, 403, 'lie'),  # Prise de Constantinople → Sainte-Sophie de Constantinople
    (5714, 5715, 'lie'),  # Fernand de Magellan → Juan Sebastián Elcano
    (6426, 6424, 'rival'),  # Charles Quint → François Ier
    (6426, 4729, 'lie'),  # Charles Quint → Martin Luther
    (6426, 6425, 'rival'),  # Charles Quint → Soliman le Magnifique
    (19108, 19122, 'lie'),  # Le calendrier julien → Le calendrier grégorien
    (19122, 19139, 'lie'),  # Le calendrier grégorien → La Russie adopte le calendrier grégorien
    (4604, 9419, 'cree'),  # Isaac Newton → Newton et la gravitation universelle
    (4604, 19908, 'cree'),  # Isaac Newton → Newton décompose la lumière
    (4604, 7021, 'rival'),  # Isaac Newton → Gottfried Wilhelm Leibniz
    (4604, 9324, 'lie'),  # Isaac Newton → Calcul infinitésimal
    (5209, 9419, 'lie'),  # Edmond Halley → Newton et la gravitation universelle
    (4604, 9802, 'courant'),  # Isaac Newton → La révolution scientifique
    (9413, 9419, 'influence'),  # Lois de Kepler → Newton et la gravitation universelle
    (9419, 9421, 'lie'),  # Newton et la gravitation universelle → Retour de la comète de Halley
    (8618, 8616, 'rival'),  # Jean-Jacques Rousseau → Voltaire
    (8618, 8619, 'lie'),  # Jean-Jacques Rousseau → Denis Diderot
    (8618, 9806, 'influence'),  # Jean-Jacques Rousseau → La Révolution française
    (8620, 8622, 'influence'),  # Emmanuel Kant → Georg Wilhelm Friedrich Hegel
    (6101, 3013, 'lie'),  # George Washington → Guerre d'indépendance des États-Unis
    (6101, 3070, 'lie'),  # George Washington → Siège de Yorktown
    (6101, 10322, 'lie'),  # George Washington → Choix du site de Washington
    (6103, 8804, 'cree'),  # Thomas Jefferson → Déclaration d'indépendance des États-Unis
    (6103, 10211, 'lie'),  # Thomas Jefferson → Vente de la Louisiane
    (6103, 5726, 'lie'),  # Thomas Jefferson → Expédition Lewis et Clark
    (14504, 8518, 'influence'),  # Le livre populaire de Faust → Johann Wolfgang von Goethe
    (8518, 308, 'influence'),  # Johann Wolfgang von Goethe → Charles Gounod
    (8518, 15211, 'influence'),  # Johann Wolfgang von Goethe → Jules Massenet
    (19406, 9805, 'episode'),  # La machine à vapeur de Watt → La révolution industrielle
    (4030, 9805, 'courant'),  # James Watt → La révolution industrielle
    (21332, 9805, 'courant'),  # Richard Arkwright → La révolution industrielle
    (20605, 9805, 'episode'),  # L'usine de Cromford → La révolution industrielle
    (4012, 9805, 'episode'),  # Le métier à tisser Jacquard → La révolution industrielle
    (19203, 9805, 'episode'),  # La locomotive de Trevithick → La révolution industrielle
    (19204, 9805, 'episode'),  # Ligne Stockton–Darlington → La révolution industrielle
    (20611, 9805, 'episode'),  # Factory Act → La révolution industrielle
    (4029, 8804, 'cree'),  # Benjamin Franklin → Déclaration d'indépendance des États-Unis
    (6102, 8804, 'cree'),  # John Adams → Déclaration d'indépendance des États-Unis
    (8804, 3013, 'episode'),  # Déclaration d'indépendance des États-Unis → Guerre d'indépendance des États-Unis
    (11504, 11503, 'lie'),  # Simón Bolívar → José de San Martín
    (11504, 11507, 'lie'),  # Simón Bolívar → Bataille d'Ayacucho
    (15504, 8806, 'cree'),  # La Fayette → Déclaration des droits de l'homme et du citoyen
    (8806, 9806, 'episode'),  # Déclaration des droits de l'homme et du citoyen → La Révolution française
    (8805, 8806, 'lie'),  # Abolition des privilèges → Déclaration des droits de l'homme et du citoyen
    (8806, 8819, 'influence'),  # Déclaration des droits de l'homme et du citoyen → Déclaration universelle des droits de l'homme
    (6314, 10037, 'cree'),  # Otto von Bismarck → Empire allemand
    (6314, 3017, 'lie'),  # Otto von Bismarck → Guerre franco-allemande de 1870
    (6314, 6447, 'lie'),  # Otto von Bismarck → Guillaume II
    (8628, 19828, 'cree'),  # Karl Marx → Le Capital de Marx
    (8628, 6321, 'influence'),  # Karl Marx → Lénine
    (7041, 5436, 'influence'),  # Sigmund Freud → Le surréalisme
    (6127, 3083, 'lie'),  # Woodrow Wilson → Traité de Versailles
    (6127, 3018, 'lie'),  # Woodrow Wilson → Première Guerre mondiale
    (6132, 3099, 'lie'),  # Harry S. Truman → Bombardements atomiques de Hiroshima et Nagasaki
    (6132, 14703, 'lie'),  # Harry S. Truman → Conférence de Potsdam
    (6132, 10222, 'lie'),  # Harry S. Truman → Traité de l'Atlantique Nord
    (6132, 3024, 'lie'),  # Harry S. Truman → Guerre de Corée
    (235, 10110, 'courant'),  # Louis Armstrong → Le jazz
    (235, 189, 'lie'),  # Louis Armstrong → Ella Fitzgerald
    (1001, 1002, 'rival'),  # L'Éole de Clément Ader → Premier vol des frères Wright
    (4523, 10, 'cree'),  # Henry Ford → Chaîne de montage mobile chez Ford
    (10, 9, 'lie'),  # Chaîne de montage mobile chez Ford → Ford T
    (10, 20622, 'lie'),  # Chaîne de montage mobile chez Ford → Le taylorisme
    (6450, 6451, 'lie'),  # Élisabeth II → Charles III
    (6450, 14102, 'lie'),  # Élisabeth II → Château de Windsor
    (19318, 1010, 'lie'),  # Alcock et Brown traversent l'Atlantique → Lindbergh traverse l'Atlantique
    (19320, 1010, 'lie'),  # Disparition de L'Oiseau blanc → Lindbergh traverse l'Atlantique
    (7043, 1521, 'cree'),  # Alexander Fleming → Fleming découvre la pénicilline
    (5240, 1521, 'lie'),  # Dorothy Hodgkin → Fleming découvre la pénicilline
    (5748, 8713, 'lie'),  # Neil Armstrong → Apollo 11 : premiers pas sur la Lune
    (1117, 1013, 'lie'),  # Douglas C-47 Dakota → Douglas DC-3
    (1011, 1013, 'rival'),  # Boeing 247 → Douglas DC-3
    (3097, 16334, 'episode'),  # Libération d'Auschwitz → La Shoah
    (16333, 16334, 'episode'),  # Conférence de Wannsee → La Shoah
    (11616, 16334, 'episode'),  # Rafle du Vél d'Hiv → La Shoah
    (15911, 16334, 'episode'),  # Sauvetage des Juifs du Danemark → La Shoah
    (10432, 16334, 'lie'),  # Anne Frank → La Shoah
    (14924, 16334, 'lie'),  # Primo Levi → La Shoah
    (1374, 16334, 'lie'),  # Maus → La Shoah
    (5925, 16334, 'lie'),  # Procès de Nuremberg → La Shoah
    (15513, 11708, 'cree'),  # David Ben Gourion → Création de l'État d'Israël
    (11707, 11708, 'lie'),  # Plan de partage de la Palestine → Création de l'État d'Israël
    (11703, 11708, 'lie'),  # Déclaration Balfour → Création de l'État d'Israël
    (6334, 11708, 'lie'),  # Golda Meir → Création de l'État d'Israël
    (11708, 3027, 'lie'),  # Création de l'État d'Israël → Guerre des Six Jours
    (6333, 11413, 'cree'),  # Mao Zedong → Proclamation de la république populaire de Chine
    (11410, 11413, 'lie'),  # La Longue Marche → Proclamation de la république populaire de Chine
    (11413, 11415, 'lie'),  # Proclamation de la république populaire de Chine → Le Grand Bond en avant
    (6345, 3036, 'lie'),  # Vladimir Poutine → Invasion de l'Ukraine par la Russie
    (6345, 15529, 'lie'),  # Vladimir Poutine → Boris Eltsine
    (6342, 6347, 'lie'),  # Helmut Kohl → Angela Merkel
    (6347, 19449, 'lie'),  # Angela Merkel → L'Allemagne sort du nucléaire
    (10223, 10224, 'lie'),  # Traité de Paris : la CECA → Traités de Rome
    (16314, 10224, 'lie'),  # Conférence de Messine → Traités de Rome
    (6328, 10224, 'lie'),  # Robert Schuman → Traités de Rome
    (6329, 10224, 'lie'),  # Jean Monnet → Traités de Rome
    (10224, 10229, 'lie'),  # Traités de Rome → Traité de Maastricht
    (4536, 8702, 'cree'),  # Sergueï Korolev → Spoutnik 1, premier satellite
    (8702, 8703, 'lie'),  # Spoutnik 1, premier satellite → La chienne Laïka en orbite
    (8702, 8705, 'lie'),  # Spoutnik 1, premier satellite → Création de la NASA
    (1019, 1023, 'rival'),  # De Havilland Comet → Boeing 707
    (1024, 1023, 'rival'),  # Douglas DC-8 → Boeing 707
    (205, 264, 'lie'),  # John Lennon → The Beatles
    (208, 264, 'lie'),  # Paul McCartney → The Beatles
    (243, 264, 'lie'),  # Ravi Shankar → The Beatles
    (6143, 6145, 'lie'),  # Barack Obama → Joe Biden
    (6143, 3033, 'lie'),  # Barack Obama → Guerre d'Afghanistan (2001-2021)
    (1031, 1050, 'lie'),  # Boeing 747 → Livraison du dernier Boeing 747
    (19328, 1031, 'lie'),  # Catastrophe de Tenerife → Boeing 747
    (1032, 1033, 'lie'),  # Concorde → Accident du Concorde à Gonesse
    (1030, 1032, 'rival'),  # Tupolev Tu-144 → Concorde
    (19436, 8924, 'lie'),  # Catastrophe de Tchernobyl → Séisme, tsunami et accident de Fukushima
    (19436, 19435, 'lie'),  # Catastrophe de Tchernobyl → Accident de Three Mile Island
    (19436, 19437, 'lie'),  # Catastrophe de Tchernobyl → L'Italie sort du nucléaire
    (20601, 334, 'lie'),  # Les bâtisseurs des pyramides → Pyramide de Khéops
    (334, 10001, 'episode'),  # Pyramide de Khéops → Ancien Empire égyptien
    (8602, 8603, 'maitre'),  # Socrate → Platon
    (8603, 7004, 'maitre'),  # Platon → Aristote
    (6407, 10012, 'lie'),  # Néron → Empire romain
    (338, 10012, 'lie'),  # Colisée → Empire romain
    (16004, 10012, 'lie'),  # Hadrien → Empire romain
    (8607, 10012, 'lie'),  # Marc Aurèle → Empire romain
    (8902, 10012, 'episode'),  # Le Vésuve ensevelit Pompéi → Empire romain
    (6475, 6410, 'lie'),  # Childéric Ier → Clovis
    (4719, 4720, 'lie'),  # L'Hégire → Le Coran mis par écrit sous Othman
    (6416, 3006, 'lie'),  # Saint Louis (Louis IX) → Croisades
    (1495, 1496, 'lie'),  # Peste de Justinien → Peste noire
    (11202, 1496, 'lie'),  # Le Décaméron → Peste noire
    (5709, 6422, 'lie'),  # Christophe Colomb → Isabelle la Catholique
    (5709, 19614, 'lie'),  # Christophe Colomb → L'échange colombien
    (5709, 5711, 'lie'),  # Christophe Colomb → Amerigo Vespucci
    (7013, 4601, 'influence'),  # Nicolas Copernic → Galilée
    (7013, 9802, 'courant'),  # Nicolas Copernic → La révolution scientifique
    (9411, 9802, 'debut'),  # Copernic publie le système héliocentrique → La révolution scientifique
    (7007, 9411, 'lie'),  # Ptolémée → Copernic publie le système héliocentrique
    (8511, 3065, 'lie'),  # Miguel de Cervantès → Bataille de Lépante
    (6473, 3066, 'lie'),  # Charles IX → Massacre de la Saint-Barthélemy
    (10409, 3066, 'lie'),  # Catherine de Médicis → Massacre de la Saint-Barthélemy
    (6431, 3066, 'lie'),  # Henri IV → Massacre de la Saint-Barthélemy
    (6304, 6432, 'lie'),  # Cardinal de Richelieu → Louis XIII
    (6304, 6305, 'lie'),  # Cardinal de Richelieu → Cardinal Mazarin
    (6304, 11219, 'lie'),  # Cardinal de Richelieu → Les Trois Mousquetaires
    (7019, 9802, 'courant'),  # René Descartes → La révolution scientifique
    (9414, 5906, 'lie'),  # Galilée découvre les lunes de Jupiter → Procès de Galilée
    (9414, 4007, 'lie'),  # Galilée découvre les lunes de Jupiter → La lunette astronomique
    (6439, 8619, 'lie'),  # Catherine II → Denis Diderot
    (6310, 6311, 'rival'),  # Maximilien de Robespierre → Georges Danton
    (6310, 15505, 'lie'),  # Maximilien de Robespierre → Saint-Just
    (19405, 19406, 'influence'),  # La machine de Newcomen → La machine à vapeur de Watt
    (299, 298, 'lie'),  # Ludwig van Beethoven → Wolfgang Amadeus Mozart
    (297, 299, 'maitre'),  # Joseph Haydn → Ludwig van Beethoven
    (9807, 11606, 'lie'),  # Prise de la Bastille → Fête de la Fédération
    (9807, 9806, 'episode'),  # Prise de la Bastille → La Révolution française
    (303, 8525, 'lie'),  # Frédéric Chopin → George Sand
    (303, 305, 'lie'),  # Frédéric Chopin → Franz Liszt
    (306, 10711, 'cree'),  # Richard Wagner → Premier festival de Bayreuth
    (306, 16016, 'lie'),  # Richard Wagner → Louis II de Bavière
    (306, 305, 'lie'),  # Richard Wagner → Franz Liszt
    (6445, 10036, 'lie'),  # Victoria → Empire britannique
    (6318, 1554, 'lie'),  # Georges Clemenceau → Affaire Dreyfus
    (6318, 3083, 'lie'),  # Georges Clemenceau → Traité de Versailles
    (6318, 165, 'lie'),  # Georges Clemenceau → Claude Monet
    (169, 168, 'lie'),  # Vincent van Gogh → Paul Gauguin
    (9717, 9720, 'lie'),  # Le voyage du Beagle → L'Origine des espèces
    (9719, 9720, 'lie'),  # Darwin et Wallace à la Société linnéenne → L'Origine des espèces
    (19015, 9720, 'influence'),  # Principes de géologie de Lyell → L'Origine des espèces
    (174, 175, 'rival'),  # Henri Matisse → Pablo Picasso
    (174, 14004, 'lie'),  # Henri Matisse → La « cage aux fauves » du Salon d'automne
    (6321, 6325, 'lie'),  # Lénine → Joseph Staline
    (6321, 15511, 'lie'),  # Lénine → Léon Trotski
    (6321, 3019, 'lie'),  # Lénine → Guerre civile russe
    (6321, 10217, 'lie'),  # Lénine → Traité de Brest-Litovsk
    (6323, 3088, 'lie'),  # Winston Churchill → Bataille d'Angleterre
    (6323, 14702, 'lie'),  # Winston Churchill → Conférence de Yalta
    (6323, 14701, 'lie'),  # Winston Churchill → Conférence de Téhéran
    (6323, 3086, 'lie'),  # Winston Churchill → Évacuation de Dunkerque
    (4018, 19416, 'lie'),  # L'ampoule électrique → Exposition internationale d'électricité
    (4018, 1410, 'lie'),  # L'ampoule électrique → General Electric
    (6131, 10423, 'lie'),  # Franklin D. Roosevelt → Eleanor Roosevelt
    (6131, 6125, 'lie'),  # Franklin D. Roosevelt → Theodore Roosevelt
    (6131, 14702, 'lie'),  # Franklin D. Roosevelt → Conférence de Yalta
    (6131, 3091, 'lie'),  # Franklin D. Roosevelt → Attaque de Pearl Harbor
    (6327, 6330, 'lie'),  # Benito Mussolini → Adolf Hitler
    (6327, 3020, 'lie'),  # Benito Mussolini → Guerre d'Espagne
    (2, 3, 'lie'),  # Brevet de Carl Benz → Premier long trajet en voiture : Bertha Benz
    (4518, 2, 'rival'),  # Gottlieb Daimler → Brevet de Carl Benz
    (14403, 5104, 'cree'),  # Charlie Chaplin → Les Lumières de la ville
    (14403, 5106, 'cree'),  # Charlie Chaplin → Les Temps modernes
    (1554, 8534, 'lie'),  # Affaire Dreyfus → Émile Zola
    (1554, 5917, 'lie'),  # Affaire Dreyfus → Procès de Zola
    (19929, 4629, 'influence'),  # Les quanta de Planck → Niels Bohr
    (19929, 19933, 'influence'),  # Les quanta de Planck → L'atome de Bohr
    (19930, 19934, 'lie'),  # L'année miraculeuse d'Einstein → La relativité générale
    (19925, 19930, 'lie'),  # L'expérience de Michelson et Morley → L'année miraculeuse d'Einstein
    (9, 28, 'lie'),  # Ford T → La Coccinelle dépasse la Ford T
    (6139, 6343, 'lie'),  # Ronald Reagan → Mikhaïl Gorbatchev
    (6139, 14706, 'lie'),  # Ronald Reagan → Sommet de Reykjavik
    (6139, 16316, 'lie'),  # Ronald Reagan → Sommet de Genève Reagan-Gorbatchev
    (1207, 5133, 'lie'),  # Naufrage du Titanic → Titanic
    (1206, 1207, 'lie'),  # Olympic → Naufrage du Titanic
    (19934, 9432, 'lie'),  # La relativité générale → L'éclipse d'Eddington
    (19934, 9448, 'lie'),  # La relativité générale → Premières ondes gravitationnelles
    (19934, 9449, 'lie'),  # La relativité générale → Première image d'un trou noir
    (9815, 9816, 'lie'),  # Révolution russe de février → Révolution d'Octobre
    (6448, 9815, 'lie'),  # Nicolas II → Révolution russe de février
    (15511, 9816, 'lie'),  # Léon Trotski → Révolution d'Octobre
    (1519, 12617, 'lie'),  # Grippe espagnole → Guillaume Apollinaire
    (1519, 15127, 'lie'),  # Grippe espagnole → Egon Schiele
    (6339, 3030, 'lie'),  # Margaret Thatcher → Guerre des Malouines
    (6339, 6139, 'lie'),  # Margaret Thatcher → Ronald Reagan
    (6341, 3097, 'lie'),  # Simone Veil → Libération d'Auschwitz
    (6341, 6020, 'lie'),  # Simone Veil → Valéry Giscard d'Estaing
    (4536, 5749, 'lie'),  # Sergueï Korolev → Youri Gagarine
    (4536, 8707, 'cree'),  # Sergueï Korolev → Vostok 1 : Gagarine en orbite
    (5750, 8707, 'lie'),  # Valentina Terechkova → Vostok 1 : Gagarine en orbite
    (10533, 3020, 'lie'),  # Guernica → Guerre d'Espagne
    (5626, 3020, 'lie'),  # Gerda Taro → Guerre d'Espagne
    (3085, 10220, 'lie'),  # Invasion de la Pologne → Pacte germano-soviétique
    (3085, 6330, 'lie'),  # Invasion de la Pologne → Adolf Hitler
    (6018, 3087, 'cree'),  # Charles de Gaulle → Appel du 18 Juin
    (10429, 6018, 'lie'),  # Geneviève de Gaulle-Anthonioz → Charles de Gaulle
    (3097, 14924, 'lie'),  # Libération d'Auschwitz → Primo Levi
    (3100, 3099, 'lie'),  # Capitulation du Japon → Bombardements atomiques de Hiroshima et Nagasaki
    (3100, 6449, 'lie'),  # Capitulation du Japon → Hirohito
    (8711, 8713, 'lie'),  # Incendie d'Apollo 1 → Apollo 11 : premiers pas sur la Lune
    (8712, 8713, 'lie'),  # Apollo 8 fait le tour de la Lune → Apollo 11 : premiers pas sur la Lune
    (8713, 8714, 'lie'),  # Apollo 11 : premiers pas sur la Lune → Apollo 13
    (4541, 8713, 'lie'),  # Wernher von Braun → Apollo 11 : premiers pas sur la Lune
    (8708, 8713, 'lie'),  # Discours de Kennedy sur la Lune → Apollo 11 : premiers pas sur la Lune
    (8713, 4831, 'lie'),  # Apollo 11 : premiers pas sur la Lune → La Speedmaster sur la Lune
    (6025, 6220, 'lie'),  # Emmanuel Macron → Édouard Philippe
    (6025, 1588, 'lie'),  # Emmanuel Macron → Gilets jaunes
    (3108, 3109, 'lie'),  # Siège de Sarajevo → Massacre de Srebrenica
    (10231, 3109, 'lie'),  # Accords de Dayton → Massacre de Srebrenica
    (6327, 11310, 'lie'),  # Benito Mussolini → Hailé Sélassié
    (6022, 12318, 'lie'),  # Jacques Chirac → Villepin à l'ONU contre la guerre en Irak
    (9815, 10033, 'fin'),  # Révolution russe de février → Empire russe
    (150, 175, 'influence'),  # Diego Velázquez → Pablo Picasso
    # Lot 3 (5 décembre 2026) : noms courts (candidats_liens.py --courts). La fiche liée cite la personne par son seul nom ;
    # chaque cas relu (homonymes et marques écartés dans liens_refuses.py).
    (439, 502, 'lie'),  # Emil Zátopek → Jeux d'été d'Helsinki 1952
    (5709, 549, 'lie'),  # Christophe Colomb → Exposition colombienne de Chicago 1893
    (175, 557, 'lie'),  # Pablo Picasso → Exposition internationale de Paris 1937
    (579, 592, 'cree'),  # Walt Disney → Blanche-Neige et les Sept Nains
    (579, 593, 'cree'),  # Walt Disney → Pinocchio (Disney)
    (579, 595, 'cree'),  # Walt Disney → Bambi
    (579, 596, 'cree'),  # Walt Disney → Cendrillon (Disney)
    (579, 597, 'cree'),  # Walt Disney → Peter Pan (Disney)
    (579, 598, 'cree'),  # Walt Disney → La Belle et le Clochard
    (579, 599, 'cree'),  # Walt Disney → Ouverture de Disneyland
    (579, 600, 'cree'),  # Walt Disney → La Belle au bois dormant (Disney)
    (579, 601, 'cree'),  # Walt Disney → Les 101 Dalmatiens
    (579, 1352, 'lie'),  # Walt Disney → Le Journal de Mickey
    (9108, 600, 'influence'),  # Charles Perrault → La Belle au bois dormant (Disney)
    (585, 617, 'cree'),  # Hayao Miyazaki → Princesse Mononoké
    (585, 619, 'cree'),  # Hayao Miyazaki → Le Voyage de Chihiro
    (585, 1270, 'cree'),  # Hayao Miyazaki → Nausicaä de la vallée du vent
    (585, 1275, 'cree'),  # Hayao Miyazaki → Kiki la petite sorcière
    (585, 1283, 'cree'),  # Hayao Miyazaki → Le Château ambulant
    (585, 1286, 'cree'),  # Hayao Miyazaki → Le vent se lève
    (585, 1291, 'cree'),  # Hayao Miyazaki → Le Garçon et le Héron
    (585, 1263, 'lie'),  # Hayao Miyazaki → Heidi
    (584, 1263, 'cree'),  # Isao Takahata → Heidi
    (583, 1260, 'cree'),  # Osamu Tezuka → Astro, le petit robot (série)
    (5810, 1007, 'lie'),  # Jean Mermoz → Lignes Latécoère, futur Aéropostale
    (5809, 1007, 'lie'),  # Antoine de Saint-Exupéry → Lignes Latécoère, futur Aéropostale
    (5809, 1113, 'lie'),  # Antoine de Saint-Exupéry → Lockheed P-38 Lightning
    (5809, 11117, 'cree'),  # Antoine de Saint-Exupéry → Le Petit Prince
    (6120, 706, 'lie'),  # James A. Garfield → Assassinat de James Garfield
    (6325, 717, 'lie'),  # Joseph Staline → Assassinat de Léon Trotski
    (6306, 1397, 'lie'),  # Jean-Baptiste Colbert → Saint-Gobain
    (4514, 1399, 'cree'),  # Werner von Siemens → Siemens
    (4038, 1410, 'cree'),  # Thomas Edison → General Electric
    (5221, 1510, 'cree'),  # Ignace Semmelweis → Semmelweis et le lavage des mains
    (7039, 1514, 'cree'),  # Robert Koch → Koch découvre le bacille de la tuberculose
    (5241, 1523, 'cree'),  # Jonas Salk → Vaccin Salk contre la polio
    (6305, 1542, 'lie'),  # Cardinal Mazarin → La Fronde
    (6325, 1562, 'lie'),  # Joseph Staline → Blocus de Berlin
    (15529, 1577, 'lie'),  # Boris Eltsine → Putsch de Moscou
    (6343, 1578, 'lie'),  # Mikhaïl Gorbatchev → Fin de l'URSS
    (4338, 4304, 'lie'),  # Charles Babbage → Le premier programme, par Ada Lovelace
    (15622, 4739, 'lie'),  # Le 14e dalaï-lama → Exil du dalaï-lama en Inde
    (14202, 5001, 'cree'),  # Louis Lumière → Première séance publique du Cinématographe
    (14209, 5114, 'cree'),  # Alfred Hitchcock → Sueurs froides
    (14209, 5117, 'cree'),  # Alfred Hitchcock → Psychose
    (4639, 5140, 'lie'),  # Robert Oppenheimer → Oppenheimer
    (145, 5414, 'influence'),  # Le Caravage → Le caravagisme
    (15111, 5420, 'courant'),  # Camille Corot → L'école de Barbizon
    (15112, 5420, 'courant'),  # Jean-François Millet → L'école de Barbizon
    (15117, 5424, 'courant'),  # Georges Seurat → Le néo-impressionnisme
    (15117, 10524, 'cree'),  # Georges Seurat → Un dimanche après-midi à l'île de la Grande Jatte
    (15124, 5427, 'courant'),  # Amedeo Modigliani → L'École de Paris
    (15127, 5429, 'courant'),  # Egon Schiele → L'expressionnisme
    (15122, 5430, 'courant'),  # Georges Braque → Le cubisme
    (15119, 5433, 'courant'),  # Kasimir Malevitch → Le suprématisme
    (15119, 10530, 'cree'),  # Kasimir Malevitch → Carré noir
    (15118, 5435, 'courant'),  # Piet Mondrian → De Stijl
    (15130, 5437, 'courant'),  # Mark Rothko → L'expressionnisme abstrait
    (15132, 5440, 'courant'),  # Jean-Michel Basquiat → Le street art
    (6341, 5930, 'lie'),  # Simone Veil → Procès de Bobigny
    (450, 8012, 'lie'),  # Michel Platini → La France championne d'Europe
    (455, 8014, 'lie'),  # Diego Maradona → La main de Dieu
    (464, 8019, 'lie'),  # Zinédine Zidane → La France championne du monde
    (464, 8020, 'lie'),  # Zinédine Zidane → Le coup de tête de Zidane
    (481, 8023, 'lie'),  # Kylian Mbappé → La finale de 2022
    (475, 8023, 'lie'),  # Lionel Messi → La finale de 2022
    (440, 8108, 'lie'),  # Jacques Anquetil → Anquetil et Poulidor au puy de Dôme
    (15414, 8108, 'rival'),  # Raymond Poulidor → Anquetil et Poulidor au puy de Dôme
    (444, 8110, 'lie'),  # Eddy Merckx → Record de l'heure de Merckx
    (473, 8216, 'lie'),  # Rafael Nadal → Quatorzième Roland-Garros de Nadal
    (15403, 8312, 'lie'),  # Juan Manuel Fangio → Cinquième titre de Fangio
    (449, 8315, 'lie'),  # Alain Prost → Accrochage Prost-Senna à Suzuka
    (6134, 8708, 'cree'),  # John F. Kennedy → Discours de Kennedy sur la Lune
    (9618, 9620, 'courant'),  # Diego Rivera → Le muralisme mexicain
    (11511, 9813, 'lie'),  # Emiliano Zapata → La révolution mexicaine
    (15204, 10704, 'cree'),  # Gioachino Rossini → Le Barbier de Séville
    (12622, 10805, 'cree'),  # Jacques Prévert → Les Feuilles mortes
    (1314, 11121, 'cree'),  # Jean-Jacques Sempé → Le Petit Nicolas
    (14912, 11231, 'cree'),  # Louis-Ferdinand Céline → Voyage au bout de la nuit
    (6322, 11614, 'lie'),  # Léon Blum → Le Front populaire
    (6018, 11618, 'cree'),  # Charles de Gaulle → La Ve République
    (6018, 11619, 'lie'),  # Charles de Gaulle → Élection du président au suffrage universel
    (14902, 12115, 'cree'),  # Anton Tchekhov → La Mouette
    (14902, 12117, 'cree'),  # Anton Tchekhov → La Cerisaie
    (6338, 12208, 'lie'),  # Nelson Mandela → Mandela et les Springboks
    (14921, 12314, 'lie'),  # André Malraux → Malraux accueille Jean Moulin au Panthéon
    (14921, 20134, 'cree'),  # André Malraux → Loi Malraux
    (6021, 12914, 'lie'),  # François Mitterrand → Lutte du Larzac
    (6212, 12919, 'lie'),  # Alain Juppé → Grèves de 1995
    (6306, 13301, 'cree'),  # Jean-Baptiste Colbert → Création du prix de Rome
    (6306, 9416, 'lie'),  # Jean-Baptiste Colbert → Fondation de l'Observatoire de Paris
    (6306, 20212, 'lie'),  # Jean-Baptiste Colbert → Le savon de Marseille
    (6306, 20604, 'cree'),  # Jean-Baptiste Colbert → La manufacture des Gobelins
    (165, 14002, 'lie'),  # Claude Monet → Première exposition impressionniste
    (178, 14007, 'lie'),  # Salvador Dalí → Exposition internationale du surréalisme
    (152, 14013, 'lie'),  # Johannes Vermeer → Rétrospective Vermeer à Amsterdam
    (104, 14110, 'lie'),  # Eugène Viollet-le-Duc → Restauration de la cité de Carcassonne
    (104, 14111, 'lie'),  # Eugène Viollet-le-Duc → Château de Pierrefonds
    (6325, 14701, 'lie'),  # Joseph Staline → Conférence de Téhéran
    (6323, 14703, 'lie'),  # Winston Churchill → Conférence de Potsdam
    (6325, 14703, 'lie'),  # Joseph Staline → Conférence de Potsdam
    (6343, 14706, 'lie'),  # Mikhaïl Gorbatchev → Sommet de Reykjavik
    (6343, 14707, 'lie'),  # Mikhaïl Gorbatchev → Sommet de Malte
    (6325, 15908, 'lie'),  # Joseph Staline → Holodomor
    (459, 16124, 'lie'),  # Michael Jordan → La Dream Team
    (6337, 16307, 'lie'),  # Gamal Abdel Nasser → Révolution égyptienne de 1952
    (6323, 16311, 'lie'),  # Winston Churchill → Conférence de Casablanca
    (6325, 16323, 'lie'),  # Joseph Staline → Déportation des Tatars de Crimée
    (6340, 16326, 'lie'),  # Fidel Castro → L'exode de Mariel
    (6330, 3020, 'lie'),  # Adolf Hitler → Guerre d'Espagne
    (6116, 3076, 'lie'),  # Abraham Lincoln → Bataille de Gettysburg
    (6330, 3088, 'lie'),  # Adolf Hitler → Bataille d'Angleterre
    (4337, 9323, 'cree'),  # Blaise Pascal → Naissance du calcul des probabilités
    (4337, 19905, 'lie'),  # Blaise Pascal → L'expérience du puy de Dôme
    (4341, 9341, 'cree'),  # John von Neumann → Théorie des jeux
    (5728, 19213, 'lie'),  # Jules Dumont d'Urville → Catastrophe de Meudon
    (6323, 19423, 'lie'),  # Winston Churchill → La Royal Navy passe au pétrole
    (6204, 19433, 'cree'),  # Pierre Messmer → Plan Messmer
    (6325, 19631, 'lie'),  # Joseph Staline → La collectivisation soviétique
    (6201, 20135, 'cree'),  # Michel Debré → Loi Debré sur les bidonvilles
    (93, 20209, 'bati'),  # Mimar Sinan → Le hammam de Çemberlitaş
    (8618, 20516, 'cree'),  # Jean-Jacques Rousseau → L'Émile de Rousseau
    (6314, 20613, 'cree'),  # Otto von Bismarck → L'assurance maladie de Bismarck
    (6318, 20619, 'cree'),  # Georges Clemenceau → Le ministère du Travail
    (8510, 20814, 'lie'),  # Michel de Montaigne → La chatte de Montaigne
    (9108, 20815, 'cree'),  # Charles Perrault → Le Chat botté
    (7033, 20825, 'cree'),  # Charles Darwin → Darwin et les animaux domestiques
    (6136, 20839, 'lie'),  # Richard Nixon → Le discours Checkers
    (157, 20913, 'lie'),  # Élisabeth Vigée Le Brun → La chemise à la reine
    (7102, 20915, 'lie'),  # Charles Frederick Worth → Les premiers mannequins vivants
    (7102, 20916, 'lie'),  # Charles Frederick Worth → La Chambre syndicale de la couture
    (7109, 20919, 'cree'),  # Coco Chanel → La petite robe noire
    (7109, 20921, 'cree'),  # Coco Chanel → Le tailleur Chanel
    (4038, 21312, 'rival'),  # Thomas Edison → Le gramophone
    (4516, 548, 'lie'),  # Gustave Eiffel → Exposition universelle de Paris 1889
    (175, 3084, 'lie'),  # Pablo Picasso → Bombardement de Guernica
    # Lot 4 (5 décembre 2026) : événements dans leur période (régimes, révolutions, guerres, empires),
    # proposés par la date et le pays, relus un par un. Les simples coïncidences de date sont écartées.
    (695, 3009, 'episode'),  # Assassinat d'Henri de Guise → Guerres de Religion en France
    (696, 3009, 'episode'),  # Assassinat d'Henri III → Guerres de Religion en France
    (701, 9806, 'episode'),  # Assassinat de Marat → La Révolution française
    (703, 11609, 'episode'),  # Assassinat du duc de Berry → La Restauration
    (707, 11612, 'episode'),  # Assassinat de Sadi Carnot → La IIIe République
    (712, 11612, 'episode'),  # Assassinat de Jean Jaurès → La IIIe République
    (715, 11612, 'episode'),  # Assassinat de Paul Doumer → La IIIe République
    (718, 11615, 'lie'),  # Assassinat de l'amiral Darlan → Le régime de Vichy
    (1545, 9806, 'episode'),  # Fuite à Varennes → La Révolution française
    (1547, 11609, 'episode'),  # Les Cent-Jours → La Restauration
    (1547, 10034, 'episode'),  # Les Cent-Jours → Premier Empire
    (1548, 11609, 'fin'),  # Les Trois Glorieuses → La Restauration
    (1548, 11610, 'lie'),  # Les Trois Glorieuses → La monarchie de Juillet
    (1549, 11611, 'fin'),  # Coup d'État du 2 décembre 1851 → La IIe République
    (1549, 10035, 'lie'),  # Coup d'État du 2 décembre 1851 → Second Empire
    (1550, 11612, 'episode'),  # Commune de Paris → La IIIe République
    (1551, 11612, 'episode'),  # Crise du 16 mai 1877 → La IIIe République
    (1552, 11612, 'episode'),  # Crise boulangiste → La IIIe République
    (1553, 11612, 'episode'),  # Scandale de Panama → La IIIe République
    (1560, 11612, 'episode'),  # Crise du 6 février 1934 → La IIIe République
    (1565, 11617, 'fin'),  # Crise de mai 1958 → La IVe République
    (1577, 3023, 'episode'),  # Putsch de Moscou → Guerre froide
    (5907, 9803, 'episode'),  # Procès de Charles Ier → La révolution anglaise
    (5912, 9806, 'episode'),  # Procès de Louis XVI → La Révolution française
    (5913, 9809, 'episode'),  # Procès de Marie-Antoinette → La Terreur
    (5927, 3023, 'episode'),  # Affaire Rosenberg → Guerre froide
    (8805, 9806, 'episode'),  # Abolition des privilèges → La Révolution française
    (8807, 9806, 'episode'),  # Déclaration des droits de la femme → La Révolution française
    (8808, 9806, 'episode'),  # Première abolition de l'esclavage en France → La Révolution française
    (8810, 11611, 'episode'),  # Suffrage universel masculin en France → La IIe République
    (8811, 11611, 'episode'),  # Abolition définitive de l'esclavage en France → La IIe République
    (8814, 11612, 'episode'),  # École gratuite, obligatoire et laïque → La IIIe République
    (10214, 11612, 'episode'),  # Traité de Francfort → La IIIe République
    (10216, 11612, 'episode'),  # Entente cordiale → La IIIe République
    (10226, 3023, 'episode'),  # Traité de non-prolifération nucléaire → Guerre froide
    (11605, 9806, 'episode'),  # Serment du Jeu de paume → La Révolution française
    (11606, 9806, 'episode'),  # Fête de la Fédération → La Révolution française
    (11608, 10034, 'episode'),  # Sacre de Napoléon → Premier Empire
    (6441, 10034, 'cree'),  # Napoléon Ier → Premier Empire
    (6441, 11608, 'lie'),  # Napoléon Ier → Sacre de Napoléon
    (3014, 10034, 'lie'),  # Guerres napoléoniennes → Premier Empire
    (3077, 10035, 'fin'),  # Bataille de Sedan → Second Empire
    (3077, 11612, 'lie'),  # Bataille de Sedan → La IIIe République
    (9812, 11610, 'fin'),  # Révolution de février 1848 et Printemps des peuples → La monarchie de Juillet
    (11613, 11612, 'episode'),  # Loi sur les syndicats → La IIIe République
    (12304, 11611, 'episode'),  # Victor Hugo contre la misère → La IIe République
    (12313, 3023, 'episode'),  # « Ich bin ein Berliner » → Guerre froide
    (12316, 3023, 'episode'),  # « Abattez ce mur ! » → Guerre froide
    (12902, 9805, 'episode'),  # Révolte des luddites → La révolution industrielle
    (12903, 9805, 'episode'),  # Massacre de Peterloo → La révolution industrielle
    (12905, 9805, 'episode'),  # La Charte du peuple → La révolution industrielle
    (12904, 11610, 'episode'),  # Révolte des canuts → La monarchie de Juillet
    (13908, 3020, 'episode'),  # La Retirada → Guerre d'Espagne
    (13911, 3025, 'lie'),  # Rapatriement des pieds-noirs → Guerre d'Algérie
    (13913, 3035, 'lie'),  # Crise des réfugiés en Europe → Guerre civile syrienne
    (16313, 3022, 'fin'),  # Conférence de Genève sur l'Indochine → Guerre d'Indochine
    (16316, 3023, 'episode'),  # Sommet de Genève Reagan-Gorbatchev → Guerre froide
    (16327, 3032, 'episode'),  # Exode des Albanais du Kosovo → Guerres de Yougoslavie
    (3096, 11615, 'fin'),  # Libération de Paris → Le régime de Vichy
    (6444, 11610, 'lie'),  # Louis-Philippe Ier → La monarchie de Juillet
    (1294, 11610, 'lie'),  # Honoré Daumier → La monarchie de Juillet
    (10202, 10019, 'fin'),  # Traité de Verdun → Empire carolingien
    (11602, 10019, 'episode'),  # Serments de Strasbourg → Empire carolingien
    (705, 10033, 'episode'),  # Assassinat d'Alexandre II de Russie → Empire russe
    (713, 10033, 'episode'),  # Assassinat de Raspoutine → Empire russe
    (5915, 10035, 'episode'),  # Procès des Fleurs du mal → Second Empire
    (14001, 10035, 'episode'),  # Salon des refusés → Second Empire
    (15803, 10035, 'episode'),  # La France prend la Nouvelle-Calédonie → Second Empire
    (708, 10038, 'episode'),  # Assassinat d'Élisabeth d’Autriche (Sissi) → Autriche-Hongrie
    (6001, 10035, 'cree'),  # Louis-Napoléon Bonaparte → Second Empire
    # Lot 5 (5 décembre 2026) : maîtres, élèves, influences et rivaux. Liens absents des textes des fiches :
    # chacun s'appuie sur un fait connu, noté en commentaire (sources : articles Wikipédia des deux personnes).
    (15101, 133, 'maitre'),  # Cimabue → Giotto : Giotto, élève de Cimabue selon Vasari
    (12006, 138, 'maitre'),  # Andrea del Verrocchio → Léonard de Vinci : Léonard entre dans l'atelier de Verrocchio vers 1469
    (138, 140, 'rival'),  # Léonard de Vinci → Michel-Ange : les deux fresques rivales du Palazzo Vecchio (1504)
    (138, 141, 'influence'),  # Léonard de Vinci → Raphaël : Raphaël reprend à Florence la manière de Léonard
    (145, 148, 'influence'),  # Le Caravage → Georges de La Tour : La Tour, peintre caravagesque
    (145, 147, 'influence'),  # Le Caravage → Artemisia Gentileschi : Artemisia, fille d'un ami du Caravage, peint dans sa manière
    (156, 159, 'maitre'),  # Jacques-Louis David → Jean-Auguste-Dominique Ingres : Ingres entre dans l'atelier de David en 1797
    (159, 160, 'rival'),  # Jean-Auguste-Dominique Ingres → Eugène Delacroix : querelle de la ligne et de la couleur
    (158, 15110, 'rival'),  # William Turner → John Constable : les deux paysagistes anglais exposent face à face à la Royal Academy
    (162, 165, 'influence'),  # Édouard Manet → Claude Monet : Manet, modèle des futurs impressionnistes
    (15114, 164, 'maitre'),  # Camille Pissarro → Paul Cézanne : Cézanne peint auprès de Pissarro à Pontoise et Auvers
    (15114, 168, 'maitre'),  # Camille Pissarro → Paul Gauguin : Pissarro guide les débuts de Gauguin
    (163, 15116, 'influence'),  # Edgar Degas → Mary Cassatt : Degas invite Cassatt chez les impressionnistes en 1877
    (163, 172, 'influence'),  # Edgar Degas → Henri de Toulouse-Lautrec : Toulouse-Lautrec admire et suit Degas
    (164, 175, 'influence'),  # Paul Cézanne → Pablo Picasso : Cézanne, source du cubisme
    (164, 15122, 'influence'),  # Paul Cézanne → Georges Braque : les paysages de l'Estaque de Braque d'après Cézanne
    (164, 174, 'influence'),  # Paul Cézanne → Henri Matisse : Matisse achète et garde les Trois Baigneuses de Cézanne
    (15113, 174, 'maitre'),  # Gustave Moreau → Henri Matisse : Matisse élève de Gustave Moreau aux Beaux-Arts
    (175, 15122, 'lie'),  # Pablo Picasso → Georges Braque : inventeurs du cubisme, côte à côte de 1908 à 1914
    (170, 15127, 'influence'),  # Gustav Klimt → Egon Schiele : Klimt soutient et guide le jeune Schiele
    (173, 15120, 'lie'),  # Wassily Kandinsky → Paul Klee : professeurs ensemble au Bauhaus
    (182, 15132, 'lie'),  # Andy Warhol → Jean-Michel Basquiat : tableaux peints à quatre mains (1984-1985)
    (9618, 179, 'lie'),  # Diego Rivera → Frida Kahlo : mariés en 1929
    (12014, 12017, 'maitre'),  # Auguste Rodin → Camille Claudel : Camille Claudel élève puis collaboratrice de Rodin
    (12014, 12015, 'maitre'),  # Auguste Rodin → Antoine Bourdelle : Bourdelle praticien de Rodin pendant quinze ans
    (12015, 12023, 'maitre'),  # Antoine Bourdelle → Alberto Giacometti : Giacometti élève de Bourdelle à la Grande Chaumière
    (12004, 90, 'rival'),  # Lorenzo Ghiberti → Filippo Brunelleschi : concours des portes du baptistère de Florence (1401)
    (95, 100, 'maitre'),  # François Mansart → Jules Hardouin-Mansart : Hardouin-Mansart, petit-neveu et élève de François Mansart
    (96, 97, 'rival'),  # Gian Lorenzo Bernini (le Bernin) → Francesco Borromini : les deux maîtres du baroque romain
    (112, 116, 'maitre'),  # Auguste Perret → Le Corbusier : Le Corbusier travaille chez Perret en 1908-1909
    (116, 119, 'influence'),  # Le Corbusier → Oscar Niemeyer : Niemeyer travaille avec Le Corbusier à Rio (1936)
    (113, 114, 'lie'),  # Walter Gropius → Ludwig Mies van der Rohe : directeurs successifs du Bauhaus
    (108, 111, 'maitre'),  # Louis Sullivan → Frank Lloyd Wright : Wright, dessinateur chez Sullivan à Chicago
    (125, 127, 'lie'),  # Richard Rogers → Renzo Piano : architectes associés du Centre Pompidou
    (125, 126, 'lie'),  # Richard Rogers → Norman Foster : associés dans l'agence Team 4
    (129, 132, 'maitre'),  # Rem Koolhaas → Zaha Hadid : Zaha Hadid élève de Koolhaas, puis associée à OMA
    (297, 298, 'influence'),  # Joseph Haydn → Wolfgang Amadeus Mozart : quatuors dédiés par Mozart à Haydn
    (299, 300, 'influence'),  # Ludwig van Beethoven → Franz Schubert : Schubert porte une torche aux obsèques de Beethoven
    (299, 311, 'influence'),  # Ludwig van Beethoven → Johannes Brahms : la Première de Brahms, « dixième de Beethoven »
    (304, 311, 'influence'),  # Robert Schumann → Johannes Brahms : Schumann annonce Brahms dans l'article « Voies nouvelles » (1853)
    (293, 302, 'influence'),  # Jean-Sébastien Bach → Felix Mendelssohn : Mendelssohn fait rejouer la Passion selon saint Matthieu (1829)
    (287, 288, 'rival'),  # Jean-Baptiste Lully → Marc-Antoine Charpentier : monopole de Lully sur l'opéra
    (15212, 324, 'maitre'),  # Nikolaï Rimski-Korsakov → Igor Stravinsky : Stravinsky élève de Rimski-Korsakov
    (15207, 15210, 'influence'),  # Mikhaïl Glinka → Modeste Moussorgski : Glinka, modèle du Groupe des Cinq
    (317, 323, 'maitre'),  # Gabriel Fauré → Maurice Ravel : Ravel élève de Fauré au Conservatoire
    (320, 321, 'lie'),  # Claude Debussy → Erik Satie : amis depuis 1891
    (321, 327, 'influence'),  # Erik Satie → Francis Poulenc : Satie, parrain du Groupe des Six
    (319, 15217, 'influence'),  # Gustav Mahler → Arnold Schoenberg : Mahler soutient Schoenberg à Vienne
    (329, 331, 'maitre'),  # Olivier Messiaen → Pierre Boulez : Boulez élève de Messiaen au Conservatoire
    (329, 15226, 'maitre'),  # Olivier Messiaen → Iannis Xenakis : Xenakis suit la classe de Messiaen
    (14806, 15222, 'maitre'),  # Nadia Boulanger → Aaron Copland : Copland élève de Nadia Boulanger à Fontainebleau
    (317, 14806, 'maitre'),  # Gabriel Fauré → Nadia Boulanger : Nadia Boulanger élève de Fauré
    (308, 313, 'influence'),  # Charles Gounod → Georges Bizet : Bizet admire Gounod, dont il transcrit la musique
    (312, 317, 'maitre'),  # Camille Saint-Saëns → Gabriel Fauré : Fauré élève de Saint-Saëns à l'école Niedermeyer
    (311, 315, 'influence'),  # Johannes Brahms → Antonín Dvořák : Brahms fait éditer Dvořák chez Simrock
    (307, 318, 'influence'),  # Giuseppe Verdi → Giacomo Puccini : Puccini se tourne vers l'opéra après avoir vu Aida, selon la tradition
    (293, 15202, 'lie'),  # Jean-Sébastien Bach → Georg Philipp Telemann : Telemann parrain de Carl Philipp Emanuel Bach
    (314, 322, 'influence'),  # Piotr Ilitch Tchaïkovski → Sergueï Rachmaninov : Tchaïkovski encourage le jeune Rachmaninov
    (15222, 330, 'influence'),  # Aaron Copland → Leonard Bernstein : Copland soutient les débuts de Bernstein
    (9202, 8605, 'influence'),  # Démocrite → Épicure : l'atomisme d'Épicure vient de Démocrite
    (8608, 8609, 'influence'),  # Averroès → Thomas d'Aquin : Thomas d'Aquin lit Aristote à travers Averroès
    (8617, 8620, 'influence'),  # David Hume → Emmanuel Kant : Hume « réveille » Kant de son sommeil dogmatique
    (8622, 8628, 'influence'),  # Georg Wilhelm Friedrich Hegel → Karl Marx : Marx, d'abord jeune hégélien
    (8623, 8629, 'influence'),  # Arthur Schopenhauer → Friedrich Nietzsche : Nietzsche découvre Schopenhauer en 1865
    (8632, 8633, 'influence'),  # Martin Heidegger → Jean-Paul Sartre : L'Être et le Néant répond à Être et Temps
    (8632, 8634, 'maitre'),  # Martin Heidegger → Hannah Arendt : Arendt étudiante de Heidegger à Marbourg
    (8633, 8635, 'lie'),  # Jean-Paul Sartre → Simone de Beauvoir : compagnons de vie et de pensée
    (8614, 8616, 'influence'),  # John Locke → Voltaire : Voltaire fait connaître Locke en France (Lettres philosophiques)
    (8615, 8625, 'influence'),  # Montesquieu → Alexis de Tocqueville : Tocqueville, lecteur de Montesquieu
    (8624, 8626, 'influence'),  # Auguste Comte → John Stuart Mill : Mill correspond avec Comte et le fait connaître en Angleterre
    (9237, 8631, 'maitre'),  # Bertrand Russell → Ludwig Wittgenstein : Wittgenstein élève de Russell à Cambridge
    (7019, 8613, 'influence'),  # René Descartes → Baruch Spinoza : Spinoza publie les Principes de la philosophie de Descartes
    (9216, 8612, 'lie'),  # Francis Bacon → Thomas Hobbes : Hobbes secrétaire de Francis Bacon
    (8611, 9215, 'lie'),  # Érasme → Thomas More : amis ; Érasme écrit l'Éloge de la folie chez More
    (8617, 9224, 'influence'),  # David Hume → Adam Smith : amis d'Édimbourg
    (4705, 9206, 'influence'),  # Confucius → Mencius : Mencius, continuateur de Confucius
    (9207, 8606, 'influence'),  # Zénon de Kition → Sénèque : Sénèque, philosophe stoïcien
    (9207, 8607, 'influence'),  # Zénon de Kition → Marc Aurèle : Marc Aurèle, empereur stoïcien
    (7004, 6403, 'maitre'),  # Aristote → Alexandre le Grand : Aristote précepteur d'Alexandre
    (8501, 8502, 'influence'),  # Homère → Virgile : l'Énéide imite l'Iliade et l'Odyssée
    (8502, 8506, 'influence'),  # Virgile → Dante : Virgile, guide de Dante dans l'Enfer
    (8506, 9103, 'influence'),  # Dante → Boccace : Boccace écrit une vie de Dante et commente la Comédie
    (12604, 9103, 'lie'),  # Pétrarque → Boccace : amis et correspondants
    (8528, 8535, 'maitre'),  # Gustave Flaubert → Guy de Maupassant : Flaubert relit et guide Maupassant
    (8534, 8535, 'lie'),  # Émile Zola → Guy de Maupassant : Les Soirées de Médan (1880)
    (8534, 164, 'lie'),  # Émile Zola → Paul Cézanne : amis d'enfance à Aix
    (8529, 8536, 'influence'),  # Charles Baudelaire → Arthur Rimbaud : Rimbaud : Baudelaire, « le premier voyant »
    (12614, 8536, 'lie'),  # Paul Verlaine → Arthur Rimbaud : compagnons de route et d'écriture (1871-1873)
    (8526, 8529, 'influence'),  # Edgar Allan Poe → Charles Baudelaire : Baudelaire traduit Poe
    (8529, 12613, 'influence'),  # Charles Baudelaire → Stéphane Mallarmé : Mallarmé, héritier de Baudelaire
    (9112, 8523, 'influence'),  # Chateaubriand → Victor Hugo : « Je veux être Chateaubriand ou rien »
    (8525, 8528, 'lie'),  # George Sand → Gustave Flaubert : amitié et correspondance
    (12617, 175, 'lie'),  # Guillaume Apollinaire → Pablo Picasso : amis du Bateau-Lavoir
    (8633, 8548, 'rival'),  # Jean-Paul Sartre → Albert Camus : rupture de 1952 après L'Homme révolté
    (8544, 14915, 'lie'),  # Ernest Hemingway → F. Scott Fitzgerald : amis à Paris dans les années 1920
    (14916, 8550, 'influence'),  # William Faulkner → Gabriel García Márquez : García Márquez se réclame de Faulkner
    (8542, 8550, 'influence'),  # Franz Kafka → Gabriel García Márquez : La Métamorphose décide García Márquez à écrire
    (8513, 8517, 'rival'),  # Pierre Corneille → Jean Racine : Bérénice et Tite et Bérénice joués la même saison (1670)
    (8515, 287, 'lie'),  # Molière → Jean-Baptiste Lully : comédies-ballets écrites ensemble
    (9101, 8514, 'influence'),  # Ésope → Jean de La Fontaine : fables reprises d'Ésope
    (14909, 15215, 'lie'),  # Stefan Zweig → Richard Strauss : livret de La Femme silencieuse (1935)
    (8623, 14906, 'influence'),  # Arthur Schopenhauer → Thomas Mann : Thomas Mann, lecteur de Schopenhauer
    (8522, 15210, 'influence'),  # Alexandre Pouchkine → Modeste Moussorgski : Boris Godounov d'après Pouchkine
    (8527, 9119, 'lie'),  # Charles Dickens → Hans Christian Andersen : Andersen reçu chez Dickens (1857)
    (12622, 14211, 'lie'),  # Jacques Prévert → Marcel Carné : scénariste de Carné (Les Enfants du paradis)
    (12621, 178, 'lie'),  # Federico García Lorca → Salvador Dalí : amis de la Résidence des étudiants de Madrid
    (195, 15330, 'lie'),  # Serge Gainsbourg → Jane Birkin : couple et duos des années 1970
    (186, 190, 'lie'),  # Édith Piaf → Yves Montand : Piaf lance Montand en 1944
    (186, 193, 'lie'),  # Édith Piaf → Charles Aznavour : Piaf prend Aznavour sous son aile
    (15332, 15333, 'lie'),  # France Gall → Michel Berger : couple et chansons écrites par Berger
    (242, 241, 'lie'),  # Charlie Parker → Dizzy Gillespie : créateurs du bebop
    (247, 248, 'lie'),  # Miles Davis → John Coltrane : Coltrane dans le quintette de Miles Davis
    (247, 253, 'lie'),  # Miles Davis → Herbie Hancock : Hancock dans le quintette de Miles Davis
    (242, 247, 'influence'),  # Charlie Parker → Miles Davis : Miles Davis débute dans le quintette de Parker
    (237, 238, 'lie'),  # Stéphane Grappelli → Django Reinhardt : Quintette du Hot Club de France
    (240, 248, 'lie'),  # Thelonious Monk → John Coltrane : Coltrane joue avec Monk en 1957
    (249, 264, 'influence'),  # Chuck Berry → The Beatles : les Beatles reprennent Chuck Berry
    (249, 265, 'influence'),  # Chuck Berry → The Rolling Stones : les Rolling Stones reprennent Chuck Berry
    (14204, 14208, 'influence'),  # D. W. Griffith → Sergueï Eisenstein : Eisenstein écrit sur Griffith, son modèle
    (14220, 14221, 'lie'),  # Jean-Luc Godard → François Truffaut : figures de la Nouvelle Vague
    (14209, 14221, 'influence'),  # Alfred Hitchcock → François Truffaut : livre d'entretiens Hitchcock/Truffaut (1966)
    (167, 14207, 'lie'),  # Pierre-Auguste Renoir → Jean Renoir : Jean Renoir, fils du peintre
    (14206, 14213, 'influence'),  # John Ford → Akira Kurosawa : Kurosawa admire John Ford
    (5601, 5602, 'lie'),  # Nicéphore Niépce → Louis Daguerre : associés à partir de 1829
    (5602, 5603, 'rival'),  # Louis Daguerre → William Henry Fox Talbot : deux inventions de la photographie (1839)
    (5604, 5602, 'rival'),  # Hippolyte Bayard → Louis Daguerre : Bayard éclipsé par Daguerre
    (5612, 5614, 'lie'),  # Alfred Stieglitz → Edward Steichen : galerie 291 et Photo-Secession
    (5612, 15126, 'lie'),  # Alfred Stieglitz → Georgia O'Keeffe : mariés en 1924
    (5616, 5624, 'lie'),  # Man Ray → Lee Miller : Lee Miller assistante et compagne de Man Ray
    (5625, 5629, 'lie'),  # Henri Cartier-Bresson → Robert Capa : fondateurs de Magnum (1947)
    (5629, 5626, 'lie'),  # Robert Capa → Gerda Taro : compagnons, photographes de la guerre d'Espagne
    (5608, 5609, 'lie'),  # Eadweard Muybridge → Étienne-Jules Marey : travaux parallèles sur le mouvement décomposé
    (5611, 5616, 'influence'),  # Eugène Atget → Man Ray : Man Ray fait connaître Atget aux surréalistes
    (5615, 5621, 'lie'),  # Edward Weston → Ansel Adams : Groupe f/64 (1932)
    (5618, 5625, 'influence'),  # André Kertész → Henri Cartier-Bresson : Cartier-Bresson : « nous lui devons tous quelque chose »
    (7016, 7017, 'maitre'),  # Tycho Brahe → Johannes Kepler : Kepler assistant de Tycho Brahe à Prague
    (7026, 7028, 'lie'),  # Antoine Lavoisier → Pierre-Simon de Laplace : expériences communes sur la chaleur (1783)
    (7031, 7027, 'rival'),  # Georges Cuvier → Jean-Baptiste de Lamarck : fixisme contre transformisme
    (7025, 7027, 'maitre'),  # Buffon → Jean-Baptiste de Lamarck : Lamarck protégé de Buffon
    (7032, 7033, 'influence'),  # Alexander von Humboldt → Charles Darwin : Darwin embarque le récit de voyage de Humboldt
    (7037, 7039, 'rival'),  # Louis Pasteur → Robert Koch : rivalité franco-allemande sur les microbes
    (5223, 7041, 'maitre'),  # Jean-Martin Charcot → Sigmund Freud : Freud stagiaire de Charcot à la Salpêtrière (1885)
    (4622, 4623, 'lie'),  # Pierre Curie → Marie Curie : mariés en 1895, Nobel 1903 ensemble
    (4618, 4623, 'lie'),  # Henri Becquerel → Marie Curie : Nobel de physique 1903 partagé
    (4623, 4633, 'lie'),  # Marie Curie → Irène Joliot-Curie : mère et fille, toutes deux Nobel
    (4633, 4634, 'lie'),  # Irène Joliot-Curie → Frédéric Joliot-Curie : mariés, Nobel de chimie 1935 ensemble
    (4624, 4629, 'maitre'),  # Ernest Rutherford → Niels Bohr : Bohr travaille chez Rutherford à Manchester (1912)
    (4629, 4637, 'maitre'),  # Niels Bohr → Werner Heisenberg : Heisenberg à l'institut de Bohr à Copenhague
    (4627, 4629, 'rival'),  # Albert Einstein → Niels Bohr : débats sur la physique quantique (congrès Solvay)
    (4632, 4627, 'lie'),  # Satyendranath Bose → Albert Einstein : statistique de Bose-Einstein (1924)
    (4610, 4615, 'influence'),  # Michael Faraday → James Clerk Maxwell : Maxwell met en équations les lignes de force de Faraday
    (4615, 4620, 'influence'),  # James Clerk Maxwell → Heinrich Hertz : Hertz prouve les ondes prédites par Maxwell
    (4612, 4614, 'lie'),  # James Prescott Joule → Lord Kelvin : effet Joule-Thomson
    (7023, 5211, 'influence'),  # Leonhard Euler → Joseph-Louis Lagrange : Euler soutient le jeune Lagrange
    (7030, 7029, 'lie'),  # Carl Friedrich Gauss → Sophie Germain : correspondance sous un nom d'homme
    (5206, 4337, 'lie'),  # Pierre de Fermat → Blaise Pascal : correspondance de 1654 sur les probabilités
    (4603, 7021, 'maitre'),  # Christian Huygens → Gottfried Wilhelm Leibniz : Leibniz apprend les mathématiques avec Huygens à Paris
    (4601, 4602, 'maitre'),  # Galilée → Evangelista Torricelli : Torricelli secrétaire de Galilée en 1641
    (5230, 4628, 'influence'),  # David Hilbert → Emmy Noether : Hilbert fait venir Emmy Noether à Göttingen
    (5242, 7046, 'lie'),  # Francis Crick → Rosalind Franklin : l'ADN : le cliché 51 de Franklin
    (5233, 7044, 'influence'),  # Henrietta Leavitt → Edwin Hubble : Hubble mesure les distances grâce à la loi de Leavitt
    (4508, 4512, 'lie'),  # Marc Isambard Brunel → Isambard Kingdom Brunel : père et fils, tunnel sous la Tamise
    (4513, 4519, 'lie'),  # John Augustus Roebling → Emily Roebling : Emily achève le pont de Brooklyn commencé par John Roebling
    (4537, 4540, 'rival'),  # Frank Whittle → Hans von Ohain : deux inventeurs du moteur à réaction
    (4536, 4541, 'rival'),  # Sergueï Korolev → Wernher von Braun : course à l'espace
    (4038, 4040, 'rival'),  # Thomas Edison → Nikola Tesla : guerre des courants
    (4603, 4028, 'maitre'),  # Christian Huygens → Denis Papin : Papin assistant de Huygens à Paris
    (7102, 7107, 'maitre'),  # Charles Frederick Worth → Paul Poiret : Poiret travaille chez Worth
    (7114, 7128, 'maitre'),  # Christian Dior → Yves Saint Laurent : Saint Laurent assistant puis successeur de Dior
    (7111, 7121, 'maitre'),  # Elsa Schiaparelli → Hubert de Givenchy : Givenchy travaille chez Schiaparelli (1947-1951)
    (7112, 7121, 'influence'),  # Cristóbal Balenciaga → Hubert de Givenchy : Givenchy, disciple de Balenciaga
    (7114, 7119, 'maitre'),  # Christian Dior → Pierre Cardin : Cardin premier tailleur chez Dior
    (7112, 7120, 'maitre'),  # Cristóbal Balenciaga → André Courrèges : Courrèges dix ans chez Balenciaga
    (7109, 7111, 'rival'),  # Coco Chanel → Elsa Schiaparelli : rivales de la mode parisienne des années 1930
    (7117, 7124, 'maitre'),  # Pierre Balmain → Karl Lagerfeld : Lagerfeld assistant de Balmain
    (7119, 7142, 'maitre'),  # Pierre Cardin → Jean Paul Gaultier : Gaultier débute chez Cardin
    (7142, 7143, 'maitre'),  # Jean Paul Gaultier → Martin Margiela : Margiela assistant de Gaultier
    (7124, 7128, 'rival'),  # Karl Lagerfeld → Yves Saint Laurent : rivaux de la mode parisienne
    (12506, 324, 'lie'),  # Vaslav Nijinski → Igor Stravinsky : Le Sacre du printemps (1913)
    (12507, 12510, 'maitre'),  # Martha Graham → Merce Cunningham : Cunningham danseur de Martha Graham
    (12510, 15223, 'lie'),  # Merce Cunningham → John Cage : compagnons de vie et de création
    (1303, 1302, 'lie'),  # Hergé → Edgar P. Jacobs : Jacobs collaborateur de Hergé sur Tintin
    (1305, 1310, 'maitre'),  # Jijé → André Franquin : Franquin élève de Jijé
    (1305, 1309, 'maitre'),  # Jijé → Morris : Morris élève de Jijé
    (14803, 318, 'lie'),  # Arturo Toscanini → Giacomo Puccini : Toscanini dirige la création de La Bohème et de Turandot
    (14804, 324, 'lie'),  # Pierre Monteux → Igor Stravinsky : Monteux dirige la création du Sacre du printemps
    (14805, 14807, 'rival'),  # Wilhelm Furtwängler → Herbert von Karajan : rivaux à la tête du Philharmonique de Berlin
    # Lot 6 (5 décembre 2026) : familles peu reliées (explorateurs, sport, religions, empires, histoire du monde, vie quotidienne).
    # Pas d'ajout aux fiches carrefour (Seconde Guerre mondiale, guerre froide, IIIe République).
    (7445, 7447, 'lie'),  # Tenzing Norgay → Edmund Hillary : premiers au sommet de l'Everest, ensemble (1953)
    (5825, 13406, 'lie'),  # Florence Arthaud → Première Route du Rhum : Florence Arthaud gagne la Route du Rhum en 1990
    (5830, 13408, 'lie'),  # Ellen MacArthur → Premier Vendée Globe : Ellen MacArthur deuxième du Vendée Globe 2000-2001
    (8720, 8718, 'lie'),  # Explosion de Challenger → Premier vol de la navette spatiale : navette spatiale Challenger
    (8724, 8718, 'lie'),  # Désintégration de Columbia → Premier vol de la navette spatiale : navette spatiale Columbia
    (8715, 8721, 'lie'),  # Saliout 1, première station spatiale → La station Mir : stations soviétiques, de Saliout à Mir
    (8721, 8723, 'lie'),  # La station Mir → Station spatiale internationale : Mir, modèle et prédécesseur de l'ISS
    (8728, 8723, 'lie'),  # Thomas Pesquet dans l'espace → Station spatiale internationale : Thomas Pesquet à bord de l'ISS
    (8722, 8730, 'lie'),  # Lancement du télescope Hubble → Lancement du télescope James-Webb : James-Webb, successeur de Hubble
    (8727, 19550, 'lie'),  # Une fusée revient se poser → Starlink : fusées réutilisables de SpaceX, qui lancent Starlink
    (5701, 10305, 'lie'),  # Pythéas → Fondation de Marseille : Pythéas, navigateur grec de Marseille
    (5702, 10011, 'lie'),  # Zhang Qian → Dynastie Han : ambassadeur de l'empereur Han Wudi
    (5703, 5704, 'lie'),  # Érik le Rouge → Leif Erikson : Leif Erikson, fils d'Érik le Rouge
    (5706, 10024, 'lie'),  # Ibn Battûta → Empire du Mali : Ibn Battûta visite le Mali en 1352
    (5708, 5713, 'lie'),  # Bartolomeu Dias → Vasco de Gama : Dias passe le cap de Bonne-Espérance, Vasco de Gama poursuit jusqu'à l'Inde
    (6440, 5725, 'lie'),  # Louis XVI → Lapérouse : expédition voulue par Louis XVI
    (5724, 8619, 'influence'),  # Louis-Antoine de Bougainville → Denis Diderot : Supplément au voyage de Bougainville
    (5729, 5732, 'lie'),  # David Livingstone → Henry Morton Stanley : « Docteur Livingstone, je présume ? » (1871)
    (5732, 5733, 'rival'),  # Henry Morton Stanley → Pierre Savorgnan de Brazza : course au Congo
    (5735, 5740, 'influence'),  # Fridtjof Nansen → Roald Amundsen : Amundsen part avec le Fram de Nansen
    (5740, 5739, 'rival'),  # Roald Amundsen → Robert Falcon Scott : course au pôle Sud (1911-1912)
    (5741, 5739, 'lie'),  # Ernest Shackleton → Robert Falcon Scott : Shackleton dans l'expédition Discovery de Scott
    (5734, 7433, 'lie'),  # Robert Peary → Matthew Henson : expéditions communes vers le pôle Nord
    (5742, 5747, 'lie'),  # Auguste Piccard → Jacques Piccard : père et fils, pionniers des profondeurs et de la stratosphère
    (5747, 5826, 'lie'),  # Jacques Piccard → Bertrand Piccard : père et fils
    (5723, 10321, 'lie'),  # James Cook → Fondation de Sydney : Sydney fondée à Botany Bay, découverte par Cook
    (434, 492, 'lie'),  # Paavo Nurmi → Jeux d'été de Paris 1924 : cinq médailles d'or à Paris en 1924
    (434, 490, 'lie'),  # Paavo Nurmi → Jeux d'été d'Anvers 1920 : trois médailles d'or à Anvers en 1920
    (7110, 435, 'lie'),  # Jean Patou → Suzanne Lenglen : Patou habille Suzanne Lenglen
    (435, 8202, 'lie'),  # Suzanne Lenglen → Premier tournoi de Wimbledon : six fois gagnante de Wimbledon
    (441, 8007, 'lie'),  # Pelé → Pelé champion du monde à 17 ans
    (441, 8010, 'lie'),  # Pelé → Le Brésil de 1970
    (442, 506, 'lie'),  # Muhammad Ali → Jeux d'été de Rome 1960 : médaille d'or à Rome sous le nom de Cassius Clay
    (451, 8211, 'lie'),  # Björn Borg → Borg-McEnroe à Wimbledon
    (452, 8202, 'lie'),  # Martina Navrátilová → Premier tournoi de Wimbledon : neuf fois gagnante de Wimbledon
    (466, 8214, 'lie'),  # Roger Federer → Federer-Nadal à Wimbledon
    (466, 473, 'rival'),  # Roger Federer → Rafael Nadal : la grande rivalité du tennis masculin
    (476, 466, 'rival'),  # Novak Djokovic → Roger Federer : les « Big Three »
    (476, 473, 'rival'),  # Novak Djokovic → Rafael Nadal : les « Big Three »
    (470, 475, 'rival'),  # Cristiano Ronaldo → Lionel Messi : rivaux du football mondial
    (8211, 8202, 'lie'),  # Borg-McEnroe à Wimbledon → Premier tournoi de Wimbledon : finale de Wimbledon
    (8214, 8202, 'lie'),  # Federer-Nadal à Wimbledon → Premier tournoi de Wimbledon : finale de Wimbledon
    (16238, 8202, 'lie'),  # Amélie Mauresmo gagne Wimbledon → Premier tournoi de Wimbledon : victoire à Wimbledon
    (8207, 16231, 'lie'),  # Les Mousquetaires gagnent la Coupe Davis → Inauguration du stade Roland-Garros : le stade est bâti pour défendre la Coupe Davis gagnée par les Mousquetaires
    (8212, 16231, 'lie'),  # Yannick Noah gagne Roland-Garros → Inauguration du stade Roland-Garros
    (8216, 16231, 'lie'),  # Quatorzième Roland-Garros de Nadal → Inauguration du stade Roland-Garros
    (16232, 16231, 'lie'),  # Althea Gibson gagne Roland-Garros → Inauguration du stade Roland-Garros
    (8205, 8207, 'lie'),  # Première Coupe Davis → Les Mousquetaires gagnent la Coupe Davis
    (8002, 8003, 'lie'),  # Fondation de la FIFA → Première Coupe du monde : la FIFA organise la première Coupe du monde
    (8003, 8016, 'lie'),  # Première Coupe du monde → Première Coupe du monde féminine
    (8004, 8411, 'lie'),  # Le Maracanazo → Maracanã : défaite du Brésil au Maracanã
    (8013, 8015, 'lie'),  # Drame du Heysel → Catastrophe de Hillsborough : deux drames de stade liés à Liverpool
    (481, 8022, 'lie'),  # Kylian Mbappé → La France championne du monde, deuxième étoile
    (8019, 8022, 'lie'),  # La France championne du monde → La France championne du monde, deuxième étoile : première et deuxième étoiles
    (484, 485, 'lie'),  # Congrès de la Sorbonne → Jeux d'été d'Athènes 1896 : Coubertin fait voter le retour des Jeux
    (483, 485, 'influence'),  # Jeux antiques d'Olympie → Jeux d'été d'Athènes 1896 : Jeux antiques, modèle des Jeux modernes
    (16211, 485, 'episode'),  # Spyrídon Loúis gagne le premier marathon → Jeux d'été d'Athènes 1896
    (12001, 483, 'lie'),  # Phidias → Jeux antiques d'Olympie : statue de Zeus à Olympie par Phidias
    (13104, 510, 'episode'),  # Le saut de Dick Fosbury → Jeux d'été de Mexico 1968
    (16213, 510, 'episode'),  # Le saut de Bob Beamon → Jeux d'été de Mexico 1968
    (16213, 16216, 'lie'),  # Le saut de Bob Beamon → Mike Powell bat Bob Beamon : record de Beamon battu par Mike Powell
    (8101, 8301, 'lie'),  # Paris-Rouen, première course de ville à ville → Paris-Rouen, premier concours automobile : même parcours, à vélo puis en voiture
    (8307, 8311, 'lie'),  # Premières 24 Heures du Mans → Catastrophe des 24 Heures du Mans
    (8305, 8403, 'lie'),  # Premières 500 miles d'Indianapolis → Indianapolis Motor Speedway
    (8113, 8114, 'lie'),  # Affaire Festina → Lance Armstrong déchu : affaires de dopage du cyclisme
    (16215, 520, 'episode'),  # Ben Johnson déchu → Jeux d'été de Séoul 1988
    (16215, 457, 'lie'),  # Ben Johnson déchu → Carl Lewis : Carl Lewis récupère la médaille d'or
    (12401, 12403, 'lie'),  # Naissance du basket-ball → Premier tournoi olympique de basket
    (12404, 12407, 'lie'),  # Naissance de la NBA → Le sixième titre de Michael Jordan
    (16123, 1528, 'lie'),  # Magic Johnson annonce sa séropositivité → Épidémie de sida
    (16123, 16124, 'lie'),  # Magic Johnson annonce sa séropositivité → La Dream Team : Magic Johnson dans la Dream Team
    (12202, 12203, 'lie'),  # Fondation de la Rugby Football Union → Premier match international de rugby
    (12202, 12204, 'lie'),  # Fondation de la Rugby Football Union → Naissance du rugby à XIII : le rugby à XIII naît d'une scission avec la Rugby Football Union
    (13402, 13407, 'lie'),  # Naissance de la Coupe de l'America → Australia II gagne la Coupe de l'America
    (4724, 10015, 'episode'),  # Grand schisme d'Orient → Empire byzantin
    (4715, 10012, 'episode'),  # Le christianisme, religion de l'Empire romain → Empire romain
    (14605, 4726, 'lie'),  # Innocent III → François d'Assise : Innocent III approuve l'ordre de François d'Assise
    (15607, 3006, 'lie'),  # Bernard de Clairvaux → Croisades : Bernard de Clairvaux prêche la deuxième croisade
    (15608, 4729, 'influence'),  # Jan Hus → Martin Luther : Luther se réclame de Jan Hus
    (4725, 8609, 'influence'),  # Maïmonide → Thomas d'Aquin : Thomas d'Aquin cite « Rabbi Moyses »
    (15605, 4716, 'lie'),  # Rachi → Talmud de Babylone : commentaire du Talmud par Rachi
    (4718, 15701, 'lie'),  # Mahomet → Ali ibn Abi Talib : cousin et gendre de Mahomet
    (15715, 10016, 'lie'),  # Voyage de Xuanzang en Inde → Dynastie Tang : moine voyageur sous les Tang
    (15619, 20132, 'cree'),  # Abbé Pierre → L'appel de l'abbé Pierre
    (15621, 6338, 'lie'),  # Desmond Tutu → Nelson Mandela : deux figures de la lutte contre l'apartheid
    (10413, 6441, 'rival'),  # Madame de Staël → Napoléon Ier : exilée par Napoléon
    (10407, 3006, 'lie'),  # Aliénor d'Aquitaine → Croisades : Aliénor part en croisade avec Louis VII (1147)
    (15004, 6433, 'lie'),  # Madame de Maintenon → Louis XIV : épouse secrète de Louis XIV
    (15006, 6436, 'lie'),  # Madame de Pompadour → Louis XV : favorite de Louis XV
    (15002, 6427, 'lie'),  # Diane de Poitiers → Henri II : favorite d'Henri II
    (15002, 14107, 'lie'),  # Diane de Poitiers → Château de Chenonceau : Chenonceau, offert par Henri II
    (10008, 3001, 'lie'),  # Empire perse achéménide → Guerres médiques
    (3003, 10008, 'fin'),  # Conquêtes d'Alexandre le Grand → Empire perse achéménide
    (16005, 10017, 'lie'),  # Abd al-Malik → Califat omeyyade : calife omeyyade, bâtisseur du Dôme du Rocher
    (10310, 10018, 'episode'),  # Fondation de Bagdad → Califat abbasside
    (10315, 10027, 'lie'),  # Fondation de Tenochtitlan → Empire aztèque : capitale de l'Empire aztèque
    (11404, 10031, 'fin'),  # Restauration Meiji → Shogunat Tokugawa
    (11403, 10031, 'episode'),  # Arrivée du commodore Perry → Shogunat Tokugawa
    (11401, 10032, 'episode'),  # Première guerre de l'opium → Dynastie Qing
    (11402, 10032, 'episode'),  # Révolte des Taiping → Dynastie Qing
    (11405, 10032, 'lie'),  # Sun Yat-sen → Dynastie Qing : Sun Yat-sen, artisan de la chute des Qing
    (12601, 10016, 'lie'),  # Li Bai → Dynastie Tang : poète de l'époque Tang
    (12602, 10016, 'lie'),  # Du Fu → Dynastie Tang : poète de l'époque Tang
    (21328, 10021, 'lie'),  # Bi Sheng → Dynastie Song : caractères mobiles sous les Song
    (14604, 10022, 'episode'),  # L'humiliation de Canossa → Saint-Empire romain germanique
    (6426, 10022, 'lie'),  # Charles Quint → Saint-Empire romain germanique : empereur du Saint-Empire
    (4709, 10009, 'lie'),  # Ashoka diffuse le bouddhisme → Empire Maurya : Ashoka, empereur Maurya
    (19802, 10003, 'episode'),  # Le Code d'Hammurabi → Premier empire de Babylone
    (11308, 11309, 'lie'),  # Ménélik II → Bataille d'Adoua : victoire de Ménélik II sur l'Italie
    (11313, 11314, 'cree'),  # Kwame Nkrumah → Indépendance du Ghana
    (11310, 11317, 'lie'),  # Hailé Sélassié → Création de l'Organisation de l'unité africaine : OUA créée à Addis-Abeba
    (11312, 12624, 'lie'),  # Léopold Sédar Senghor → Aimé Césaire : fondateurs de la négritude
    (11502, 9810, 'lie'),  # Toussaint Louverture → La révolution haïtienne : chef de la révolution haïtienne
    (11513, 10428, 'lie'),  # Juan Perón → Eva Perón : époux
    (11514, 11519, 'lie'),  # Salvador Allende → Le non à Pinochet : Pinochet, auteur du coup d'État contre Allende
    (11401, 11418, 'lie'),  # Première guerre de l'opium → Rétrocession de Hong Kong : Hong Kong cédée en 1842
    (11804, 11805, 'lie'),  # Les Maoris en Nouvelle-Zélande → Traité de Waitangi : traité entre les Maoris et la Couronne
    (11804, 15802, 'lie'),  # Les Maoris en Nouvelle-Zélande → Guerres de Nouvelle-Zélande
    (11807, 15811, 'lie'),  # Essais nucléaires en Polynésie → Sabotage du Rainbow Warrior : le Rainbow Warrior partait protester contre les essais
    (15813, 11808, 'lie'),  # Drame d'Ouvéa → Accords de Matignon : les accords suivent le drame d'Ouvéa
    (6323, 15806, 'lie'),  # Winston Churchill → Bataille des Dardanelles : Churchill, promoteur de l'expédition des Dardanelles
    (15806, 3018, 'episode'),  # Bataille des Dardanelles → Première Guerre mondiale
    (11701, 11702, 'lie'),  # Accords Sykes-Picot → La révolte arabe
    (6326, 16306, 'cree'),  # Mustafa Kemal Atatürk → Proclamation de la République turque
    (6326, 11704, 'lie'),  # Mustafa Kemal Atatürk → Abolition du califat
    (11705, 11706, 'lie'),  # Naissance de l'Arabie saoudite → Découverte du pétrole en Arabie saoudite
    (16309, 3035, 'lie'),  # L'État islamique proclame un califat → Guerre civile syrienne
    (11715, 3035, 'fin'),  # Chute de Bachar el-Assad → Guerre civile syrienne
    (11713, 3031, 'debut'),  # Invasion du Koweït par l'Irak → Guerre du Golfe
    (14613, 14614, 'lie'),  # Renonciation de Benoît XVI → François
    (14614, 14615, 'lie'),  # François → Élection de Léon XIV
    (14612, 1574, 'lie'),  # Jean-Paul II → État de guerre en Pologne : le pape polonais soutient Solidarność
    (12801, 6425, 'lie'),  # Barberousse → Soliman le Magnifique : amiral de Soliman
    (12803, 3067, 'lie'),  # Francis Drake → Défaite de l'Invincible Armada
    (12803, 6429, 'lie'),  # Francis Drake → Élisabeth Ire : corsaire d'Élisabeth Ire
    (8903, 8616, 'influence'),  # Séisme de Lisbonne → Voltaire : Poème sur le désastre de Lisbonne
    (4733, 13903, 'lie'),  # Édit de Nantes → Exode des huguenots : révocation de l'édit de Nantes (1685)
    (6422, 13901, 'lie'),  # Isabelle la Catholique → Expulsion des Juifs d'Espagne : décret de l'Alhambra
    (357, 13906, 'lie'),  # Statue de la Liberté → Ouverture d'Ellis Island : la statue accueille les immigrants d'Ellis Island
    (3026, 13912, 'lie'),  # Guerre du Viêt Nam → Les boat people
    (3036, 13915, 'lie'),  # Invasion de l'Ukraine par la Russie → Exode d'Ukraine
    (3012, 13904, 'lie'),  # Guerre de Sept Ans → Le Grand Dérangement
    (13902, 20318, 'lie'),  # Départ du Mayflower → Le premier Thanksgiving : les colons du Mayflower
    (6439, 11907, 'lie'),  # Catherine II → Partages de la Pologne
    (6437, 11907, 'lie'),  # Frédéric II de Prusse → Partages de la Pologne
    (10220, 15909, 'lie'),  # Pacte germano-soviétique → Guerre d'Hiver : pacte qui laisse la Finlande à l'URSS
    (6325, 15910, 'lie'),  # Joseph Staline → Massacre de Katyn : massacre ordonné par Staline et le Politburo (1940)
    (11911, 1578, 'lie'),  # La Voie balte → Fin de l'URSS
    (10303, 3004, 'lie'),  # Fondation de Carthage → Guerres puniques
    (7037, 20024, 'cree'),  # Louis Pasteur → La pasteurisation
    (11614, 20628, 'lie'),  # Le Front populaire → Les congés payés et les 40 heures
    (6322, 20628, 'lie'),  # Léon Blum → Les congés payés et les 40 heures
    (1570, 20638, 'lie'),  # Mai 68 → Les accords de Grenelle
    (6021, 20641, 'lie'),  # François Mitterrand → La retraite à 60 ans
    (6441, 20518, 'cree'),  # Napoléon Ier → Les lycées
    (6441, 20519, 'cree'),  # Napoléon Ier → Le baccalauréat
    (20535, 20546, 'influence'),  # Déclaration de Genève des droits de l'enfant → Convention internationale des droits de l'enfant
    (8820, 20539, 'lie'),  # Rosa Parks refuse de céder sa place → Brown contre Board of Education
    (20819, 20820, 'lie'),  # La SPA → La loi Grammont
    # Lot 7 (5 décembre 2026) : fiches d'importance 3 et plus restées sans lien (monuments, musique, cinéma, presse,
    # politique, sciences, transports, entreprises, jeux). Relu : liens faibles écartés, sens des liens vérifié.
    (85, 5503, 'courant'),  # Vitruve → L'architecture romaine : De architectura, traité de l'architecture romaine
    (1353, 1307, 'lie'),  # Superman → Jack Kirby
    (396, 5507, 'lie'),  # Abbaye du Mont-Saint-Michel → Le gothique : la Merveille, chef-d'œuvre gothique de l'abbaye
    (387, 5507, 'courant'),  # Cathédrale Notre-Dame de Chartres → Le gothique
    (389, 5507, 'courant'),  # Cathédrale Notre-Dame de Reims → Le gothique
    (414, 5507, 'courant'),  # Cathédrale de Cologne → Le gothique
    (392, 5507, 'courant'),  # Cathédrale Notre-Dame de Strasbourg → Le gothique
    (418, 5507, 'courant'),  # Cathédrale de Milan → Le gothique
    (389, 11601, 'lie'),  # Cathédrale Notre-Dame de Reims → Baptême de Clovis : Reims, ville du baptême de Clovis et du sacre des rois
    (5502, 5503, 'influence'),  # L'architecture grecque classique → L'architecture romaine
    (365, 5522, 'courant'),  # Empire State Building → L'Art déco
    (5309, 7109, 'lie'),  # Les Années folles et la garçonne → Coco Chanel : Chanel habille la garçonne
    (4103, 113, 'lie'),  # Fauteuil Wassily de Marcel Breuer → Walter Gropius : Breuer élève puis maître au Bauhaus de Gropius
    (344, 10028, 'lie'),  # Machu Picchu → Empire inca
    (4543, 382, 'influence'),  # Fazlur Rahman Khan → Burj Khalifa : structure en tube conçue d'après les travaux de Khan
    (5628, 5627, 'lie'),  # Robert Doisneau → Willy Ronis : photographes humanistes de Paris
    (12004, 12005, 'maitre'),  # Lorenzo Ghiberti → Donatello : Donatello apprenti dans l'atelier de Ghiberti
    (12014, 12019, 'influence'),  # Auguste Rodin → Constantin Brâncuși : Brâncuși passe un mois chez Rodin et le quitte
    (5817, 5825, 'lie'),  # Éric Tabarly → Florence Arthaud
    (5820, 7447, 'lie'),  # Reinhold Messner → Edmund Hillary : Everest sans oxygène (1978), vingt-cinq ans après Hillary
    (187, 10110, 'courant'),  # Billie Holiday → Le jazz
    (233, 10110, 'courant'),  # Sidney Bechet → Le jazz
    (234, 10110, 'courant'),  # Duke Ellington → Le jazz
    (245, 10109, 'courant'),  # B.B. King → Le blues
    (10109, 256, 'influence'),  # Le blues → Eric Clapton : Clapton, guitariste du blues anglais
    (235, 187, 'influence'),  # Louis Armstrong → Billie Holiday : Billie Holiday s'inspire du phrasé d'Armstrong
    (191, 196, 'lie'),  # Georges Brassens → Jacques Brel : entretien radio avec Brel et Ferré (1969)
    (224, 223, 'rival'),  # Prince → Michael Jackson
    (227, 228, 'rival'),  # Whitney Houston → Céline Dion
    (221, 228, 'lie'),  # Jean-Jacques Goldman → Céline Dion : Goldman écrit D'eux pour Céline Dion (1995)
    (206, 219, 'influence'),  # Bob Dylan → Bruce Springsteen : Springsteen, présenté comme le « nouveau Dylan »
    (216, 214, 'lie'),  # Elton John → Freddie Mercury
    (220, 223, 'lie'),  # Stevie Wonder → Michael Jackson
    (223, 230, 'influence'),  # Michael Jackson → Beyoncé
    (301, 10106, 'courant'),  # Hector Berlioz → La musique romantique
    (309, 10035, 'lie'),  # Jacques Offenbach → Second Empire : opérettes du Second Empire
    (310, 10038, 'lie'),  # Johann Strauss II (fils) → Autriche-Hongrie : valses de la Vienne impériale
    (325, 328, 'lie'),  # Sergueï Prokofiev → Dmitri Chostakovitch : condamnés ensemble par le décret Jdanov (1948)
    (10121, 5325, 'lie'),  # Naissance du hip-hop → La mode hip-hop
    (579, 591, 'cree'),  # Walt Disney → Steamboat Willie
    (615, 13014, 'lie'),  # Le Roi lion → Le Roi lion (comédie musicale)
    (1279, 20444, 'lie'),  # Pokémon (série) → Pokémon Rouge et Vert
    (5103, 10110, 'lie'),  # Le Chanteur de jazz → Le jazz
    (5108, 3016, 'lie'),  # Autant en emporte le vent → Guerre de Sécession
    (5121, 5126, 'lie'),  # Les Dents de la mer → E.T. l'extra-terrestre : deux films de Steven Spielberg
    (5124, 6139, 'lie'),  # La Guerre des étoiles → Ronald Reagan : l'Initiative de défense stratégique surnommée « guerre des étoiles »
    (5137, 5133, 'lie'),  # Avatar → Titanic : deux films de James Cameron
    (10801, 9806, 'episode'),  # La Marseillaise → La Révolution française
    (642, 649, 'influence'),  # La Presse de Girardin → Le Petit Journal
    (645, 654, 'rival'),  # The New York Times → The Washington Post
    (667, 3018, 'lie'),  # Le Canard enchaîné → Première Guerre mondiale : né en 1915 contre la censure de guerre
    (4903, 4901, 'lie'),  # James Bond 007 contre Dr No → Ian Fleming
    (4905, 4901, 'lie'),  # Goldfinger → Ian Fleming
    (4923, 4902, 'lie'),  # Casino Royale → Casino Royale, premier roman de James Bond
    (4925, 4923, 'lie'),  # Skyfall → Casino Royale
    (239, 243, 'lie'),  # Yehudi Menuhin → Ravi Shankar : disques West Meets East
    (258, 281, 'influence'),  # Jean-Michel Jarre → Daft Punk
    (263, 10122, 'courant'),  # Bee Gees → Le disco
    (273, 13711, 'lie'),  # U2 → Live Aid
    (275, 13711, 'lie'),  # Dire Straits → Live Aid
    (281, 10126, 'courant'),  # Daft Punk → La house et la techno
    (11001, 10302, 'lie'),  # L'Épopée de Gilgamesh → Uruk
    (1575, 6335, 'lie'),  # Manifestations de Tian'anmen → Deng Xiaoping
    (8818, 6018, 'lie'),  # Vote des femmes en France → Charles de Gaulle : ordonnance du gouvernement provisoire de De Gaulle
    (6336, 3022, 'lie'),  # Pierre Mendès France → Guerre d'Indochine : accords de Genève négociés par Mendès France
    (6348, 3036, 'lie'),  # Volodymyr Zelensky → Invasion de l'Ukraine par la Russie
    (10221, 6131, 'lie'),  # Charte des Nations unies → Franklin D. Roosevelt
    (6208, 6021, 'rival'),  # Michel Rocard → François Mitterrand
    (6107, 13905, 'lie'),  # Andrew Jackson → La Piste des Larmes : Indian Removal Act signé par Jackson (1830)
    (6118, 3016, 'lie'),  # Ulysses S. Grant → Guerre de Sécession
    (6133, 3095, 'lie'),  # Dwight D. Eisenhower → Débarquement de Normandie
    (6135, 8822, 'lie'),  # Lyndon B. Johnson → Le Civil Rights Act
    (6135, 3026, 'lie'),  # Lyndon B. Johnson → Guerre du Viêt Nam
    (6140, 3031, 'lie'),  # George H. W. Bush → Guerre du Golfe
    (6140, 6142, 'lie'),  # George H. W. Bush → George W. Bush : père et fils
    (6002, 1550, 'lie'),  # Adolphe Thiers → Commune de Paris
    (6010, 7040, 'lie'),  # Raymond Poincaré → Henri Poincaré : cousins
    (6023, 6022, 'lie'),  # Nicolas Sarkozy → Jacques Chirac
    (6430, 10030, 'lie'),  # Akbar → Empire moghol
    (6446, 10038, 'cree'),  # François-Joseph Ier → Autriche-Hongrie
    (6446, 708, 'lie'),  # François-Joseph Ier → Assassinat d'Élisabeth d’Autriche (Sissi)
    (20405, 20407, 'influence'),  # Le chaturanga → La dame aux échecs : le chaturanga, ancêtre des échecs
    (20428, 20432, 'lie'),  # Pong → L'Atari 2600
    (20434, 20433, 'lie'),  # Pac-Man → Space Invaders
    (20438, 20441, 'lie'),  # Tetris → La Game Boy
    (20439, 20441, 'lie'),  # Super Mario Bros. → La Game Boy
    (20423, 20431, 'rival'),  # La brique Lego → Les Playmobil
    (8919, 8924, 'lie'),  # Tsunami de l'océan Indien → Séisme, tsunami et accident de Fukushima
    (6441, 11607, 'cree'),  # Napoléon Ier → Le Code civil
    (11304, 8809, 'lie'),  # La traite atlantique → Abolition de la traite par le Royaume-Uni
    (11304, 11303, 'lie'),  # La traite atlantique → Royaume du Kongo
    (11315, 11312, 'lie'),  # L'année de l'Afrique → Léopold Sédar Senghor
    (11417, 3026, 'lie'),  # Le régime des Khmers rouges → Guerre du Viêt Nam
    (16304, 3018, 'episode'),  # Génocide des Arméniens → Première Guerre mondiale
    (9435, 9433, 'lie'),  # Lemaître : l'Univers en expansion → Hubble : d'autres galaxies
    (9435, 9438, 'lie'),  # Lemaître : l'Univers en expansion → Le mot « Big Bang »
    (9439, 9438, 'lie'),  # Le fond diffus cosmologique → Le mot « Big Bang »
    (9745, 9746, 'lie'),  # Naissance de la brebis Dolly → Séquençage du génome humain
    (9511, 7026, 'lie'),  # Découverte de l'oxygène → Antoine Lavoisier : Lavoisier nomme et explique l'oxygène
    (1500, 10027, 'lie'),  # Variole au Mexique → Empire aztèque
    (1504, 1496, 'lie'),  # Peste de Marseille → Peste noire
    (4310, 4341, 'lie'),  # Présentation de l'ENIAC → John von Neumann
    (19101, 19108, 'influence'),  # Calendrier égyptien de 365 jours → Le calendrier julien
    (19110, 4710, 'lie'),  # L'ère chrétienne → Jésus de Nazareth
    (19127, 5723, 'lie'),  # Le chronomètre H4 de Harrison → James Cook : Cook emporte une copie du H4 à son deuxième voyage
    (19134, 19133, 'lie'),  # Conférence internationale du méridien → L'heure normale en Amérique du Nord
    (19143, 19147, 'lie'),  # L'horloge atomique → Le GPS
    (9931, 12705, 'lie'),  # Création de la Sécurité sociale → Fondation du Conseil national de la Résistance : programme du CNR
    (9941, 9745, 'lie'),  # Louise Brown, premier bébé-éprouvette → Naissance de la brebis Dolly
    (4642, 4639, 'lie'),  # Richard Feynman → Robert Oppenheimer : Feynman au projet Manhattan
    (4627, 4647, 'influence'),  # Albert Einstein → Stephen Hawking
    (19913, 4609, 'lie'),  # Les fentes de Young → Augustin Fresnel : théorie ondulatoire de la lumière
    (4613, 19922, 'cree'),  # Léon Foucault → Le pendule de Foucault
    (19942, 4639, 'lie'),  # Essai Trinity → Robert Oppenheimer
    (19021, 19039, 'lie'),  # L'expédition du Challenger → Carte des fonds de l'Atlantique
    (491, 492, 'lie'),  # Jeux d'hiver de Chamonix 1924 → Jeux d'été de Paris 1924
    (478, 538, 'lie'),  # Teddy Riner → Jeux d'été de Paris 2024
    (8310, 15403, 'lie'),  # Premier Grand Prix de Formule 1 → Juan Manuel Fangio
    (19638, 10224, 'lie'),  # Politique agricole commune → Traités de Rome
    (4, 12, 'lie'),  # Certificat de capacité à Paris → Naissance du permis de conduire
    (1408, 5, 'cree'),  # Michelin → L'Éclair, première voiture sur pneus
    (11, 12, 'lie'),  # Premier Code de la route → Naissance du permis de conduire
    (17, 16, 'lie'),  # Citroën DS → Citroën 2 CV
    (4425, 17, 'lie'),  # Citroën SM → Citroën DS
    (18, 20, 'lie'),  # Ceinture à trois points (Volvo) → Ceinture obligatoire et 100 km/h sur route en France
    (27, 1420, 'lie'),  # Toyota Corolla → Toyota
    (24, 1420, 'lie'),  # Toyota Prius, première hybride de série → Toyota
    (29, 27, 'rival'),  # Honda Civic → Toyota Corolla
    (31, 15, 'lie'),  # Volkswagen Golf → Volkswagen Coccinelle
    (32, 1440, 'lie'),  # Tesla Model Y, n° 1 mondial → Tesla
    (25, 32, 'lie'),  # L'UE vote la fin des voitures thermiques neuves en 2035 → Tesla Model Y, n° 1 mondial
    (19303, 19304, 'lie'),  # Première montgolfière → Premier vol humain
    (1003, 1002, 'rival'),  # Le 14-bis de Santos-Dumont → Premier vol des frères Wright
    (1004, 1001, 'lie'),  # Blériot traverse la Manche → L'Éole de Clément Ader
    (1012, 1007, 'lie'),  # Création d'Air France → Lignes Latécoère, futur Aéropostale
    (1020, 1035, 'lie'),  # Sud-Aviation Caravelle → Naissance d'Airbus
    (1035, 1036, 'cree'),  # Naissance d'Airbus → Airbus A300
    (1039, 1028, 'rival'),  # Airbus A320 → Boeing 737
    (1043, 1031, 'rival'),  # Airbus A380 → Boeing 747
    (1044, 1045, 'rival'),  # Boeing 787 Dreamliner → Airbus A350
    (1042, 1414, 'lie'),  # Boeing 777 → Boeing
    (1120, 19326, 'lie'),  # Bell X-1 passe le mur du son → Une femme passe le mur du son
    (1135, 1140, 'rival'),  # McDonnell Douglas F-15 Eagle → Soukhoï Su-27
    (1137, 1127, 'rival'),  # General Dynamics F-16 → MiG-21
    (1142, 3031, 'lie'),  # Lockheed F-117 Nighthawk → Guerre du Golfe
    (1146, 1147, 'lie'),  # Lockheed Martin F-22 Raptor → Lockheed Martin F-35
    (1134, 1135, 'rival'),  # Grumman F-14 Tomcat → McDonnell Douglas F-15 Eagle
    (1143, 1145, 'rival'),  # Dassault Rafale → Eurofighter Typhoon
    (1124, 3026, 'lie'),  # Boeing B-52 Stratofortress → Guerre du Viêt Nam
    (1133, 3030, 'lie'),  # Hawker Siddeley Harrier → Guerre des Malouines
    (1204, 3018, 'lie'),  # Lusitania → Première Guerre mondiale
    (1210, 1211, 'rival'),  # Normandie → Queen Mary
    (1215, 1222, 'lie'),  # Paquebot France (1962) → Le France devient le Norway
    (1218, 1232, 'lie'),  # Queen Elizabeth 2 → Queen Mary 2
    (1236, 1207, 'lie'),  # Naufrage du Costa Concordia → Naufrage du Titanic
    (1240, 1539, 'lie'),  # Diamond Princess en quarantaine → Pandémie de Covid-19
    (1241, 1539, 'lie'),  # Arrêt mondial des croisières → Pandémie de Covid-19
    (1234, 1245, 'lie'),  # Oasis of the Seas → Icon of the Seas
    (47, 4418, 'lie'),  # Mercedes-Benz 300 SL « papillon » → Mercedes-Benz SL « Pagode »
    (64, 4407, 'lie'),  # Porsche 911 → Porsche 356
    (68, 77, 'lie'),  # Lamborghini Miura → Lamborghini Countach
    (4436, 4434, 'lie'),  # Ferrari F40 → Ferrari Testarossa
    (4442, 4446, 'rival'),  # McLaren F1 → Bugatti Veyron
    (4509, 19207, 'cree'),  # George Stephenson → Ligne Liverpool–Manchester
    (19217, 19228, 'influence'),  # Le métro de Londres → Le métro de Paris
    (19219, 19226, 'lie'),  # Premier chemin de fer transcontinental → Le Canadien Pacifique achevé
    (19225, 8543, 'lie'),  # L'Orient-Express → Agatha Christie : Le Crime de l'Orient-Express (1934)
    (19227, 10033, 'lie'),  # Le Transsibérien → Empire russe
    (4521, 19228, 'cree'),  # Fulgence Bienvenüe → Le métro de Paris
    (19239, 19242, 'rival'),  # Le Shinkansen → Le TGV
    (540, 6445, 'lie'),  # Great Exhibition de Londres 1851 → Victoria
    (562, 12315, 'lie'),  # Expo 67 de Montréal → « Vive le Québec libre ! »
    (1395, 1394, 'rival'),  # Compagnie néerlandaise des Indes orientales → Compagnie anglaise des Indes orientales
    (1418, 11706, 'lie'),  # Saudi Aramco → Découverte du pétrole en Arabie saoudite
    (1420, 20634, 'lie'),  # Toyota → Le système de production Toyota
    (1421, 1431, 'rival'),  # Samsung → Apple
    (1425, 1436, 'rival'),  # Walmart → Amazon
    (1433, 7114, 'lie'),  # LVMH → Christian Dior
    (1434, 1435, 'lie'),  # TSMC → Nvidia
    (1437, 1441, 'rival'),  # Google → Facebook (Meta)
    (4502, 6433, 'lie'),  # Vauban → Louis XIV
    (19809, 10021, 'lie'),  # Premiers billets de banque → Dynastie Song
    (19834, 1468, 'lie'),  # La Théorie générale de Keynes → Grande Dépression
    (19706, 19708, 'lie'),  # Âge du bronze en Europe → Âge du fer en Europe
    (19713, 339, 'lie'),  # Le béton romain → Panthéon de Rome
    (19719, 9805, 'lie'),  # La fonte au coke → La révolution industrielle
    (19725, 19726, 'lie'),  # La ruée vers l'or en Californie → La ruée vers l'or en Australie
    (19727, 9805, 'lie'),  # Le procédé Bessemer → La révolution industrielle
    (19413, 1406, 'lie'),  # Le puits de Drake → Standard Oil
    (3099, 19942, 'lie'),  # Bombardements atomiques de Hiroshima et Nagasaki → Essai Trinity
    (19311, 19322, 'lie'),  # Premier Zeppelin → Catastrophe du Hindenburg : premier dirigeable Zeppelin, dont descend le Hindenburg
    (19140, 4832, 'lie'),  # L'horloge à quartz → Seiko Astron, première montre à quartz
    (270, 13704, 'lie'),  # ABBA → Premier concours de l'Eurovision : ABBA gagne l'Eurovision 1974 avec Waterloo
    (8, 4419, 'lie'),  # Création de Ford Motor Company → Ford Mustang
    (208, 7148, 'lie'),  # Paul McCartney → Stella McCartney : père et fille
    (10427, 12718, 'lie'),  # Lucie Aubrac → Raymond Aubrac : époux, résistants ensemble
    (6102, 6106, 'lie'),  # John Adams → John Quincy Adams : père et fils, tous deux présidents
    (12109, 10704, 'influence'),  # Le Barbier de Séville → Le Barbier de Séville : opéra de Rossini tiré de la pièce de Beaumarchais
    # Lot 8 (5 décembre 2026) : fiches d'importance 3 et plus restées sans lien, vérifiées une à une
    (9610, 10603, 'conserve'),  # Bronzes du Bénin → British Museum : il en garde environ 900
    (9610, 10036, 'lie'),  # Bronzes du Bénin → Empire britannique : pillés par l'expédition britannique de 1897
    (1292, 9614, 'courant'),  # Hokusai → L'estampe ukiyo-e : l'un de ses maîtres
    (9614, 5423, 'influence'),  # L'estampe ukiyo-e → L'impressionnisme
    (411, 10020, 'lie'),  # Angkor Vat → Empire khmer : temple bâti par les rois khmers
    (410, 409, 'lie'),  # Tour de Pise → Cathédrale de Pise : son campanile
    (4119, 4115, 'lie'),  # Lounge Chair → Chaises en plastique : mêmes créateurs, Charles et Ray Eames
    (4122, 4123, 'lie'),  # Fauteuil Egg → Fauteuil Swan : dessinés ensemble pour l'hôtel SAS Royal
    (4212, 20737, 'lie'),  # Stylo Bic Cristal → Le stylo à bille : Marcel Bich rachète le brevet de Biro
    (4227, 1423, 'lie'),  # Walkman → Sony
    (5938, 16309, 'lie'),  # Procès du 13 Novembre → L'État islamique : attentats revendiqués par l'EI
    (183, 21312, 'lie'),  # Enrico Caruso → Le gramophone : ses disques de 1902 lancent le disque de chant
    (15304, 6337, 'lie'),  # Oum Kalthoum → Nasser : voix officielle du régime, proche du président
    (200, 15527, 'lie'),  # Nina Simone → Martin Luther King : militante, elle lui dédie Why? en 1968
    (199, 14426, 'lie'),  # Dalida → Alain Delon : duo Paroles, paroles (1973)
    (616, 4348, 'lie'),  # Toy Story → Steve Jobs : patron de Pixar, producteur du film
    (11103, 625, 'influence'),  # Contes d'Andersen → La Reine des neiges : tirée de son conte
    (641, 12110, 'lie'),  # Le Figaro → Le Mariage de Figaro : nom et devise pris à Beaumarchais
    (672, 648, 'lie'),  # Le Monde → Le Temps : le remplace, dans ses locaux et sous sa forme
    (268, 10118, 'courant'),  # Led Zeppelin → Le hard rock
    (12101, 7041, 'influence'),  # Œdipe roi → Sigmund Freud : le complexe d'Œdipe
    (1586, 10229, 'lie'),  # Brexit → Traité de Maastricht : sortie de l'Union européenne née du traité
    (6412, 10019, 'lie'),  # Hugues Capet → Empire carolingien : élu à la mort du dernier Carolingien
    (6438, 6437, 'rival'),  # Marie-Thérèse d'Autriche → Frédéric II de Prusse : la Silésie
    (4737, 6316, 'lie'),  # Loi de 1905 → Jules Ferry : après la laïcité de l'école
    (19115, 19117, 'lie'),  # Premières horloges mécaniques → Horloge du Palais à Paris
    (9919, 9920, 'influence'),  # Florence Nightingale → Croix-Rouge : Dunant lui rend hommage
    (19010, 19037, 'lie'),  # Buffon et l'âge de la Terre → L'âge de la Terre de Patterson
    (26, 8, 'lie'),  # Ford F-Series → Ford Motor Company
    (1040, 3036, 'lie'),  # Antonov An-225 → Invasion de l'Ukraine : détruit à Hostomel en 2022
    (1213, 1211, 'rival'),  # SS United States → Queen Mary : lui prend le Ruban bleu en 1952
    (1220, 1249, 'lie'),  # Mardi Gras (1972) → Carnival Mardi Gras (2021) : Carnival reprend le nom
    (1221, 1216, 'lie'),  # La croisière s'amuse → Princess Cruises : tournée sur le Pacific Princess
    (1226, 1219, 'lie'),  # Sovereign of the Seas → Song of Norway : même compagnie, Royal Caribbean
    (1242, 1227, 'lie'),  # Le Commandant Charcot → Ponant
    (4409, 53, 'influence'),  # Jaguar Type D → Type E : la Type E en descend
    (4417, 4450, 'influence'),  # Alpine A110 → Alpine A110 (2017) : la nouvelle reprend l'ancienne
    (4417, 8306, 'lie'),  # Alpine A110 → Rallye Monte-Carlo : gagné en 1971 et 1973
    (1400, 1485, 'lie'),  # Lehman Brothers → Crise des subprimes : sa faillite en est le pic
    (1407, 4203, 'lie'),  # Coca-Cola → Bouteille de Coca-Cola
    (1407, 20336, 'lie'),  # Coca-Cola → Le Père Noël en rouge
    (19835, 19836, 'lie'),  # Bretton Woods → FMI et Banque mondiale : créés par les accords
    (1472, 19835, 'lie'),  # Fin de la convertibilité du dollar → Bretton Woods : fin du système
    # Lot 9 (5 décembre 2026) : Vie quotidienne, la famille la moins reliée, vérifiée fiche par fiche
    (20011, 6419, 'lie'),  # Le Viandier de Taillevent → Charles V : écrit par son cuisinier
    (20023, 541, 'lie'),  # Classement des vins de Bordeaux → Exposition universelle de 1855 : fait pour elle
    (20025, 6001, 'lie'),  # La margarine → Louis-Napoléon Bonaparte : née d'un concours de Napoléon III
    (20036, 1404, 'lie'),  # Le Nescafé → Nestlé
    (20031, 1408, 'lie'),  # Les étoiles Michelin → Michelin
    (20006, 20014, 'lie'),  # Le cacao en Amérique → Le chocolat en Espagne
    (20034, 20736, 'lie'),  # Le premier supermarché → Le chariot de supermarché
    (20811, 8902, 'lie'),  # « Cave canem » à Pompéi → Le Vésuve ensevelit Pompéi
    (20848, 1539, 'lie'),  # Des chiens détectent le Covid → Pandémie de Covid-19
    (20310, 10019, 'lie'),  # La Toussaint le 1er novembre → Empire carolingien : date fixée sous Louis le Pieux
    (20229, 20222, 'lie'),  # Le tout-à-l'égout → Les égouts de Belgrand
    (1510, 20247, 'influence'),  # Semmelweis et le lavage des mains → Le gel hydroalcoolique : Pittet s'en réclame
    (20248, 1510, 'lie'),  # Journée mondiale du lavage des mains → Semmelweis et le lavage des mains
    (20241, 9538, 'lie'),  # La brosse à dents en nylon → Le nylon
    (20738, 9538, 'lie'),  # Les bas nylon → Le nylon
    (20205, 20107, 'lie'),  # Les thermes de Caracalla → L'hypocauste : chauffés par le sol
    (20219, 20522, 'lie'),  # Le rapport de Villermé → Première loi sur le travail des enfants : il la prépare
    (20442, 1423, 'lie'),  # La PlayStation → Sony
    (20447, 1409, 'lie'),  # La Wii → Nintendo
    (20444, 20449, 'lie'),  # Pokémon Rouge et Vert → Pokémon Go
    (9138, 20430, 'influence'),  # Tolkien → Donjons et Dragons
    (20446, 636, 'lie'),  # Le sudoku → The Times : il lance la mode en 2004
    (20114, 6001, 'lie'),  # La cité Napoléon → Louis-Napoléon Bonaparte : il la veut
    (6431, 20110, 'bati'),  # Henri IV → La place Royale
    (20120, 20129, 'lie'),  # Loi Siegfried → Les HLM : les HBM deviennent les HLM
    (20132, 20133, 'lie'),  # L'appel de l'abbé Pierre → La trêve hivernale
    (20138, 1473, 'lie'),  # Première réglementation thermique → Premier choc pétrolier
    (20742, 9539, 'lie'),  # La poêle Tefal → Le Téflon
    (20750, 1436, 'lie'),  # La liseuse Kindle → Amazon
    (20708, 3047, 'lie'),  # Le crayon Conté → Guerres de la Révolution : privé du graphite anglais
    (20603, 1496, 'lie'),  # Le Statut des travailleurs anglais → Peste noire
    (20607, 9806, 'episode'),  # Le décret d'Allarde → La Révolution française
    (20608, 9806, 'episode'),  # La loi Le Chapelier → La Révolution française
    (20608, 11613, 'lie'),  # La loi Le Chapelier → Loi sur les syndicats de 1884
    (20612, 11611, 'episode'),  # La journée de 10 heures → La IIe République
    (20615, 6314, 'lie'),  # L'assurance vieillesse allemande → Bismarck
    (20615, 20613, 'lie'),  # L'assurance vieillesse allemande → L'assurance maladie de Bismarck
    (20618, 19421, 'lie'),  # Le repos du dimanche → Catastrophe de Courrières
    (20626, 3083, 'lie'),  # L'Organisation internationale du travail → Traité de Versailles : créée par lui
    (20629, 6131, 'lie'),  # Fair Labor Standards Act → Franklin D. Roosevelt
    (20640, 6206, 'lie'),  # La cinquième semaine de congés → Pierre Mauroy : ordonnance de son gouvernement
    (20643, 6213, 'lie'),  # Les 35 heures → Lionel Jospin : loi de son gouvernement
    (20647, 6024, 'lie'),  # La loi travail → François Hollande
    (20650, 6025, 'lie'),  # La retraite à 64 ans → Emmanuel Macron
    (20649, 1539, 'lie'),  # Le télétravail généralisé → Pandémie de Covid-19
    (20602, 6416, 'lie'),  # Le Livre des métiers → Saint Louis : écrit par son prévôt de Paris
    (20507, 10312, 'lie'),  # Al-Azhar → Fondation du Caire : fondés ensemble par les Fatimides
    (20513, 15611, 'lie'),  # Le programme des jésuites → Ignace de Loyola
    (20528, 11404, 'lie'),  # L'école au Japon → Restauration Meiji
    (20530, 6316, 'lie'),  # Les écoles maternelles → Jules Ferry
    (20537, 11614, 'lie'),  # L'école jusqu'à 14 ans → Le Front populaire : loi de Jean Zay
    (20538, 10221, 'lie'),  # Création de l'Unicef → Charte des Nations unies
    (20545, 8611, 'lie'),  # Le programme Erasmus → Érasme : porte son nom
    (20550, 1539, 'lie'),  # Les écoles fermées par le Covid → Pandémie de Covid-19
    # Lot 10 (5 décembre 2026) : rubriques les plus vides (sectes, séries, montres, cirque, design, mythes, pirates, prix, comédies musicales)
    (750, 752, 'lie'),  # Ordre du Temple solaire : Suisse et Québec → Vercors : même secte
    (751, 760, 'lie'),  # Attentat au sarin de Tokyo → Asahara exécuté : son commanditaire, condamné
    (753, 756, 'lie'),  # Rapport parlementaire sur les sectes → Loi About-Picard : la loi en découle
    (753, 757, 'lie'),  # Rapport parlementaire sur les sectes → Miviludes : mission née des suites du rapport
    (756, 763, 'lie'),  # Loi About-Picard → Loi de 2024 : la complète d'un délit de sujétion
    (10903, 10606, 'lie'),  # Belphégor → Musée du Louvre : le fantôme hante le musée
    (10906, 6417, 'lie'),  # Les Rois maudits → Philippe le Bel : la saga commence sous son règne
    (10917, 11010, 'lie'),  # Kaamelott → Les romans de la Table ronde
    (4803, 4804, 'lie'),  # Montre Marie-Antoinette → Le tourbillon : même horloger, Breguet
    (21501, 4805, 'lie'),  # Patek Philippe → Première montre-bracelet
    (21501, 4812, 'lie'),  # Patek Philippe → Calatrava
    (21501, 4813, 'lie'),  # Patek Philippe → Supercomplication Henry Graves
    (21501, 4836, 'lie'),  # Patek Philippe → Nautilus
    (21502, 4825, 'lie'),  # Seikosha → Grand Seiko
    (21503, 21505, 'lie'),  # La montre à un dollar → La montre Mickey : même fabricant, Ingersoll
    (4806, 1003, 'lie'),  # Cartier Santos → Le 14-bis de Santos-Dumont : dessinée pour lui
    (21504, 4808, 'lie'),  # Rolex → Oyster
    (21504, 4809, 'lie'),  # Rolex → Perpetual
    (21504, 4815, 'lie'),  # Rolex → Datejust
    (21504, 4819, 'lie'),  # Rolex → Submariner
    (21504, 21507, 'lie'),  # Rolex → Explorer
    (21504, 4820, 'lie'),  # Rolex → GMT-Master
    (21504, 4821, 'lie'),  # Rolex → Day-Date
    (4811, 1010, 'lie'),  # Longines Lindbergh → Lindbergh traverse l'Atlantique : conçue avec lui après son vol
    (21505, 579, 'lie'),  # La montre Mickey → Walt Disney
    (4823, 4831, 'lie'),  # Omega Speedmaster → La Speedmaster sur la Lune
    (4822, 4833, 'lie'),  # Hamilton Ventura → Hamilton Pulsar
    (4834, 4836, 'lie'),  # Royal Oak → Nautilus : deux dessins de Gérald Genta
    (4837, 4838, 'lie'),  # Casio G-Shock → Casio F-91W
    (4839, 1431, 'lie'),  # Apple Watch → Apple
    (21511, 4839, 'lie'),  # La Pebble → Apple Watch : la montre connectée avant Apple
    (4830, 8308, 'lie'),  # Heuer Monaco → Grand Prix de Monaco : nommée d'après la course
    (13502, 13504, 'lie'),  # Cirque Napoléon → Léotard invente le trapèze volant : dans cette salle
    (13502, 6001, 'lie'),  # Cirque Napoléon → Louis-Napoléon Bonaparte : porte son nom
    (13505, 13514, 'lie'),  # Cirque de Barnum → Ringling Bros. : les deux cirques fusionnent en 1919
    (4204, 5520, 'lie'),  # Lampe Bauhaus → Le Bauhaus : née dans l'école
    (4205, 4219, 'lie'),  # Lampe PH → Suspension PH Artichoke : même designer, Poul Henningsen
    (4213, 4225, 'lie'),  # Lettera 22 → Valentine : deux machines Olivetti
    (4222, 4223, 'lie'),  # Radio Cubo → Téléviseur Algol : Zanuso et Sapper
    (4222, 4224, 'lie'),  # Radio Cubo → Téléphone Grillo : Zanuso et Sapper
    (4226, 4222, 'lie'),  # Lampe Tizio → Radio Cubo : Richard Sapper
    (4217, 4230, 'lie'),  # Braun SK 4 → Braun ET 66 : Dieter Rams
    (4229, 4231, 'lie'),  # Bouilloire de Graves → Juicy Salif : deux objets Alessi
    (4231, 4133, 'lie'),  # Juicy Salif → Chaise Louis Ghost : Philippe Starck
    (8905, 11216, 'lie'),  # Tambora → Frankenstein : écrit pendant l'année sans été
    (8503, 11007, 'cree'),  # Ovide → Les Métamorphoses
    (11007, 12118, 'influence'),  # Les Métamorphoses → Pygmalion : le mythe vient d'Ovide
    (16104, 306, 'influence'),  # La Chanson des Nibelungen → Richard Wagner : la Tétralogie
    (16106, 10024, 'lie'),  # L'épopée de Soundiata → Empire du Mali : récit de sa fondation
    (11011, 16105, 'lie'),  # L'Edda poétique → L'Edda de Snorri : mêmes mythes nordiques
    (16107, 11010, 'lie'),  # Les Mabinogion → Les romans de la Table ronde : premiers récits sur Arthur
    (11009, 6411, 'lie'),  # La Chanson de Roland → Charlemagne
    (12805, 6433, 'lie'),  # Jean Bart → Louis XIV : corsaire à son service
    (12807, 6433, 'lie'),  # Duguay-Trouin → Louis XIV : corsaire à son service
    (12802, 6429, 'lie'),  # Grace O'Malley → Élisabeth Ire : elle la rencontre en 1593
    (12814, 3015, 'lie'),  # Déclaration de Paris → Guerre de Crimée : signée au congrès qui y met fin
    (13303, 13304, 'lie'),  # Prix Goncourt → Prix Femina : créé en réaction
    (13306, 13314, 'lie'),  # Oscars → César : leur équivalent français
    (13307, 13309, 'rival'),  # Mostra de Venise → Festival de Cannes : Cannes naît contre une Mostra sous influence fasciste
    (13603, 14403, 'rival'),  # Buster Keaton → Charlie Chaplin
    (11221, 13011, 'influence'),  # Les Misérables → la comédie musicale
    (12118, 13003, 'influence'),  # Pygmalion → My Fair Lady
    (13007, 13012, 'lie'),  # Jesus Christ Superstar → Cats : Andrew Lloyd Webber
    (13012, 13013, 'lie'),  # Cats → Le Fantôme de l'Opéra : Andrew Lloyd Webber
    (13013, 354, 'lie'),  # Le Fantôme de l'Opéra → Opéra Garnier : l'histoire s'y déroule
    (8523, 13015, 'influence'),  # Victor Hugo → Notre-Dame de Paris, la comédie musicale : tirée de son roman
    (13006, 3026, 'lie'),  # Hair → Guerre du Viêt Nam : contre la guerre
    # Lot 11 (5 décembre 2026) : agriculture, arts du monde, métaux et matériaux, rugby
    (19611, 10019, 'lie'),  # L'assolement triennal → Empire carolingien : il se répand sous les Carolingiens
    (19613, 10315, 'lie'),  # Les chinampas aztèques → Fondation de Tenochtitlan
    (19621, 19634, 'lie'),  # La moissonneuse de McCormick → La moissonneuse-batteuse automotrice
    (19630, 20533, 'lie'),  # Naissance de la biodynamie → École Steiner-Waldorf : même fondateur, Rudolf Steiner
    (19630, 19642, 'lie'),  # Naissance de la biodynamie → Le label AB
    (19635, 9738, 'lie'),  # Le DDT → Printemps silencieux : le livre qui le dénonce
    (19641, 19647, 'lie'),  # Les quotas laitiers → Fin des quotas laitiers
    (19641, 19638, 'lie'),  # Les quotas laitiers → Politique agricole commune
    (19636, 10221, 'lie'),  # Création de la FAO → Charte des Nations unies
    (19616, 19617, 'lie'),  # Le semoir de Jethro Tull → La rotation de Norfolk : la révolution agricole anglaise
    (9613, 6430, 'lie'),  # La miniature moghole → Akbar : elle s'épanouit à sa cour
    (9615, 9614, 'courant'),  # Hiroshige → L'estampe ukiyo-e
    (9615, 169, 'influence'),  # Hiroshige → Van Gogh : il copie ses estampes
    (9621, 5436, 'courant'),  # Wifredo Lam → Le surréalisme
    (9609, 9610, 'lie'),  # Têtes de bronze d'Ife → Bronzes du Bénin : selon la tradition, Bénin apprend la fonte d'Ife
    (9602, 19711, 'lie'),  # Statuettes de Nok → Le fer de la culture Nok : même culture
    (19709, 3054, 'lie'),  # Les mines d'argent du Laurion → Bataille de Salamine : elles paient la flotte
    (19715, 19720, 'lie'),  # La porcelaine chinoise → La porcelaine de Meissen : l'Europe en perce le secret
    (19731, 21343, 'lie'),  # Le celluloïd → George Eastman : la pellicule souple en celluloïd
    (19733, 14907, 'lie'),  # La ruée vers l'or du Klondike → Jack London : il y part en 1897
    (19734, 19311, 'lie'),  # Le duralumin → Premier Zeppelin : matériau des zeppelins
    (19748, 19750, 'lie'),  # Le continent de plastique → Vers un traité contre la pollution plastique
    (20745, 19749, 'lie'),  # Le sac plastique → Fin des sacs plastiques en caisse
    (16202, 12210, 'lie'),  # La France entre dans le Tournoi → Naissance du Tournoi des Six Nations
    (16203, 16202, 'lie'),  # La France chassée du Tournoi → La France entre dans le Tournoi
    (12206, 492, 'lie'),  # Les États-Unis champions olympiques → Jeux d'été de Paris 1924
    (12212, 379, 'lie'),  # Quatrième titre de l'Afrique du Sud → Stade de France : la finale s'y joue
    (12211, 534, 'lie'),  # Le rugby à 7 aux Jeux olympiques → Jeux d'été de Rio 2016
    # Lot 12 (5 décembre 2026) : monnaie, sports nautiques, grands stades, légendes
    (19823, 6441, 'lie'),  # Création de la Banque de France → Napoléon Ier : voulue par Bonaparte
    (19824, 6441, 'lie'),  # Le franc germinal → Napoléon Ier : créé sous le Consulat
    (19814, 19821, 'lie'),  # Le thaler → Le dollar américain : il lui donne son nom
    (19822, 1467, 'lie'),  # L'accord de Buttonwood → Jeudi noir à Wall Street : la Bourse de New York qu'il fonde
    (19831, 1465, 'lie'),  # La Réserve fédérale → Panique de 1907 : créée après elle
    (19830, 658, 'lie'),  # L'indice Dow Jones → The Wall Street Journal : même fondateur, Charles Dow
    (19837, 19847, 'lie'),  # Le GATT → L'Organisation mondiale du commerce : elle le remplace
    (19844, 11622, 'lie'),  # Le Système monétaire européen → L'euro : l'écu, son ancêtre
    (19817, 19809, 'lie'),  # Premiers billets en Europe → Premiers billets de banque en Chine
    (13403, 13410, 'lie'),  # Duke Kahanamoku → Le surf aux Jeux olympiques : il le réclamait
    (13410, 536, 'lie'),  # Le surf aux Jeux olympiques → Jeux d'été de Tokyo 2020
    (13411, 538, 'lie'),  # Le surf à Teahupo'o → Jeux d'été de Paris 2024
    (16132, 486, 'lie'),  # Le water-polo aux Jeux → Jeux d'été de Paris 1900
    (13404, 489, 'lie'),  # Premières épreuves de natation féminine → Jeux d'été de Stockholm 1912
    (16134, 498, 'lie'),  # Le canoë-kayak aux Jeux → Jeux d'été de Berlin 1936
    (16137, 518, 'lie'),  # La planche à voile aux Jeux → Jeux d'été de Los Angeles 1984
    (16138, 8532, 'lie'),  # Le tour du monde en moins de 80 jours → Jules Verne : le Trophée porte son nom
    (8401, 504, 'lie'),  # Melbourne Cricket Ground → Jeux d'été de Melbourne 1956 : stade principal
    (8413, 510, 'lie'),  # Stade Azteca → Jeux d'été de Mexico 1968 : le tournoi de football s'y joue
    (8406, 8417, 'lie'),  # Stade de Wembley → Nouveau stade de Wembley
    (8406, 500, 'lie'),  # Stade de Wembley → Jeux d'été de Londres 1948 : stade principal
    (16112, 6433, 'lie'),  # L'homme au masque de fer → Louis XIV : prisonnier de son règne
    (16119, 19033, 'lie'),  # Le Suaire de Turin daté → Datation au carbone 14
    # Lot 13 (5 décembre 2026) : liens des fiches partenaires ajoutées
    (21601, 12101, 'cree'),  # Sophocle → Œdipe roi
    (21602, 12109, 'cree'),  # Beaumarchais → Le Barbier de Séville
    (21602, 12110, 'cree'),  # Beaumarchais → Le Mariage de Figaro
    (21603, 11104, 'cree'),  # Lewis Carroll → Alice au pays des merveilles
    (21604, 10927, 'influence'),  # Maurice Leblanc → Lupin : la série reprend son héros
    (21605, 12128, 'cree'),  # Samuel Beckett → En attendant Godot
    (21606, 10906, 'influence'),  # Maurice Druon → Les Rois maudits : adaptation de ses romans
    (21606, 10804, 'cree'),  # Maurice Druon → Le Chant des partisans : il en écrit les paroles avec Kessel
    (21607, 10921, 'influence'),  # George R. R. Martin → Game of Thrones : adaptation de ses romans
    (21608, 10901, 'lie'),  # Lucille Ball → I Love Lucy : vedette de la série
    (21609, 332, 'lie'),  # Sergio Leone → Ennio Morricone : toutes les musiques de ses westerns
    (21610, 10909, 'cree'),  # David Lynch → Twin Peaks
    (21610, 13309, 'lie'),  # David Lynch → Festival de Cannes : Palme d'or 1990
    (21611, 13007, 'cree'),  # Andrew Lloyd Webber → Jesus Christ Superstar
    (21611, 13012, 'cree'),  # Andrew Lloyd Webber → Cats
    (21611, 13013, 'cree'),  # Andrew Lloyd Webber → Le Fantôme de l'Opéra
    (21612, 10913, 'lie'),  # HBO → Les Soprano
    (21612, 10914, 'lie'),  # HBO → The Wire
    (21612, 10921, 'lie'),  # HBO → Game of Thrones
    (21613, 616, 'cree'),  # Pixar → Toy Story
    (21613, 4348, 'lie'),  # Pixar → Steve Jobs : il rachète le studio en 1986
    (21614, 10922, 'lie'),  # Netflix → House of Cards
    (21614, 10925, 'lie'),  # Netflix → Stranger Things
    (21614, 10926, 'lie'),  # Netflix → La Casa de papel : succès mondial sur la plateforme
    (21614, 10927, 'lie'),  # Netflix → Lupin
    (21614, 10928, 'lie'),  # Netflix → Squid Game
    # Lot 14 (5 décembre 2026) : fiches partenaires, deuxième série, et liens des rubriques les plus vides
    (8901, 21615, 'lie'),  # Éruption de Santorin → Palais de Cnossos : elle a pu affaiblir la civilisation minoenne
    (21616, 9538, 'cree'),  # DuPont → Le nylon
    (21616, 9539, 'cree'),  # DuPont → Le Téflon
    (21616, 19745, 'cree'),  # DuPont → Le Kevlar
    (21617, 4215, 'cree'),  # Groupe SEB → Cocotte-Minute SEB
    (21617, 20742, 'lie'),  # Groupe SEB → La poêle Tefal : Tefal rachetée en 1968
    (21617, 20735, 'lie'),  # Groupe SEB → Moulinex : rachetée en 2001
    (21618, 20244, 'cree'),  # Procter & Gamble → Les couches Pampers
    (21618, 20231, 'lie'),  # Procter & Gamble → Le rasoir Gillette : Gillette rachetée en 2005
    (21618, 20240, 'lie'),  # Procter & Gamble → Le tampon Tampax : Tampax rachetée en 1997
    (21619, 20734, 'cree'),  # 3M → Le ruban adhésif transparent
    (21619, 4025, 'cree'),  # 3M → Le Post-it
    (21620, 20029, 'cree'),  # Auguste Escoffier → Le Guide culinaire
    (21621, 20041, 'courant'),  # Paul Bocuse → La nouvelle cuisine
    (21621, 20043, 'cree'),  # Paul Bocuse → Le Bocuse d'or
    (21620, 21621, 'influence'),  # Escoffier → Bocuse : la cuisine française codifiée qu'il réinvente
    (21622, 20533, 'cree'),  # Rudolf Steiner → La première école Steiner-Waldorf
    (21622, 19630, 'cree'),  # Rudolf Steiner → Naissance de la biodynamie
    (21623, 9920, 'cree'),  # Henry Dunant → Fondation de la Croix-Rouge
    (20845, 9745, 'lie'),  # Snuppy, premier chien cloné → La brebis Dolly : même technique
    (20834, 9922, 'lie'),  # Balto et la course du sérum → Sérum contre la diphtérie
    (8913, 11416, 'lie'),  # Cyclone de Bhola → Indépendance du Bangladesh : la colère contre l'aide tardive pèse dans la crise
    # Lot 15 (5 décembre 2026) : Belles voitures, avec leurs constructeurs, carrossiers et designers
    (21624, 42, 'lie'),  # Enzo Ferrari → Ferrari 166 Barchetta : l'une des premières voitures de sa marque
    (21624, 58, 'lie'),  # Enzo Ferrari → Ferrari 250 GTO
    (21624, 69, 'lie'),  # Enzo Ferrari → Ferrari Dino 206 S : nommée d'après son fils
    (21624, 4444, 'lie'),  # Enzo Ferrari → Ferrari Enzo : porte son nom
    (21625, 21624, 'rival'),  # Ferruccio Lamborghini → Enzo Ferrari
    (21625, 68, 'lie'),  # Ferruccio Lamborghini → Lamborghini Miura
    (21625, 72, 'lie'),  # Ferruccio Lamborghini → Lamborghini Marzal
    (21626, 46, 'cree'),  # Carrosserie Bertone → Bertone BAT 5
    (21626, 67, 'cree'),  # Carrosserie Bertone → Alfa Romeo Canguro
    (21626, 72, 'cree'),  # Carrosserie Bertone → Lamborghini Marzal
    (21626, 79, 'cree'),  # Carrosserie Bertone → Lancia Stratos
    (21627, 36, 'cree'),  # Carrozzeria Touring → Alfa Romeo 8C 2900
    (21627, 42, 'cree'),  # Carrozzeria Touring → Ferrari 166 Barchetta
    (21627, 45, 'cree'),  # Carrozzeria Touring → Pegaso Z-102 « Thrill »
    (21627, 41, 'cree'),  # Carrozzeria Touring → BMW 328 Mille Miglia
    (21627, 63, 'cree'),  # Carrozzeria Touring → Aston Martin DB5 : carrosserie Superleggera
    (21628, 4406, 'cree'),  # Pininfarina → Cisitalia 202
    (21628, 4410, 'cree'),  # Pininfarina → Lancia Aurelia B24 Spider
    (21628, 59, 'cree'),  # Pininfarina → Ferrari 250 GT Lusso
    (21628, 66, 'cree'),  # Pininfarina → Ferrari 275 GTB
    (21628, 73, 'cree'),  # Pininfarina → Ferrari P6
    (21628, 4422, 'cree'),  # Pininfarina → Ferrari 365 GTB/4 Daytona
    (21628, 75, 'cree'),  # Pininfarina → Ferrari Dino 246 GT
    (21629, 21626, 'lie'),  # Giorgetto Giugiaro → Carrosserie Bertone : il y débute
    (21629, 67, 'cree'),  # Giugiaro → Alfa Romeo Canguro
    (21629, 4420, 'cree'),  # Giugiaro → Maserati Ghibli
    (21629, 76, 'cree'),  # Giugiaro → Maserati Boomerang
    (21629, 4428, 'cree'),  # Giugiaro → Lotus Esprit
    (21629, 4432, 'cree'),  # Giugiaro → DeLorean DMC-12
    (21629, 31, 'cree'),  # Giugiaro → Volkswagen Golf
    (21630, 21626, 'lie'),  # Marcello Gandini → Carrosserie Bertone : il y dessine ses voitures
    (21630, 68, 'cree'),  # Gandini → Lamborghini Miura
    (21630, 72, 'cree'),  # Gandini → Lamborghini Marzal
    (21630, 77, 'cree'),  # Gandini → Lamborghini Countach
    (21630, 78, 'cree'),  # Gandini → Maserati Khamsin
    (21630, 79, 'cree'),  # Gandini → Lancia Stratos
    (21630, 4440, 'cree'),  # Gandini → Lamborghini Diablo
    (63, 4905, 'lie'),  # Aston Martin DB5 → Goldfinger
    (4421, 4907, 'lie'),  # Toyota 2000GT → On ne vit que deux fois
    (4428, 4912, 'lie'),  # Lotus Esprit → L'espion qui m'aimait
    (4432, 5128, 'lie'),  # DeLorean DMC-12 → Retour vers le futur
    (65, 8307, 'lie'),  # Ford GT40 → 24 Heures du Mans : quatre victoires de 1966 à 1969
    (65, 70, 'rival'),  # Ford GT40 → Ferrari 330 P3/4 : leur duel au Mans en 1967
    (4449, 4446, 'lie'),  # Bugatti Chiron → Bugatti Veyron : elle lui succède
    (48, 4409, 'lie'),  # Jaguar XKSS → Jaguar Type D : sa version route
    (69, 75, 'lie'),  # Ferrari Dino 206 S → Dino 246 GT
    (4447, 1440, 'lie'),  # Tesla Roadster → Tesla
    (40, 20026, 'lie'),  # Phantom Corsair → Le ketchup Heinz : Rust Heinz, petit-fils du fondateur
    (79, 8306, 'lie'),  # Lancia Stratos → Rallye Monte-Carlo : quatre victoires
    (4431, 8306, 'lie'),  # Audi quattro → Rallye Monte-Carlo : victoire en 1984
    (4430, 8306, 'lie'),  # Renault 5 Turbo → Rallye Monte-Carlo : victoire en 1981
    # Lot 16 (5 décembre 2026) : liens des 104 fiches partenaires (cinéma, presse, bande dessinée, musique)
    (21631, 5121, 'cree'),  # cinéaste → Les Dents de la mer
    (21631, 5126, 'cree'),  # cinéaste → E.T.
    (21632, 5124, 'cree'),  # cinéaste → La Guerre des étoiles
    (21633, 5120, 'cree'),  # cinéaste → Le Parrain
    (21633, 5125, 'cree'),  # cinéaste → Apocalypse Now
    (21634, 5123, 'cree'),  # cinéaste → Taxi Driver
    (21634, 5129, 'cree'),  # cinéaste → Les Affranchis
    (21635, 5133, 'cree'),  # cinéaste → Titanic
    (21635, 5137, 'cree'),  # cinéaste → Avatar
    (21636, 5131, 'cree'),  # cinéaste → Pulp Fiction
    (21637, 5136, 'cree'),  # cinéaste → The Dark Knight
    (21637, 5138, 'cree'),  # cinéaste → Inception
    (21637, 5140, 'cree'),  # cinéaste → Oppenheimer
    (21638, 5127, 'cree'),  # cinéaste → Blade Runner
    (21639, 5135, 'cree'),  # cinéaste → Le Seigneur des anneaux
    (21640, 5111, 'cree'),  # cinéaste → La vie est belle
    (21641, 5122, 'cree'),  # cinéaste → Vol au-dessus d'un nid de coucou
    (21642, 5009, 'cree'),  # cinéaste → La Belle et la Bête
    (21643, 5003, 'cree'),  # cinéaste → Napoléon
    (21644, 5019, 'cree'),  # cinéaste → Les Parapluies de Cherbourg
    (21645, 5021, 'cree'),  # cinéaste → Un homme et une femme
    (21646, 5028, 'cree'),  # cinéaste → Au revoir les enfants
    (21647, 5029, 'cree'),  # cinéaste → Le Grand Bleu
    (21648, 5034, 'cree'),  # cinéaste → Amélie Poulain
    (21649, 5013, 'cree'),  # cinéaste → Et Dieu… créa la femme
    (21650, 5037, 'cree'),  # cinéaste → The Artist
    (21631, 21680, 'cree'),  # Spielberg → DreamWorks : il le cofonde
    (21632, 21613, 'lie'),  # George Lucas → Pixar : né de son atelier d'images de synthèse
    (5133, 1207, 'lie'),  # Titanic, le film → Naufrage du Titanic
    (21649, 21651, 'lie'),  # Roger Vadim → Brigitte Bardot : époux, il la révèle
    (21651, 5013, 'lie'),  # Bardot → joue dans le film
    (21652, 5019, 'lie'),  # Deneuve → joue dans le film
    (21653, 5024, 'lie'),  # Depardieu → joue dans le film
    (21653, 5030, 'lie'),  # Depardieu → joue dans le film
    (21654, 5029, 'lie'),  # Jean Reno → joue dans le film
    (21654, 5031, 'lie'),  # Jean Reno → joue dans le film
    (21655, 5031, 'lie'),  # Clavier → joue dans le film
    (21655, 5026, 'lie'),  # Clavier → joue dans le film
    (21656, 5036, 'lie'),  # Omar Sy → joue dans le film
    (21656, 10927, 'lie'),  # Omar Sy → joue dans le film
    (21657, 5034, 'lie'),  # Audrey Tautou → joue dans le film
    (21658, 5037, 'lie'),  # Dujardin → joue dans le film
    (21659, 5123, 'lie'),  # De Niro → joue dans le film
    (21659, 5129, 'lie'),  # De Niro → joue dans le film
    (21660, 5120, 'lie'),  # Al Pacino → joue dans le film
    (14417, 5120, 'lie'),  # Marlon Brando → joue dans le film
    (14417, 5125, 'lie'),  # Marlon Brando → joue dans le film
    (14417, 12125, 'lie'),  # Marlon Brando → joue dans le film
    (21662, 5122, 'lie'),  # Jack Nicholson → joue dans le film
    (21663, 5132, 'lie'),  # Tom Hanks → joue dans le film
    (21663, 616, 'lie'),  # Tom Hanks → joue dans le film
    (21664, 5107, 'lie'),  # Judy Garland → joue dans le film
    (21665, 5112, 'lie'),  # Gene Kelly → joue dans le film
    (21666, 5111, 'lie'),  # James Stewart → joue dans le film
    (21666, 5114, 'lie'),  # James Stewart → joue dans le film
    (21667, 5130, 'lie'),  # Jodie Foster → joue dans le film
    (21667, 5123, 'lie'),  # Jodie Foster → joue dans le film
    (21668, 5130, 'lie'),  # Anthony Hopkins → joue dans le film
    (21669, 4911, 'lie'),  # Christopher Lee → joue dans le film
    (21669, 5135, 'lie'),  # Christopher Lee → joue dans le film
    (21670, 4903, 'lie'),  # Sean Connery → joue dans le film
    (21670, 4904, 'lie'),  # Sean Connery → joue dans le film
    (21670, 4905, 'lie'),  # Sean Connery → joue dans le film
    (21670, 4906, 'lie'),  # Sean Connery → joue dans le film
    (21670, 4907, 'lie'),  # Sean Connery → joue dans le film
    (21670, 4909, 'lie'),  # Sean Connery → joue dans le film
    (21671, 4908, 'lie'),  # George Lazenby → joue dans le film
    (21672, 4910, 'lie'),  # Roger Moore → joue dans le film
    (21672, 4911, 'lie'),  # Roger Moore → joue dans le film
    (21672, 4912, 'lie'),  # Roger Moore → joue dans le film
    (21672, 4913, 'lie'),  # Roger Moore → joue dans le film
    (21672, 4914, 'lie'),  # Roger Moore → joue dans le film
    (21672, 4915, 'lie'),  # Roger Moore → joue dans le film
    (21672, 4916, 'lie'),  # Roger Moore → joue dans le film
    (21673, 4917, 'lie'),  # Timothy Dalton → joue dans le film
    (21673, 4918, 'lie'),  # Timothy Dalton → joue dans le film
    (21674, 4919, 'lie'),  # Pierce Brosnan → joue dans le film
    (21674, 4920, 'lie'),  # Pierce Brosnan → joue dans le film
    (21674, 4921, 'lie'),  # Pierce Brosnan → joue dans le film
    (21674, 4922, 'lie'),  # Pierce Brosnan → joue dans le film
    (21675, 4923, 'lie'),  # Daniel Craig → joue dans le film
    (21675, 4924, 'lie'),  # Daniel Craig → joue dans le film
    (21675, 4925, 'lie'),  # Daniel Craig → joue dans le film
    (21675, 4926, 'lie'),  # Daniel Craig → joue dans le film
    (21675, 4927, 'lie'),  # Daniel Craig → joue dans le film
    (21676, 4921, 'lie'),  # Sophie Marceau → joue dans le film
    (21657, 7109, 'lie'),  # Audrey Tautou → Coco Chanel : elle la joue dans Coco avant Chanel
    (21634, 21659, 'lie'),  # Scorsese → De Niro : une dizaine de films ensemble
    (21677, 5103, 'lie'),  # Warner Bros. → film du studio
    (21677, 5134, 'lie'),  # Warner Bros. → film du studio
    (21677, 5136, 'lie'),  # Warner Bros. → film du studio
    (21677, 5138, 'lie'),  # Warner Bros. → film du studio
    (21677, 582, 'lie'),  # Warner Bros. → Chuck Jones : les Looney Tunes
    (21677, 581, 'lie'),  # Warner Bros. → Tex Avery
    (21678, 5107, 'lie'),  # Metro-Goldwyn-Mayer → film du studio
    (21678, 5112, 'lie'),  # Metro-Goldwyn-Mayer → film du studio
    (21678, 5116, 'lie'),  # Metro-Goldwyn-Mayer → film du studio
    (21678, 581, 'lie'),  # MGM → Tex Avery : Droopy
    (21679, 579, 'lie'),  # The Walt Disney Company → Walt Disney : son fondateur
    (21679, 594, 'lie'),  # The Walt Disney Company → film ou parc du groupe
    (21679, 610, 'lie'),  # The Walt Disney Company → film ou parc du groupe
    (21679, 612, 'lie'),  # The Walt Disney Company → film ou parc du groupe
    (21679, 613, 'lie'),  # The Walt Disney Company → film ou parc du groupe
    (21679, 625, 'lie'),  # The Walt Disney Company → film ou parc du groupe
    (21679, 626, 'lie'),  # The Walt Disney Company → film ou parc du groupe
    (21679, 627, 'lie'),  # The Walt Disney Company → film ou parc du groupe
    (21679, 21613, 'lie'),  # Disney → Pixar : rachat en 2006
    (21679, 21681, 'lie'),  # Disney → Marvel : rachat en 2009
    (21680, 620, 'cree'),  # DreamWorks → Shrek
    (21681, 1364, 'lie'),  # Marvel Comics → Spider-Man
    (21681, 5139, 'lie'),  # Marvel → Avengers: Endgame
    (21682, 1353, 'lie'),  # DC Comics → série de l'éditeur
    (21682, 1355, 'lie'),  # DC Comics → série de l'éditeur
    (21682, 1382, 'lie'),  # DC Comics → série de l'éditeur
    (21682, 21681, 'rival'),  # DC Comics → Marvel Comics
    (21683, 5029, 'lie'),  # Gaumont → film produit ou distribué
    (21683, 5031, 'lie'),  # Gaumont → film produit ou distribué
    (21683, 5036, 'lie'),  # Gaumont → film produit ou distribué
    (21684, 20425, 'cree'),  # Mattel → La poupée Barbie
    (1414, 1011, 'cree'),  # Boeing → avion de la marque
    (1414, 1023, 'cree'),  # Boeing → avion de la marque
    (1414, 1025, 'cree'),  # Boeing → avion de la marque
    (1414, 1028, 'cree'),  # Boeing → avion de la marque
    (1414, 1031, 'cree'),  # Boeing → avion de la marque
    (1414, 1037, 'cree'),  # Boeing → avion de la marque
    (21686, 1023, 'lie'),  # Pan Am → premier client du Boeing 707
    (21686, 1031, 'lie'),  # Pan Am → premier client du Boeing 747
    (21686, 1014, 'lie'),  # Pan Am → ses hydravions Clipper
    (21686, 4820, 'lie'),  # Pan Am → la Rolex GMT-Master conçue pour ses pilotes
    (21687, 1206, 'lie'),  # White Star Line → Olympic
    (21687, 1207, 'lie'),  # White Star Line → Naufrage du Titanic
    (21688, 13305, 'lie'),  # Pulitzer → Prix Pulitzer : créés par son legs
    (21688, 1345, 'lie'),  # Pulitzer → The Yellow Kid : dans son New York World
    (21688, 20416, 'lie'),  # Pulitzer → Les mots croisés : parus dans son New York World
    (21689, 21688, 'rival'),  # Hearst → Pulitzer
    (21689, 5109, 'influence'),  # Hearst → Citizen Kane
    (21689, 1345, 'lie'),  # Hearst → The Yellow Kid : il débauche Outcault
    (21690, 659, 'cree'),  # Lord Northcliffe → Daily Mail
    (21690, 636, 'lie'),  # Lord Northcliffe → The Times : il le rachète en 1908
    (21691, 668, 'cree'),  # Henry Luce → Time
    (21692, 672, 'cree'),  # Beuve-Méry → Le Monde
    (21693, 671, 'lie'),  # Lazareff → France-Soir
    (21694, 677, 'cree'),  # Françoise Giroud → L'Express
    (21695, 677, 'cree'),  # Servan-Schreiber → L'Express
    (21696, 675, 'cree'),  # Prouvost → Paris Match
    (21697, 674, 'cree'),  # Augstein → Der Spiegel
    (21698, 684, 'cree'),  # Plenel → Mediapart
    (21698, 672, 'lie'),  # Plenel → Le Monde : directeur de la rédaction
    (21699, 1362, 'cree'),  # Goscinny → Astérix
    (21699, 1357, 'lie'),  # Goscinny → Lucky Luke : scénariste
    (21699, 11121, 'cree'),  # Goscinny → Le Petit Nicolas
    (21699, 1361, 'cree'),  # Goscinny → Pilote : cofondateur
    (21699, 1311, 'lie'),  # Goscinny → Uderzo
    (21700, 1364, 'cree'),  # Stan Lee → Spider-Man
    (21700, 21681, 'lie'),  # Stan Lee → Marvel
    (21729, 1364, 'cree'),  # Steve Ditko → Spider-Man
    (21701, 1355, 'cree'),  # Bob Kane → Batman
    (21730, 1355, 'cree'),  # Bill Finger → Batman
    (21702, 1373, 'cree'),  # Van Hamme → Thorgal
    (21702, 1379, 'cree'),  # Van Hamme → XIII
    (21703, 1382, 'cree'),  # Alan Moore → Watchmen
    (21704, 1377, 'cree'),  # Geluck → Le Chat
    (1377, 657, 'lie'),  # Le Chat → Le Soir : il y naît
    (21705, 1363, 'cree'),  # Roba → Boule et Bill
    (1363, 1354, 'lie'),  # Boule et Bill → Spirou : publiés dans le journal
    (21706, 1345, 'cree'),  # Outcault → The Yellow Kid
    (21707, 1348, 'cree'),  # Forton → Les Pieds Nickelés
    (21708, 1375, 'cree'),  # Binet → Les Bidochon
    (21709, 1385, 'cree'),  # Kishimoto → Naruto (manga)
    (21709, 1282, 'influence'),  # Kishimoto → Naruto (série)
    (21710, 1389, 'cree'),  # Isayama → L'Attaque des Titans (manga)
    (21710, 1285, 'influence'),  # Isayama → L'Attaque des Titans (série)
    (21711, 1276, 'influence'),  # Takeuchi → Sailor Moon
    (21712, 611, 'cree'),  # Groening → Les Simpson
    (21713, 1273, 'lie'),  # Dorothée → Club Dorothée
    (21713, 605, 'lie'),  # Dorothée → Goldorak : diffusé dans Récré A2
    (21714, 10904, 'cree'),  # Roddenberry → Star Trek
    (21715, 5030, 'influence'),  # Rostand → Cyrano de Bergerac, le film
    (21716, 5107, 'influence'),  # Baum → Le Magicien d'Oz
    (21717, 5116, 'influence'),  # Lew Wallace → Ben-Hur
    (21718, 5127, 'influence'),  # Philip K. Dick → Blade Runner
    (21719, 5120, 'influence'),  # Mario Puzo → Le Parrain
    (21720, 5125, 'influence'),  # Conrad → Apocalypse Now : d'après Au cœur des ténèbres
    (9138, 5135, 'influence'),  # Tolkien → Le Seigneur des anneaux, le film
    (12103, 5118, 'influence'),  # Roméo et Juliette → West Side Story
    (330, 5118, 'cree'),  # Bernstein → West Side Story : la musique
    (21721, 267, 'lie'),  # Morrison → The Doors
    (21722, 280, 'lie'),  # Cobain → Nirvana
    (21723, 274, 'lie'),  # Sting → The Police
    (21731, 266, 'lie'),  # Roger Waters → Pink Floyd
    (21732, 276, 'lie'),  # Robert Smith → The Cure
    (21733, 282, 'lie'),  # Chris Martin → Coldplay
    (21734, 277, 'lie'),  # Catherine Ringer → Les Rita Mitsouko
    (21735, 278, 'lie'),  # Nicola Sirkis → Indochine
    (21736, 272, 'lie'),  # Jean-Louis Aubert → Téléphone
    (21722, 10128, 'courant'),  # Kurt Cobain → Le grunge
    (21726, 202, 'lie'),  # Les Trois Ténors → l'un des trois
    (21726, 21724, 'lie'),  # Les Trois Ténors → l'un des trois
    (21726, 21725, 'lie'),  # Les Trois Ténors → l'un des trois
    (21726, 20205, 'lie'),  # Les Trois Ténors → Thermes de Caracalla : premier concert
    (21727, 20028, 'cree'),  # Kellogg → Les corn flakes
    (21728, 20741, 'cree'),  # Hachette → Le Livre de Poche
    # Lot 17 (5 décembre 2026) : liens des 117 fiches partenaires du troisième lot (savants, inventeurs, entrepreneurs, auteurs)
    (21737, 9509, 'cree'),  # Joseph Black → Le gaz carbonique
    (21738, 9517, 'cree'),  # Bernard Courtois → Découverte de l'iode
    (21739, 9522, 'cree'),  # Justus von Liebig → Liebig et les engrais
    (21740, 9524, 'cree'),  # William Perkin → La mauvéine, premier colorant de synthèse
    (21741, 9526, 'cree'),  # August Kekulé → Structure du benzène
    (21742, 9528, 'cree'),  # Adolf von Baeyer → Synthèse de l'indigo
    (21743, 9531, 'cree'),  # William Ramsay → Découverte de l'argon
    (21744, 9531, 'cree'),  # Lord Rayleigh → Découverte de l'argon
    (21745, 9533, 'cree'),  # Mikhaïl Tswett → La chromatographie
    (21746, 9537, 'cree'),  # Gilbert Lewis → La liaison chimique par paires d'électrons
    (21747, 9708, 'cree'),  # Francesco Redi → Redi et les asticots
    (21748, 9716, 'cree'),  # William Buckland → Premier dinosaure nommé
    (21749, 9724, 'cree'),  # Ernst Haeckel → Le mot « écologie »
    (21750, 9725, 'cree'),  # Friedrich Miescher → Découverte de l'ADN
    (21751, 9732, 'cree'),  # Oswald Avery → L'ADN porte l'hérédité
    (21752, 9736, 'cree'),  # Marshall Nirenberg → Déchiffrement du code génétique
    (21753, 9741, 'cree'),  # Frederick Sanger → Séquençage de l'ADN
    (21754, 9742, 'cree'),  # Kary Mullis → La PCR
    (21755, 9743, 'cree'),  # Alec Jeffreys → Empreinte génétique
    (21756, 9914, 'cree'),  # James Lind → Lind et le scorbut
    (21757, 9915, 'cree'),  # Philippe Pinel → Pinel et les malades mentaux
    (21758, 9916, 'cree'),  # Friedrich Sertürner → Isolement de la morphine
    (21759, 9918, 'cree'),  # William Morton → L'anesthésie à l'éther
    (21760, 9924, 'cree'),  # Karl Landsteiner → Les groupes sanguins
    (21761, 9925, 'cree'),  # Willem Einthoven → L'électrocardiogramme
    (21762, 9929, 'cree'),  # Hans Berger → L'électroencéphalogramme
    (21763, 9932, 'cree'),  # John Gibbon → Machine cœur-poumon
    (21764, 9938, 'cree'),  # Godfrey Hounsfield → Premier scanner
    (21765, 9939, 'cree'),  # Bernard Kouchner → Création de Médecins sans frontières
    (21766, 9942, 'cree'),  # René Frydman → Amandine, premier bébé-éprouvette français
    (21767, 9942, 'cree'),  # Jacques Testart → Amandine, premier bébé-éprouvette français
    (21768, 9737, 'lie'),  # Institut Pasteur → L'opéron de Jacob et Monod
    (21769, 19003, 'cree'),  # Georg Agricola → De re metallica
    (21770, 19007, 'cree'),  # George Hadley → Hadley explique les alizés
    (21771, 19011, 'cree'),  # James Hutton → Hutton et le temps profond
    (21772, 19013, 'cree'),  # William Smith → Première carte géologique d'un pays
    (21773, 19018, 'cree'),  # Matthew Maury → Maury cartographie les océans
    (21774, 19023, 'cree'),  # John Milne → Le sismographe de Milne
    (21775, 19030, 'cree'),  # Charles Richter → Échelle de Richter
    (21776, 19040, 'cree'),  # Charles Keeling → La courbe de Keeling
    (21777, 19042, 'cree'),  # Edward Lorenz → L'effet papillon
    (21778, 19050, 'cree'),  # Paul Crutzen → L'Anthropocène
    (21779, 19029, 'cree'),  # Charles Fabry → La couche d'ozone
    (21780, 9404, 'cree'),  # Aristarque de Samos → Aristarque : le Soleil au centre
    (21781, 9424, 'cree'),  # Giuseppe Piazzi → Découverte de Cérès
    (21782, 9426, 'cree'),  # Friedrich Bessel → Première distance d'une étoile
    (21783, 9436, 'cree'),  # Clyde Tombaugh → Découverte de Pluton
    (21784, 9437, 'cree'),  # Karl Jansky → Naissance de la radioastronomie
    (21785, 9440, 'cree'),  # Jocelyn Bell → Découverte des pulsars
    (21786, 9425, 'cree'),  # Jean-Baptiste Biot → Chute de météorites à L'Aigle
    (21787, 19813, 'cree'),  # Luca Pacioli → La comptabilité en partie double
    (21788, 9319, 'cree'),  # Robert Recorde → Le signe =
    (21789, 19305, 'cree'),  # Jacques Charles → Le ballon à hydrogène de Charles
    (21790, 19306, 'cree'),  # Jean-Pierre Blanchard → La Manche en ballon
    (21791, 19307, 'cree'),  # André-Jacques Garnerin → Premier saut en parachute
    (21792, 19309, 'cree'),  # George Cayley → Le planeur de Cayley
    (21793, 19310, 'cree'),  # Otto Lilienthal → Les planeurs de Lilienthal
    (21794, 19312, 'cree'),  # Paul Cornu → Premier vol en hélicoptère
    (21795, 19321, 'cree'),  # Charles Kingsford Smith → Première traversée du Pacifique
    (21796, 19508, 'cree'),  # Paul Julius Reuter → Les pigeons de Reuter
    (21797, 19518, 'cree'),  # Almon Strowger → Le téléphone automatique
    (21798, 19521, 'cree'),  # Reginald Fessenden → Première émission de voix et de musique
    (21799, 19522, 'cree'),  # Édouard Belin → Le bélinographe
    (21800, 19723, 'cree'),  # Henry Cort → Le puddlage
    (21801, 19724, 'cree'),  # Joseph Aspdin → Le ciment Portland
    (21802, 19729, 'cree'),  # Pierre-Émile Martin → Le four Martin
    (21803, 19732, 'cree'),  # Sidney Gilchrist Thomas → Le procédé Thomas
    (21804, 19736, 'cree'),  # Harry Brearley → L'acier inoxydable
    (21805, 19737, 'cree'),  # Jan Czochralski → Le silicium monocristallin
    (21806, 4019, 'cree'),  # Leo Baekeland → La bakélite
    (21807, 4020, 'cree'),  # Gideon Sundback → La fermeture éclair
    (21808, 4023, 'cree'),  # Theodore Maiman → Le laser
    (21809, 4010, 'cree'),  # Daniel Gabriel Fahrenheit → Le thermomètre à mercure
    (21810, 4009, 'cree'),  # Bartolomeo Cristofori → Le piano
    (21811, 19640, 'cree'),  # Norman Borlaug → La révolution verte en Inde
    (21812, 19833, 'cree'),  # Charles Ponzi → La pyramide de Ponzi
    (21813, 19845, 'cree'),  # Muhammad Yunus → La Grameen Bank
    (21814, 19832, 'cree'),  # Joseph Caillaux → L'impôt sur le revenu en France
    (21815, 19840, 'cree'),  # Maurice Lauré → La TVA
    (21816, 1422, 'cree'),  # Ingvar Kamprad → IKEA
    (21817, 1424, 'lie'),  # Ray Kroc → McDonald's
    (21818, 1412, 'cree'),  # Eugène Schueller → L'Oréal
    (21819, 1428, 'cree'),  # Robert Noyce → Intel
    (21820, 1428, 'cree'),  # Gordon Moore → Intel
    (21821, 1415, 'cree'),  # Isaac Carasso → Danone
    (21822, 4127, 'cree'),  # Verner Panton → Chaise Panton
    (21823, 5305, 'cree'),  # Levi Strauss → Le jean breveté
    (21824, 5312, 'cree'),  # Louis Réard → Le bikini
    (21825, 5303, 'courant'),  # George Brummell → Le dandysme
    (21826, 7208, 'courant'),  # Amelia Bloomer → Mouvement pour la réforme vestimentaire
    (21827, 19212, 'cree'),  # Thomas Cook → Le premier voyage organisé
    (21828, 19231, 'cree'),  # Zhan Tianyou → Ligne Pékin–Zhangjiakou
    (21829, 11107, 'cree'),  # Carlo Collodi → Pinocchio
    (21830, 11111, 'cree'),  # J. M. Barrie → Peter Pan
    (21831, 11112, 'cree'),  # Selma Lagerlöf → Le Merveilleux Voyage de Nils Holgersson
    (21832, 11118, 'cree'),  # Astrid Lindgren → Fifi Brindacier
    (21833, 11123, 'cree'),  # Roald Dahl → Charlie et la Chocolaterie
    (21834, 11119, 'cree'),  # C. S. Lewis → Le Lion, la Sorcière blanche et l'Armoire magique
    (21835, 11116, 'cree'),  # Enid Blyton → Le Club des Cinq
    (21836, 11114, 'cree'),  # Jean de Brunhoff → Babar
    (21837, 11122, 'cree'),  # Maurice Sendak → Max et les Maximonstres
    (21838, 11227, 'cree'),  # Bram Stoker → Dracula
    (21839, 11212, 'cree'),  # Daniel Defoe → Robinson Crusoé
    (21840, 11213, 'cree'),  # Jonathan Swift → Les Voyages de Gulliver
    (21841, 11211, 'cree'),  # Antoine Galland → Les Mille et Une Nuits en français
    (21842, 12126, 'cree'),  # Arthur Miller → Mort d'un commis voyageur
    (21843, 12116, 'cree'),  # Alfred Jarry → Ubu roi
    (21844, 12120, 'lie'),  # Louis Jouvet → Knock
    (21845, 13702, 'cree'),  # Jean Vilar → Première « Semaine d'art » à Avignon
    (21846, 485, 'cree'),  # Pierre de Coubertin → Jeux d'été d'Athènes 1896
    (21847, 16223, 'cree'),  # Henri Desgrange → Premier record de l'heure
    (21848, 8314, 'cree'),  # Thierry Sabine → Premier Paris-Dakar
    (21849, 10803, 'cree'),  # Eugène Pottier → L'Internationale
    (21850, 10803, 'cree'),  # Pierre Degeyter → L'Internationale
    (21851, 11013, 'cree'),  # Elias Lönnrot → Le Kalevala
    (21852, 10323, 'cree'),  # Stamford Raffles → Fondation de Singapour
    (21853, 15615, 'lie'),  # Bernadette Soubirous → Les apparitions de Lourdes
    (21768, 7037, 'lie'),  # Institut Pasteur → Louis Pasteur : son fondateur
    (21744, 21743, 'lie'),  # Rayleigh → Ramsay : l'argon découvert ensemble
    (21834, 9138, 'lie'),  # C. S. Lewis → Tolkien : amis à Oxford
    (21787, 138, 'lie'),  # Pacioli → Léonard de Vinci : Léonard illustre son livre sur la divine proportion
    (21846, 16201, 'lie'),  # Coubertin → Premier championnat de France de rugby : il en est l'arbitre
    (21846, 492, 'lie'),  # Coubertin → Jeux de Paris 1924 : ses derniers Jeux comme président
    (21849, 1550, 'lie'),  # Eugène Pottier → Commune de Paris : il en est élu
    (21849, 21850, 'lie'),  # Pottier → Degeyter : paroles et musique de L'Internationale
    (21819, 21820, 'lie'),  # Noyce → Moore : cofondateurs d'Intel
    (21767, 21766, 'lie'),  # Testart → Frydman : Amandine
    (21847, 8103, 'cree'),  # Henri Desgrange → Premier Tour de France
    # Lot 18 (5 décembre 2026) : liens des 111 fiches partenaires du quatrième lot
    (21854, 5004, 'cree'),  # Jean Vigo → L'Atalante
    (21855, 5032, 'cree'),  # Mathieu Kassovitz → La Haine
    (21856, 5033, 'cree'),  # Francis Veber → Le Dîner de cons
    (21857, 5033, 'lie'),  # Jacques Villeret → Le Dîner de cons
    (21858, 5033, 'lie'),  # Thierry Lhermitte → Le Dîner de cons
    (21858, 5026, 'lie'),  # Thierry Lhermitte → Le père Noël est une ordure
    (21859, 5035, 'cree'),  # Dany Boon → Bienvenue chez les Ch'tis
    (21860, 5038, 'cree'),  # Julia Ducournau → Titane
    (21861, 5039, 'cree'),  # Justine Triet → Anatomie d'une chute
    (21862, 5025, 'cree'),  # Édouard Molinaro → La Cage aux folles
    (21863, 5025, 'lie'),  # Michel Serrault → La Cage aux folles
    (21864, 5024, 'cree'),  # Bertrand Blier → Les Valseuses
    (21865, 5030, 'cree'),  # Jean-Paul Rappeneau → Cyrano de Bergerac
    (21866, 5031, 'cree'),  # Jean-Marie Poiré → Les Visiteurs
    (21866, 5026, 'cree'),  # Jean-Marie Poiré → Le père Noël est une ordure
    (21867, 5036, 'cree'),  # Olivier Nakache → Intouchables
    (21868, 5036, 'cree'),  # Éric Toledano → Intouchables
    (21869, 5009, 'lie'),  # Jean Marais → La Belle et la Bête
    (21869, 21642, 'lie'),  # Jean Marais → Jean Cocteau
    (21870, 5118, 'cree'),  # Robert Wise → West Side Story
    (21870, 13004, 'lie'),  # Robert Wise → La Mélodie du bonheur
    (21870, 5109, 'lie'),  # Robert Wise → Citizen Kane
    (21871, 5116, 'cree'),  # William Wyler → Ben-Hur
    (21872, 5107, 'cree'),  # Victor Fleming → Le Magicien d'Oz
    (21873, 5130, 'cree'),  # Jonathan Demme → Le Silence des agneaux
    (21874, 5128, 'cree'),  # Robert Zemeckis → Retour vers le futur
    (21874, 5132, 'cree'),  # Robert Zemeckis → Forrest Gump
    (21875, 5105, 'cree'),  # Merian C. Cooper → King Kong
    (21876, 526, 'lie'),  # Cathy Freeman → Jeux d'été de Sydney 2000
    (21877, 521, 'lie'),  # Philippe Decouflé → Jeux d'hiver d'Albertville 1992
    (21878, 13311, 'lie'),  # Stanley Matthews → Premier Ballon d'or
    (21879, 8112, 'lie'),  # Laurent Fignon → Le Tour à huit secondes
    (21880, 8208, 'lie'),  # Don Budge → Premier Grand Chelem
    (21881, 13107, 'lie'),  # Joan Benoit → Premier marathon olympique féminin
    (21882, 16221, 'lie'),  # Charles Terront → Premier Paris-Brest-Paris
    (21883, 8414, 'cree'),  # Roger Taillibert → Parc des Princes
    (21884, 13708, 'cree'),  # Michael Eavis → Premier festival de Glastonbury
    (21885, 13706, 'cree'),  # Claude Nobs → Premier festival de jazz de Montreux
    (21886, 13712, 'cree'),  # Louis Foulquier → Premières Francofolies
    (21887, 10125, 'cree'),  # Jack Lang → Première Fête de la musique
    (21887, 6021, 'lie'),  # Jack Lang → François Mitterrand
    (21888, 10125, 'cree'),  # Maurice Fleuret → Première Fête de la musique
    (21889, 10112, 'cree'),  # Pierre Schaeffer → La musique concrète
    (21890, 10114, 'courant'),  # Antônio Carlos Jobim → La bossa nova
    (21891, 13214, 'cree'),  # Joachim Carvallo → Jardins de Villandry
    (21892, 4218, 'cree'),  # Max Miedinger → Police Helvetica
    (21893, 4208, 'cree'),  # Alfonso Bialetti → Cafetière Moka Express
    (21894, 4211, 'cree'),  # Corradino D'Ascanio → Vespa
    (21895, 4202, 'cree'),  # Karl Elsener → Couteau suisse
    (21896, 4207, 'cree'),  # George Carwardine → Lampe Anglepoise
    (21897, 4221, 'cree'),  # Edward Craven Walker → Lampe à lave
    (21898, 4217, 'cree'),  # Dieter Rams → Électrophone Braun SK 4
    (21898, 4230, 'cree'),  # Dieter Rams → Calculatrice Braun ET 66
    (21899, 4225, 'cree'),  # Ettore Sottsass → Machine à écrire Valentine
    (21900, 4226, 'cree'),  # Richard Sapper → Lampe Tizio
    (21900, 4222, 'cree'),  # Richard Sapper → Radio Cubo de Brionvega
    (21900, 4223, 'cree'),  # Richard Sapper → Téléviseur Algol
    (21900, 4224, 'cree'),  # Richard Sapper → Téléphone Grillo
    (21901, 4222, 'cree'),  # Marco Zanuso → Radio Cubo de Brionvega
    (21901, 4223, 'cree'),  # Marco Zanuso → Téléviseur Algol
    (21901, 4224, 'cree'),  # Marco Zanuso → Téléphone Grillo
    (21902, 4220, 'cree'),  # Achille Castiglioni → Lampadaire Arco
    (21903, 4205, 'cree'),  # Poul Henningsen → Lampe PH de Poul Henningsen
    (21903, 4219, 'cree'),  # Poul Henningsen → Suspension PH Artichoke
    (21904, 4214, 'cree'),  # Isamu Noguchi → Lampes Akari d'Isamu Noguchi
    (21905, 4229, 'cree'),  # Michael Graves → Bouilloire 9093 de Michael Graves
    (21906, 4231, 'cree'),  # Philippe Starck → Presse-agrumes Juicy Salif
    (21906, 4133, 'cree'),  # Philippe Starck → Chaise Louis Ghost de Philippe Starck
    (21907, 4204, 'cree'),  # Wilhelm Wagenfeld → Lampe Bauhaus de Wagenfeld
    (21907, 5520, 'lie'),  # Wilhelm Wagenfeld → Le Bauhaus
    (21908, 4116, 'cree'),  # Arne Jacobsen → Chaise Fourmi d'Arne Jacobsen
    (21908, 4118, 'cree'),  # Arne Jacobsen → Chaise Série 7 d'Arne Jacobsen
    (21908, 4122, 'cree'),  # Arne Jacobsen → Fauteuil Egg d'Arne Jacobsen
    (21908, 4123, 'cree'),  # Arne Jacobsen → Fauteuil Swan d'Arne Jacobsen
    (21909, 4115, 'cree'),  # Charles Eames → Chaises en plastique des Eames
    (21909, 4119, 'cree'),  # Charles Eames → Fauteuil Lounge Chair des Eames
    (21910, 4101, 'cree'),  # Michael Thonet → Chaise n° 14 de Thonet
    (21911, 4103, 'cree'),  # Marcel Breuer → Fauteuil Wassily de Marcel Breuer
    (21911, 4105, 'cree'),  # Marcel Breuer → Chaise Cesca de Marcel Breuer
    (21911, 5520, 'lie'),  # Marcel Breuer → Le Bauhaus
    (21912, 4320, 'cree'),  # Dennis Ritchie → Le langage C
    (21913, 4321, 'cree'),  # François Gernelle → Le Micral N
    (21914, 1439, 'cree'),  # Jack Ma → Alibaba
    (21915, 1405, 'cree'),  # Iwasaki Yatarō → Mitsubishi
    (21916, 4649, 'lie'),  # Gérard Mourou → Donna Strickland
    (21917, 19903, 'cree'),  # William Gilbert → De Magnete
    (21918, 9420, 'bati'),  # Jai Singh II → Jantar Mantar de Jaipur
    (21919, 19121, 'cree'),  # Jean-Baptiste Schwilgué → Horloge astronomique de Strasbourg
    (21920, 19410, 'cree'),  # Edmond Becquerel → L'effet photovoltaïque
    (21921, 19619, 'cree'),  # Andrew Meikle → La batteuse de Meikle
    (21922, 19626, 'cree'),  # John Froelich → Premier tracteur à essence
    (21923, 19628, 'cree'),  # Jules-Auguste Lemire → Les jardins ouvriers
    (21924, 19735, 'cree'),  # Fritz Klatte → Le PVC
    (21925, 19742, 'cree'),  # Otto Bayer → Le polyuréthane
    (21926, 19743, 'cree'),  # William Kroll → Le titane industriel
    (21927, 19745, 'cree'),  # Stephanie Kwolek → Le Kevlar
    (21927, 21616, 'lie'),  # Stephanie Kwolek → DuPont
    (21928, 20725, 'cree'),  # Hubert Booth → L'aspirateur
    (21929, 20715, 'cree'),  # Margaret Knight → Le sac en papier à fond plat
    (21930, 20713, 'cree'),  # Walter Hunt → L'épingle de sûreté
    (21931, 20719, 'cree'),  # Lewis Waterman → Le stylo-plume
    (21932, 20711, 'cree'),  # John Walker → Les allumettes
    (21933, 20231, 'cree'),  # King Camp Gillette → Le rasoir Gillette
    (21934, 20033, 'cree'),  # Clarence Birdseye → Les surgelés
    (21935, 20039, 'cree'),  # Momofuku Ando → Les nouilles instantanées
    (21936, 20025, 'cree'),  # Hippolyte Mège-Mouriès → La margarine
    (21937, 20026, 'cree'),  # Henry John Heinz → Le ketchup Heinz
    (21937, 40, 'lie'),  # Henry John Heinz → Phantom Corsair
    (21938, 20021, 'cree'),  # Jean Anthelme Brillat-Savarin → Physiologie du goût
    (21939, 20009, 'cree'),  # Lu Yu → Le Classique du thé
    (21940, 20827, 'cree'),  # Charles Cruft → Crufts
    (21940, 20824, 'lie'),  # Charles Cruft → Les biscuits pour chiens
    (21941, 20816, 'cree'),  # Claude Bourgelat → La première école vétérinaire
    (21942, 20227, 'cree'),  # Eugène Poubelle → Les poubelles
    (21943, 20218, 'cree'),  # Claude-Philibert de Rambuteau → Les vespasiennes
    (21944, 20226, 'cree'),  # Richard Wallace → Les fontaines Wallace
    (21945, 20215, 'cree'),  # Alexander Cummings → Le siphon de Cummings
    (21946, 20117, 'cree'),  # Jean-Baptiste André Godin → Le familistère de Guise
    (21947, 20122, 'cree'),  # Ebenezer Howard → La cité-jardin de Letchworth
    (21948, 20126, 'cree'),  # William Levitt → Levittown
    (21949, 20137, 'cree'),  # Minoru Yamasaki → Démolition de Pruitt-Igoe
    (21949, 3110, 'lie'),  # Minoru Yamasaki → Attentats du 11 septembre 2001
    (21950, 20123, 'cree'),  # Louis Loucheur → Loi Loucheur
    (21951, 20120, 'cree'),  # Jules Siegfried → Loi Siegfried
    (21952, 20523, 'cree'),  # Firmin Marbeau → La première crèche
    (21953, 20521, 'cree'),  # Friedrich Fröbel → Le jardin d'enfants
    (21954, 20514, 'cree'),  # Jan Amos Comenius → Orbis pictus de Coménius
    (21955, 20526, 'lie'),  # Julie-Victoire Daubié → La première bachelière
    (21956, 20532, 'cree'),  # Robert Baden-Powell → Le scoutisme
    (21957, 20537, 'cree'),  # Jean Zay → L'école jusqu'à 14 ans
    (21957, 11614, 'lie'),  # Jean Zay → Le Front populaire
    (21958, 20529, 'cree'),  # Camille Sée → Les lycées de jeunes filles
    (21959, 20541, 'cree'),  # Philippe Ariès → L'Enfant et la vie familiale
    (21960, 20520, 'cree'),  # François Guizot → La loi Guizot
    (21961, 20527, 'cree'),  # Victor Duruy → La loi Duruy
    (21962, 20531, 'cree'),  # Maria Montessori → La Maison des enfants de Montessori
    (21963, 20624, 'cree'),  # Henri Fayol → L'administration selon Fayol
    (21964, 20534, 'cree'),  # Célestin Freinet → L'imprimerie de Freinet
    (21920, 4618, 'lie'),  # Edmond Becquerel → Henri Becquerel : son fils
    (21925, 1401, 'lie'),  # Otto Bayer → Bayer : chimiste du groupe, sans lien de famille
    (21867, 21868, 'lie'),  # Nakache → Toledano : ils réalisent ensemble
    (21888, 21887, 'lie'),  # Fleuret → Jack Lang : il imagine la fête avec lui
    # Lot 19 (5 décembre 2026) : 105 œuvres des personnes restées seules, et liens directs entre fiches existantes
    (21965, 8504, 'cree'),  # Le Dit du Genji → Murasaki Shikibu
    (21966, 8508, 'cree'),  # Le Testament de Villon → François Villon
    (21967, 8516, 'cree'),  # La Princesse de Clèves → Madame de La Fayette
    (21968, 9122, 'cree'),  # Jane Eyre → Charlotte Brontë
    (21969, 8533, 'cree'),  # Les Aventures de Tom Sawyer → Mark Twain
    (21970, 8533, 'cree'),  # Les Aventures de Huckleberry Finn → Mark Twain
    (21971, 14903, 'cree'),  # Le Temps de l'innocence → Edith Wharton
    (21972, 14905, 'cree'),  # Les Faux-Monnayeurs → André Gide
    (21973, 14908, 'cree'),  # Siddhartha → Hermann Hesse
    (21974, 14908, 'cree'),  # Le Loup des steppes → Hermann Hesse
    (21975, 8541, 'cree'),  # Mrs Dalloway → Virginia Woolf
    (21976, 14911, 'cree'),  # Le Maître et Marguerite → Mikhaïl Boulgakov
    (21977, 14919, 'cree'),  # Lolita → Vladimir Nabokov
    (21978, 14917, 'cree'),  # Pays de neige → Yasunari Kawabata
    (21979, 14918, 'cree'),  # Fictions → Jorge Luis Borges
    (21980, 14922, 'cree'),  # Les Raisins de la colère → John Steinbeck
    (21980, 1468, 'lie'),  # Les Raisins de la colère → Grande Dépression
    (21981, 8547, 'cree'),  # Mémoires d'Hadrien → Marguerite Yourcenar
    (21981, 16004, 'lie'),  # Mémoires d'Hadrien → Hadrien
    (21982, 14923, 'cree'),  # L'Archipel du Goulag → Alexandre Soljenitsyne
    (21983, 14930, 'cree'),  # Le Nom de la rose → Umberto Eco
    (21984, 14929, 'cree'),  # L'Insoutenable Légèreté de l'être → Milan Kundera
    (21984, 1569, 'lie'),  # L'Insoutenable Légèreté de l'être → Printemps de Prague
    (21985, 8551, 'cree'),  # Le monde s'effondre → Chinua Achebe
    (21986, 8552, 'cree'),  # Beloved → Toni Morrison
    (21987, 14932, 'cree'),  # Bonjour tristesse → Françoise Sagan
    (21988, 14934, 'cree'),  # La Disparition → Georges Perec
    (21989, 8554, 'cree'),  # Kafka sur le rivage → Haruki Murakami
    (21990, 14928, 'cree'),  # Nedjma → Kateb Yacine
    (21991, 14914, 'cree'),  # Le Hussard sur le toit → Jean Giono
    (21991, 21865, 'influence'),  # Le Hussard sur le toit → Jean-Paul Rappeneau
    (21992, 14927, 'cree'),  # Le Pavillon d'or → Yukio Mishima
    (21993, 14925, 'cree'),  # L'Aveuglement → José Saramago
    (21994, 14926, 'cree'),  # Le Baron perché → Italo Calvino
    (21995, 8539, 'cree'),  # Claudine à l'école → Colette
    (21996, 14910, 'cree'),  # Le Livre de l'intranquillité → Fernando Pessoa
    (21997, 8546, 'cree'),  # Pietr-le-Letton → Georges Simenon
    (21998, 8540, 'cree'),  # Le Journal d'un fou → Lu Xun
    (21999, 9142, 'cree'),  # Impasse des deux palais → Naguib Mahfouz
    (22000, 8636, 'cree'),  # Tristes Tropiques → Claude Lévi-Strauss
    (22001, 8638, 'cree'),  # Surveiller et punir → Michel Foucault
    (22002, 9247, 'cree'),  # L'Anti-Œdipe → Gilles Deleuze
    (22002, 7041, 'lie'),  # L'Anti-Œdipe → Sigmund Freud
    (22003, 9227, 'cree'),  # Défense des droits de la femme → Mary Wollstonecraft
    (22004, 8610, 'cree'),  # La Muqaddima → Ibn Khaldoun
    (22005, 12611, 'cree'),  # Feuilles d'herbe → Walt Whitman
    (22006, 12615, 'cree'),  # Gitanjali → Rabindranath Tagore
    (22007, 12616, 'cree'),  # Élégies de Duino → Rainer Maria Rilke
    (22008, 12618, 'cree'),  # Requiem d'Akhmatova → Anna Akhmatova
    (22009, 12619, 'cree'),  # Liberté, poème d'Éluard → Paul Éluard
    (22010, 12623, 'cree'),  # Chant général → Pablo Neruda
    (22011, 12605, 'cree'),  # Les Regrets → Joachim du Bellay
    (22012, 12606, 'cree'),  # Les Amours de Ronsard → Pierre de Ronsard
    (22013, 12607, 'cree'),  # La Sente étroite du bout du monde → Matsuo Bashō
    (22014, 12609, 'cree'),  # Méditations poétiques → Alphonse de Lamartine
    (22015, 12608, 'cree'),  # Le Pèlerinage de Childe Harold → Lord Byron
    (22016, 8505, 'cree'),  # Le Masnavi → Rûmî
    (22017, 8507, 'cree'),  # La Cité des dames → Christine de Pizan
    (22018, 12610, 'cree'),  # Ode à un rossignol → John Keats
    (22019, 8637, 'cree'),  # La Pesanteur et la Grâce → Simone Weil
    (22020, 8630, 'cree'),  # L'Évolution créatrice → Henri Bergson
    (22021, 8627, 'cree'),  # Ou bien… ou bien → Søren Kierkegaard
    (22022, 8621, 'cree'),  # Esquisse d'un tableau historique des progrès de l'esprit humain → Condorcet
    (22023, 9246, 'cree'),  # La Méthode → Edgar Morin
    (22024, 8639, 'cree'),  # De la grammatologie → Jacques Derrida
    (22025, 15102, 'cree'),  # La Maestà de Duccio → Duccio
    (22026, 135, 'cree'),  # L'Annonciation de Fra Angelico → Fra Angelico
    (22027, 15103, 'cree'),  # La Flagellation du Christ → Piero della Francesca
    (22028, 15104, 'cree'),  # Le Christ mort → Andrea Mantegna
    (22029, 15105, 'cree'),  # Les Ambassadeurs → Hans Holbein le Jeune
    (22030, 144, 'cree'),  # L'Enterrement du comte d'Orgaz → Le Greco
    (22031, 15107, 'cree'),  # La Carrière d'un roué → William Hogarth
    (22032, 15108, 'cree'),  # Le Bénédicité → Jean Siméon Chardin
    (22033, 15115, 'cree'),  # L'Inondation à Port-Marly → Alfred Sisley
    (22034, 15121, 'cree'),  # Les Constructeurs → Fernand Léger
    (22035, 15128, 'cree'),  # Le Carnaval d'Arlequin → Joan Miró
    (22036, 15129, 'cree'),  # Autoportrait dans la Bugatti verte → Tamara de Lempicka
    (22037, 15131, 'cree'),  # Le Concert → Nicolas de Staël
    (22038, 15125, 'cree'),  # Prismes électriques → Sonia Delaunay
    (22039, 181, 'lie'),  # Musée Soulages → Pierre Soulages
    (22040, 289, 'cree'),  # Didon et Énée → Henry Purcell
    (22041, 296, 'cree'),  # Orphée et Eurydice → Christoph Willibald Gluck
    (22042, 15203, 'cree'),  # La Serva padrona → Pergolèse
    (22043, 15206, 'cree'),  # Norma → Vincenzo Bellini
    (22044, 15205, 'cree'),  # Lucia di Lammermoor → Gaetano Donizetti
    (22045, 15213, 'cree'),  # Jenůfa → Leoš Janáček
    (22046, 15224, 'cree'),  # Peter Grimes → Benjamin Britten
    (22047, 316, 'cree'),  # Peer Gynt, musique de scène → Edvard Grieg
    (22048, 5619, 'cree'),  # Migrant Mother → Dorothea Lange
    (22048, 1468, 'lie'),  # Migrant Mother → Grande Dépression
    (22049, 5647, 'cree'),  # La Petite Fille au napalm → Nick Ut
    (22049, 3026, 'lie'),  # La Petite Fille au napalm → Guerre du Viêt Nam
    (22050, 5646, 'cree'),  # La Jeune Afghane aux yeux verts → Steve McCurry
    (22051, 5634, 'cree'),  # Le Peintre de la tour Eiffel → Marc Riboud
    (22051, 359, 'lie'),  # Le Peintre de la tour Eiffel → Tour Eiffel
    (22052, 5636, 'cree'),  # The Americans → Robert Frank
    (22053, 5643, 'cree'),  # La Terre vue du ciel → Yann Arthus-Bertrand
    (22054, 184, 'lie'),  # Valentine → Maurice Chevalier
    (22055, 15302, 'lie'),  # La Java bleue → Fréhel
    (22056, 15305, 'lie'),  # Petit Papa Noël → Tino Rossi
    (22057, 15320, 'cree'),  # Milord → Georges Moustaki
    (22057, 186, 'lie'),  # Milord → Édith Piaf
    (22058, 15314, 'cree'),  # Nuit et Brouillard → Jean Ferrat
    (22058, 16334, 'lie'),  # Nuit et Brouillard → La Shoah
    (22059, 15311, 'lie'),  # Nathalie → Gilbert Bécaud
    (22060, 15314, 'cree'),  # La Montagne → Jean Ferrat
    (22061, 15329, 'cree'),  # Aline → Christophe
    (22062, 15313, 'cree'),  # Toulouse → Claude Nougaro
    (22063, 15320, 'cree'),  # Le Métèque → Georges Moustaki
    (22064, 15306, 'cree'),  # Avec le temps → Léo Ferré
    (22065, 15331, 'lie'),  # Laisse-moi t'aimer → Mike Brant
    (22066, 222, 'cree'),  # Je l'aime à mourir → Francis Cabrel
    (22067, 218, 'lie'),  # Osez Joséphine → Alain Bashung
    (22068, 226, 'lie'),  # Désenchantée → Mylène Farmer
    (22069, 12028, 'cree'),  # Fontaine Stravinsky → Jean Tinguely
    (22069, 12029, 'cree'),  # Fontaine Stravinsky → Niki de Saint Phalle
    (22069, 370, 'lie'),  # Fontaine Stravinsky → Centre Pompidou
    (9130, 11226, 'cree'),  # Arthur Conan Doyle → Une étude en rouge
    (12011, 351, 'lie'),  # François Rude → Arc de Triomphe : Le Départ des volontaires
    (12008, 348, 'lie'),  # Antoine Coysevox → Château de Versailles : statues et décors
    (12009, 8616, 'lie'),  # Houdon → Voltaire : son Voltaire assis
    (12009, 6101, 'lie'),  # Houdon → George Washington : sa statue en pied
    (12027, 13314, 'cree'),  # César → Première cérémonie des César : il dessine le trophé
    (12028, 12029, 'lie'),  # Tinguely → Niki de Saint Phalle : époux et coauteurs
    (15334, 13010, 'lie'),  # Daniel Balavoine → Starmania : il y chante SOS d'un terrien en détresse
    (5623, 21691, 'lie'),  # Margaret Bourke-White → Henry Luce : la couverture du premier Life
    (5622, 1468, 'lie'),  # Walker Evans → Grande Dépression
    (5607, 3016, 'lie'),  # Mathew Brady → Guerre de Sécession
    (15227, 5119, 'lie'),  # Ligeti → 2001, l'Odyssée de l'espace : sa musique dans le film
    (293, 15219, 'influence'),  # Bach → Villa-Lobos : les Bachianas brasileiras
    # Lot 20 (5 décembre 2026) : Disney et Pixar, informatique, œuvres de Bartók, Ricœur et Habermas
    (22070, 579, 'lie'),  # Des arbres et des fleurs → Walt Disney
    (22071, 579, 'lie'),  # Dumbo → Walt Disney
    (22072, 11104, 'influence'),  # Alice au pays des merveilles (Disney) → Alice au pays des merveilles
    (22073, 11010, 'influence'),  # Merlin l'Enchanteur → Les romans de la Table ronde
    (22074, 579, 'lie'),  # Mary Poppins → Walt Disney
    (22075, 14503, 'influence'),  # Robin des Bois (Disney) → Première mention de Robin des Bois
    (22078, 10411, 'influence'),  # Pocahontas (Disney) → Pocahontas
    (22079, 8523, 'influence'),  # Le Bossu de Notre-Dame (Disney) → Victor Hugo
    (22079, 386, 'lie'),  # Le Bossu de Notre-Dame (Disney) → Notre-Dame de Paris
    (22086, 625, 'lie'),  # La Reine des neiges II → La Reine des neiges
    (22087, 599, 'lie'),  # Walt Disney World → Ouverture de Disneyland
    (22088, 599, 'lie'),  # Tokyo Disneyland → Ouverture de Disneyland
    (22089, 21614, 'rival'),  # Disney+ → Netflix
    (22090, 21613, 'cree'),  # Monstres et Cie → Pixar
    (22091, 21613, 'cree'),  # Les Indestructibles → Pixar
    (22092, 21613, 'cree'),  # Cars → Pixar
    (22093, 21613, 'cree'),  # WALL-E → Pixar
    (22094, 21613, 'cree'),  # Là-haut → Pixar
    (22094, 13309, 'lie'),  # Là-haut → Premier Festival de Cannes
    (22095, 21613, 'cree'),  # Vice-versa → Pixar
    (22096, 21613, 'cree'),  # Coco → Pixar
    (22096, 20349, 'lie'),  # Coco → Le jour des Morts mexicain
    (22097, 591, 'cree'),  # Ub Iwerks → Steamboat Willie
    (22097, 579, 'lie'),  # Ub Iwerks → Walt Disney
    (22098, 579, 'lie'),  # Roy O. Disney → Walt Disney
    (22099, 616, 'cree'),  # John Lasseter → Toy Story
    (22099, 21613, 'lie'),  # John Lasseter → Pixar
    (22100, 21632, 'lie'),  # Rachat de Lucasfilm par Disney → George Lucas
    (22100, 5124, 'lie'),  # Rachat de Lucasfilm par Disney → La Guerre des étoiles
    (22101, 1413, 'cree'),  # Le disque dur IBM 350 → IBM
    (22105, 4342, 'influence'),  # Le langage COBOL → Grace Hopper
    (22107, 21912, 'cree'),  # Unix → Dennis Ritchie
    (22107, 4329, 'influence'),  # Unix → Linux
    (22110, 1413, 'cree'),  # La disquette → IBM
    (22111, 4326, 'influence'),  # Le Xerox Alto → Le Macintosh
    (22113, 4349, 'lie'),  # L'Altair 8800 → Bill Gates
    (22113, 1430, 'lie'),  # L'Altair 8800 → Microsoft
    (22116, 4322, 'cree'),  # Steve Wozniak → L'Apple II
    (22116, 1431, 'cree'),  # Steve Wozniak → Apple
    (22116, 4348, 'lie'),  # Steve Wozniak → Steve Jobs
    (22117, 1430, 'cree'),  # Paul Allen → Microsoft
    (22117, 4349, 'lie'),  # Paul Allen → Bill Gates
    (22120, 4329, 'influence'),  # Le projet GNU → Linux
    (22122, 4325, 'cree'),  # Vint Cerf → Internet adopte TCP/IP
    (22123, 4325, 'cree'),  # Bob Kahn → Internet adopte TCP/IP
    (22124, 1423, 'lie'),  # Le CD-ROM → Sony
    (22126, 4325, 'lie'),  # Le ver Morris → Internet adopte TCP/IP
    (22129, 4328, 'lie'),  # Mosaic → Le World Wide Web
    (22134, 1437, 'cree'),  # Larry Page → Google
    (22135, 1437, 'cree'),  # Sergey Brin → Google
    (22136, 279, 'lie'),  # Napster → Metallica
    (22138, 4318, 'lie'),  # Le virus ILOVEYOU → Le courriel et l'arobase
    (22139, 1441, 'cree'),  # Mark Zuckerberg → Facebook (Meta)
    (22140, 1437, 'lie'),  # YouTube → Google
    (22141, 1440, 'lie'),  # Twitter → Tesla
    (22142, 1436, 'cree'),  # Jeff Bezos → Amazon
    (22142, 20750, 'lie'),  # Jeff Bezos → La liseuse Kindle
    (22143, 1435, 'cree'),  # Jensen Huang → Nvidia
    (22144, 1435, 'lie'),  # AlexNet → Nvidia
    (22146, 4335, 'cree'),  # Demis Hassabis → AlphaGo bat Lee Sedol
    (22147, 4336, 'cree'),  # OpenAI → ChatGPT
    (22149, 5243, 'cree'),  # La théorie de l'information → Claude Shannon
    (22150, 20438, 'cree'),  # Alexeï Pajitnov → Tetris
    (22151, 20439, 'cree'),  # Shigeru Miyamoto → Super Mario Bros.
    (22151, 1409, 'lie'),  # Shigeru Miyamoto → Nintendo
    (22152, 20434, 'cree'),  # Toru Iwatani → Pac-Man
    (22153, 20433, 'cree'),  # Tomohiro Nishikado → Space Invaders
    (22154, 15218, 'cree'),  # Le Château de Barbe-Bleue → Béla Bartók
    (22155, 9245, 'cree'),  # Temps et récit → Paul Ricœur
    (22156, 9249, 'cree'),  # Théorie de l'agir communicationnel → Jürgen Habermas
    (22072, 579, 'lie'),  # Alice au pays des merveilles (Disney) → Walt Disney
    (22098, 22087, 'lie'),  # Roy O. Disney → Walt Disney World
    (22098, 21679, 'cree'),  # Roy O. Disney → The Walt Disney Company
    (22099, 22092, 'cree'),  # John Lasseter → Cars
    (22100, 21679, 'lie'),  # Rachat de Lucasfilm par Disney → The Walt Disney Company
    (22071, 21679, 'lie'),  # Dumbo → The Walt Disney Company
    (22073, 21679, 'lie'),  # Merlin l'Enchanteur → The Walt Disney Company
    (22075, 21679, 'lie'),  # Robin des Bois (Disney) → The Walt Disney Company
    (22076, 21679, 'lie'),  # Les Aventures de Bernard et Bianca → The Walt Disney Company
    (22077, 21679, 'lie'),  # Rox et Rouky → The Walt Disney Company
    (22080, 21679, 'lie'),  # Hercule (Disney) → The Walt Disney Company
    (22081, 21679, 'lie'),  # Mulan (Disney) → The Walt Disney Company
    (22082, 21679, 'lie'),  # Tarzan (Disney) → The Walt Disney Company
    (22083, 21679, 'lie'),  # Lilo et Stitch → The Walt Disney Company
    (22084, 21679, 'lie'),  # Raiponce → The Walt Disney Company
    (22085, 21679, 'lie'),  # Vaiana → The Walt Disney Company
    (22087, 21679, 'lie'),  # Walt Disney World → The Walt Disney Company
    (22088, 21679, 'lie'),  # Tokyo Disneyland → The Walt Disney Company
    (22089, 21679, 'lie'),  # Disney+ → The Walt Disney Company
    (22074, 21679, 'lie'),  # Mary Poppins → The Walt Disney Company
    (22070, 21679, 'lie'),  # Des arbres et des fleurs → The Walt Disney Company
    (22103, 22102, 'cree'),  # John McCarthy → La conférence de Dartmouth
    (22103, 22104, 'cree'),  # John McCarthy → Le langage Lisp
    (22106, 22113, 'lie'),  # Le langage BASIC → L'Altair 8800
    (22108, 22107, 'cree'),  # Ken Thompson → Unix
    (22108, 21912, 'lie'),  # Ken Thompson → Dennis Ritchie
    (22109, 22111, 'cree'),  # Le Xerox PARC → Le Xerox Alto
    (22109, 22112, 'cree'),  # Le Xerox PARC → Ethernet
    (22115, 22114, 'cree'),  # Seymour Cray → Le Cray-1
    (22118, 22119, 'rival'),  # Le ZX Spectrum → Le Commodore 64
    (22119, 22125, 'lie'),  # Le Commodore 64 → L'Amiga 1000
    (22121, 22120, 'cree'),  # Richard Stallman → Le projet GNU
    (22122, 22123, 'lie'),  # Vint Cerf → Bob Kahn
    (22128, 22127, 'cree'),  # Guido van Rossum → Le langage Python
    (22129, 22131, 'influence'),  # Mosaic → Netscape Navigator
    (22130, 1437, 'rival'),  # Yahoo! → Google
    (22131, 22133, 'cree'),  # Netscape Navigator → JavaScript
    (22132, 22133, 'lie'),  # Le langage Java → JavaScript
    (22134, 22135, 'lie'),  # Larry Page → Sergey Brin
    (22137, 22105, 'lie'),  # Le bug de l'an 2000 → Le langage COBOL
    (22145, 22144, 'cree'),  # Geoffrey Hinton → AlexNet
    (22148, 22147, 'cree'),  # Sam Altman → OpenAI
    (22147, 1430, 'lie'),  # OpenAI → Microsoft
    (22111, 4348, 'lie'),  # Le Xerox Alto → Steve Jobs
    # Lot 21 (5 décembre 2026) : sculptures et chansons du monde, nouvelles rubriques
    (22157, 12002, 'cree'),  # L'Aphrodite de Cnide → Praxitèle
    (22158, 12003, 'cree'),  # Le retable de Veit Stoss → Veit Stoss
    (22159, 12007, 'cree'),  # La fontaine des Innocents → Jean Goujon
    (22160, 140, 'cree'),  # La Pietà de Michel-Ange → Michel-Ange
    (22160, 422, 'conserve'),  # La Pietà de Michel-Ange → Basilique Saint-Pierre de Rome
    (22161, 140, 'cree'),  # Le David de Michel-Ange → Michel-Ange
    (22162, 96, 'cree'),  # L'Extase de sainte Thérèse → Gian Lorenzo Bernini (le Bernin)
    (22163, 12014, 'cree'),  # Le Penseur → Auguste Rodin
    (22164, 12017, 'cree'),  # La Valse de Camille Claudel → Camille Claudel
    (22165, 12014, 'cree'),  # Les Bourgeois de Calais → Auguste Rodin
    (22166, 12016, 'cree'),  # La Méditerranée de Maillol → Aristide Maillol
    (22168, 12020, 'cree'),  # The Harp → Augusta Savage
    (22169, 12024, 'cree'),  # L'Orage de Germaine Richier → Germaine Richier
    (22170, 12021, 'cree'),  # La Figure couchée de l'Unesco → Henry Moore
    (22171, 12023, 'cree'),  # L'Homme qui marche → Alberto Giacometti
    (22172, 12025, 'cree'),  # Single Form → Barbara Hepworth
    (22173, 12022, 'cree'),  # Flamingo → Alexander Calder
    (22174, 12026, 'cree'),  # Maman → Louise Bourgeois
    (22174, 10616, 'lie'),  # Maman → Tate Modern
    (22175, 12030, 'lie'),  # Ousmane Sow sur le pont des Arts → Ousmane Sow
    (22176, 10606, 'conserve'),  # La Vénus de Milo → Musée du Louvre
    (22177, 10606, 'conserve'),  # La Victoire de Samothrace → Musée du Louvre
    (22178, 483, 'lie'),  # Le Discobole → Jeux antiques d'Olympie
    (22179, 140, 'lie'),  # Le groupe du Laocoon → Michel-Ange
    (22180, 10402, 'lie'),  # Le buste de Néfertiti → Néfertiti
    (22181, 8607, 'lie'),  # La statue équestre de Marc Aurèle → Marc Aurèle
    (22181, 10601, 'conserve'),  # La statue équestre de Marc Aurèle → Musées du Capitole
    (22183, 15303, 'lie'),  # Downhearted Blues → Bessie Smith
    (22184, 15307, 'lie'),  # Mona Lisa → Nat King Cole
    (22185, 15309, 'lie'),  # Barco Negro → Amália Rodrigues
    (22186, 15312, 'lie'),  # Aye Mere Watan Ke Logo → Lata Mangeshkar
    (22187, 15316, 'cree'),  # Folsom Prison Blues → Johnny Cash
    (22188, 15315, 'cree'),  # A Change Is Gonna Come → Sam Cooke
    (22188, 8821, 'lie'),  # A Change Is Gonna Come → La marche sur Washington
    (22189, 15317, 'lie'),  # Pata Pata → Miriam Makeba
    (22190, 15318, 'cree'),  # Te recuerdo Amanda → Victor Jara
    (22191, 15319, 'cree'),  # Say It Loud – I'm Black and I'm Proud → James Brown
    (22192, 15322, 'lie'),  # Gracias a la vida → Mercedes Sosa
    (22193, 15323, 'cree'),  # Peggy Sue → Buddy Holly
    (22194, 15326, 'cree'),  # What's Going On → Marvin Gaye
    (22194, 3026, 'lie'),  # What's Going On → Guerre du Viêt Nam
    (22195, 15327, 'cree'),  # (Sittin' On) The Dock of the Bay → Otis Redding
    (22196, 15321, 'cree'),  # Hallelujah → Leonard Cohen
    (22197, 225, 'lie'),  # Like a Virgin → Madonna
    (22198, 15328, 'lie'),  # Sodade → Cesária Évora
    (22199, 229, 'cree'),  # All I Want for Christmas Is You → Mariah Carey
    (22200, 231, 'cree'),  # Back to Black → Amy Winehouse
    (22201, 271, 'cree'),  # Highway to Hell → AC/DC
    (12019, 22167, 'cree'),  # Constantin Brâncuși → La Colonne sans fin
    (192, 22043, 'lie'),  # Maria Callas → Norma
    (192, 10716, 'lie'),  # Maria Callas → Tosca
    (236, 293, 'lie'),  # Pablo Casals → Jean-Sébastien Bach
    (251, 293, 'lie'),  # Glenn Gould → Jean-Sébastien Bach
    (250, 1576, 'lie'),  # Mstislav Rostropovitch → Chute du mur de Berlin
    (257, 10119, 'lie'),  # Carlos Santana → Festival de Woodstock
    # Lot 22 (5 décembre 2026) : liens seuls entre fiches existantes (mode, favorites, Premiers ministres, mouvements sociaux, chemin de fer, châteaux, arts du monde)
    (6428, 20908, 'lie'),  # Philippe II d'Espagne → Le noir de la cour d'Espagne : la mode du noir naît sous son règne
    (15006, 5301, 'lie'),  # Madame de Pompadour → La robe à la française : elle lance la robe à la française
    (20914, 9806, 'episode'),  # Les sans-culottes → La Révolution française
    (7203, 5302, 'lie'),  # Incroyables et Merveilleuses → Le style Directoire et Empire
    (7206, 5419, 'lie'),  # Mode romantique → Le romantisme : la mode suit le romantisme
    (7102, 5304, 'courant'),  # Charles Frederick Worth → La crinoline
    (7102, 5306, 'courant'),  # Charles Frederick Worth → La tournure
    (5304, 10035, 'lie'),  # La crinoline → Second Empire : mode du Second Empire
    (9614, 20917, 'influence'),  # L'estampe ukiyo-e → Le japonisme dans la mode
    (7210, 8537, 'lie'),  # Mode esthétique → Oscar Wilde : Wilde, figure du mouvement esthétique
    (5307, 5308, 'lie'),  # La Belle Époque et le corset en S → La fin du corset : le corset en S précède sa disparition
    (7106, 5310, 'courant'),  # Madeleine Vionnet → La coupe en biais des années 1930 : elle invente la coupe en biais
    (5314, 10113, 'lie'),  # Les Teddy boys → Le rock'n'roll
    (7222, 10113, 'lie'),  # Blousons noirs → Le rock'n'roll
    (7119, 5315, 'courant'),  # Pierre Cardin → L'essor du prêt-à-porter
    (7128, 5315, 'courant'),  # Yves Saint Laurent → L'essor du prêt-à-porter : Saint Laurent Rive Gauche
    (5316, 4211, 'lie'),  # Les mods → Vespa : les mods roulent en scooter
    (5320, 10119, 'lie'),  # La mode hippie → Festival de Woodstock
    (20922, 348, 'lie'),  # La bataille de Versailles → Château de Versailles : défilé au château
    (20922, 7128, 'lie'),  # La bataille de Versailles → Yves Saint Laurent : Saint Laurent y défile
    (7232, 276, 'lie'),  # Gothique → The Cure
    (215, 7233, 'influence'),  # David Bowie → New Romantics
    (7131, 7234, 'courant'),  # Ralph Lauren → Preppy
    (7126, 5324, 'courant'),  # Giorgio Armani → Les épaulettes et le power dressing
    (7135, 7242, 'courant'),  # Calvin Klein → Heroin chic : ses publicités lancent la mode
    (5328, 5329, 'lie'),  # La mode éphémère (fast fashion) → Effondrement du Rana Plaza
    (5329, 20923, 'lie'),  # Effondrement du Rana Plaza → Fashion Revolution : le mouvement naît un an après
    (20924, 5328, 'lie'),  # La seconde main en ligne → La mode éphémère (fast fashion) : alternative à la mode éphémère
    (7149, 5330, 'courant'),  # Virgil Abloh → Le streetwear de luxe
    (15001, 6420, 'lie'),  # Agnès Sorel → Charles VII : sa favorite
    (15003, 6431, 'lie'),  # Gabrielle d'Estrées → Henri IV : sa favorite
    (15005, 6433, 'lie'),  # Madame de Montespan → Louis XIV : sa favorite
    (15007, 6436, 'lie'),  # Madame du Barry → Louis XV : sa dernière favorite
    (15007, 9809, 'lie'),  # Madame du Barry → La Terreur : guillotinée en 1793
    (15008, 9809, 'lie'),  # Madame Roland → La Terreur : guillotinée en 1793
    (15009, 9112, 'lie'),  # Juliette Récamier → Chateaubriand : ami de son salon
    (13609, 13612, 'lie'),  # Coluche → Thierry Le Luron : leur faux mariage de 1985
    (9608, 10021, 'lie'),  # Le Jour de Qingming au bord de la rivière → Dynastie Song : rouleau de l'époque Song
    (9607, 10021, 'lie'),  # Fan Kuan → Dynastie Song : peintre de l'époque Song
    (9630, 530, 'lie'),  # Ai Weiwei → Jeux d'été de Pékin 2008 : conseiller pour le stade Nid d'oiseau
    (14106, 11227, 'lie'),  # Château de Bran → Dracula : château associé à Dracula, sans preuve historique
    (14104, 3006, 'lie'),  # Krak des Chevaliers → Croisades : forteresse des croisés
    (6202, 6018, 'lie'),  # Maurice Couve de Murville → Charles de Gaulle : son Premier ministre
    (6203, 6019, 'lie'),  # Jacques Chaban-Delmas → Georges Pompidou : son Premier ministre
    (6205, 6020, 'lie'),  # Raymond Barre → Valéry Giscard d'Estaing : son Premier ministre
    (6210, 6021, 'lie'),  # Pierre Bérégovoy → François Mitterrand : son Premier ministre
    (6211, 6021, 'lie'),  # Édouard Balladur → François Mitterrand : cohabitation
    (6209, 6021, 'lie'),  # Édith Cresson → François Mitterrand : son Premier ministre
    (6207, 6021, 'lie'),  # Laurent Fabius → François Mitterrand : son Premier ministre
    (6214, 6022, 'lie'),  # Jean-Pierre Raffarin → Jacques Chirac : son Premier ministre
    (6217, 8831, 'lie'),  # Jean-Marc Ayrault → Mariage pour tous en France : loi votée sous son gouvernement
    (6224, 1586, 'lie'),  # Michel Barnier → Brexit : négociateur européen
    (6216, 6023, 'lie'),  # François Fillon → Nicolas Sarkozy : son Premier ministre
    (6222, 20650, 'lie'),  # Élisabeth Borne → La retraite à 64 ans : réforme de son gouvernement
    (6218, 20647, 'lie'),  # Manuel Valls → La loi travail : loi de son gouvernement
    (6219, 6024, 'lie'),  # Bernard Cazeneuve → François Hollande : son dernier Premier ministre
    (6221, 1539, 'lie'),  # Jean Castex → Pandémie de Covid-19 : chargé du déconfinement
    (6223, 6025, 'lie'),  # Gabriel Attal → Emmanuel Macron : son Premier ministre
    (6226, 6025, 'lie'),  # Sébastien Lecornu → Emmanuel Macron : son Premier ministre
    (6225, 6025, 'lie'),  # François Bayrou → Emmanuel Macron : son Premier ministre
    (12906, 20329, 'lie'),  # Émeute de Haymarket → Le 1er Mai : le 1er Mai commémore Haymarket
    (12908, 20329, 'lie'),  # Fusillade de Fourmies → Le 1er Mai : fusillade d'un défilé du 1er Mai
    (12910, 12911, 'lie'),  # Fondation de la CGT → Charte d'Amiens : la CGT adopte la Charte
    (12915, 4835, 'lie'),  # Les Lip relancent la production → Le conflit Lip : même conflit
    (12920, 12921, 'lie'),  # Mouvement des Indignés → Occupy Wall Street : mouvements frères
    (12907, 20711, 'lie'),  # Grève des allumettières de Londres → Les allumettes : le phosphore des allumettes
    (19221, 19234, 'lie'),  # Compagnie des wagons-lits → Le Train bleu : le Train bleu de la Compagnie des wagons-lits
    (19236, 11614, 'lie'),  # Création de la SNCF → Le Front populaire : décidée sous le Front populaire
    (19238, 19242, 'lie'),  # Record du monde à 331 km/h → Le TGV : record qui prépare la grande vitesse
    (19247, 19242, 'lie'),  # Record du monde à 574,8 km/h → Le TGV : rame TGV
    (19224, 19249, 'lie'),  # Tunnel ferroviaire du Saint-Gothard → Tunnel de base du Saint-Gothard : deux tunnels du Saint-Gothard
    (19216, 361, 'lie'),  # Chemin de fer de Panama → Canal de Panama : chemin de fer puis canal
    (19220, 11404, 'lie'),  # Premier train au Japon → Restauration Meiji : train de l'ère Meiji
    (19250, 19242, 'lie'),  # Concurrence sur les TGV → Le TGV
    (19243, 19242, 'lie'),  # L'AVE espagnol → Le TGV : technologie du TGV
    (19210, 4509, 'lie'),  # Nuremberg–Fürth → George Stephenson : locomotive Adler construite chez Stephenson
    (19209, 4509, 'lie'),  # Bruxelles–Malines → George Stephenson : locomotives Stephenson
    # Jeux d'Olympie (lot_olympie)
    (12001, 22412, 'cree'),  # Phidias → La statue de Zeus par Phidias
    (22412, 22409, 'conserve'),  # Statue de Zeus → conservée dans le temple de Zeus à Olympie
    (12002, 22421, 'lie'),  # Praxitèle → Découverte de l'Hermès de Praxitèle (attribution traditionnelle, discutée)
    (22400, 483, 'debut'),  # Corèbe d'Élis, premier vainqueur → Jeux antiques d'Olympie
    (22413, 483, 'episode'),  # Cynisca → Jeux antiques d'Olympie
    (22416, 483, 'episode'),  # Néron aux Jeux → Jeux antiques d'Olympie
    (22417, 483, 'episode'),  # Varazdat → Jeux antiques d'Olympie
    (6407, 22416, 'lie'),  # Néron → Néron aux Jeux
    (22421, 22420, 'episode'),  # Hermès découvert → pendant les fouilles allemandes
    (22422, 498, 'lie'),  # Première flamme à Olympie → Jeux d'été de Berlin 1936
    # Favorites et salonnières (lot_favorites)
    (6433, 22434, 'lie'),  # Louis XIV → Louise de La Vallière, sa favorite
    (22434, 15005, 'rival'),  # Louise de La Vallière ↔ Madame de Montespan, qui la supplante
    (6436, 22436, 'lie'),  # Louis XV → Madame de Châteauroux, sa favorite
    (6425, 22432, 'lie'),  # Soliman le Magnifique → Roxelane, son épouse
    (14312, 22438, 'lie'),  # Horatio Nelson → Emma Hamilton, sa compagne
    (22453, 10413, 'lie'),  # Madame Necker → Madame de Staël, sa fille
    (22440, 8616, 'lie'),  # Ninon de Lenclos → Voltaire, à qui elle lègue de l'argent pour des livres
    (22450, 8616, 'lie'),  # Madame du Deffand → Voltaire, correspondance
    (22450, 22452, 'rival'),  # Madame du Deffand ↔ Julie de Lespinasse, qui lui prend ses habitués
    (22442, 10707, 'lie'),  # Marie Duplessis → La Traviata, inspirée de sa vie
    (22446, 22447, 'lie'),  # Madame de Rambouillet → Madeleine de Scudéry, formée dans son salon
    # Humoristes (lot_humoristes)
    (22479, 22483, 'cree'),  # Jamel Debbouze → Le Jamel Comedy Club
    (22480, 22483, 'lie'),  # Blanche Gardin, révélée au Jamel Comedy Club
    (22464, 13602, 'lie'),  # Francis Blanche → Pierre Dac, son complice de Signé Furax
    (22470, 22481, 'lie'),  # Richard Pryor anime Saturday Night Live en décembre 1975
    # Chefs d'orchestre et cirque (lot_orchestres_cirque)
    (22497, 22505, 'cree'),  # Daniel Barenboim → West-Eastern Divan Orchestra
    (22493, 22503, 'lie'),  # Charles Munch dirige le premier concert de l'Orchestre de Paris
    (22500, 22504, 'lie'),  # Gustavo Dudamel, formé par El Sistema
    (22491, 319, 'lie'),  # Bruno Walter, disciple et ami de Gustav Mahler
    (22490, 306, 'lie'),  # Hans von Bülow crée Tristan et Isolde de Wagner
    (22492, 594, 'lie'),  # Leopold Stokowski dirige la musique de Fantasia
    (22494, 328, 'lie'),  # Evgueni Mravinski crée des symphonies de Chostakovitch
    (22507, 22514, 'lie'),  # Karl Wallenda → Nik Wallenda, son arrière-petit-fils
    (13510, 22512, 'cree'),  # Annie Fratellini → son école de cirque
    (22510, 172, 'lie'),  # Cirque Medrano (ex-Fernando), peint par Toulouse-Lautrec
    # Œuvres et artistes, lot 1 (lot_oeuvres_artistes)
    (136, 22531, 'cree'),  # peintre → tableau
    (143, 22532, 'cree'),  # peintre → tableau
    (151, 22533, 'cree'),  # peintre → tableau
    (152, 22534, 'cree'),  # peintre → tableau
    (154, 22535, 'cree'),  # peintre → tableau
    (159, 22536, 'cree'),  # peintre → tableau
    (161, 22537, 'cree'),  # peintre → tableau
    (22520, 22538, 'cree'),  # peintre → tableau
    (15112, 22539, 'cree'),  # peintre → tableau
    (15112, 22540, 'cree'),  # peintre → tableau
    (22522, 22541, 'cree'),  # peintre → tableau
    (167, 22542, 'cree'),  # peintre → tableau
    (169, 22543, 'cree'),  # peintre → tableau
    (169, 22544, 'cree'),  # peintre → tableau
    (164, 22545, 'cree'),  # peintre → tableau
    (168, 22546, 'cree'),  # peintre → tableau
    (22521, 22547, 'cree'),  # peintre → tableau
    (174, 22548, 'cree'),  # peintre → tableau
    (176, 22549, 'cree'),  # peintre → tableau
    (22526, 22550, 'cree'),  # peintre → tableau
    (177, 22551, 'cree'),  # peintre → tableau
    (22529, 22552, 'cree'),  # peintre → tableau
    (22524, 15117, 'lie'),  # Paul Signac, compagnon de Seurat dans le pointillisme
    (22524, 5424, 'courant'),  # Paul Signac, figure du néo-impressionnisme
    (22522, 5423, 'courant'),  # Gustave Caillebotte, figure de l'impressionnisme
    (22527, 7041, 'lie'),  # Lucian Freud, petit-fils de Sigmund Freud
    (22526, 22527, 'lie'),  # Francis Bacon et Lucian Freud, amis et rivaux de la peinture anglaise
    (22525, 172, 'lie'),  # Suzanne Valadon, modèle de Toulouse-Lautrec
    # Œuvres et artistes, lot 2 : sculpture (lot_sculpture2)
    (12004, 22566, 'cree'),  # sculpteur → œuvre
    (12005, 22567, 'cree'),  # sculpteur → œuvre
    (140, 22568, 'cree'),  # sculpteur → œuvre
    (22560, 22569, 'cree'),  # sculpteur → œuvre
    (96, 22570, 'cree'),  # sculpteur → œuvre
    (22561, 22571, 'cree'),  # sculpteur → œuvre
    (12009, 22572, 'cree'),  # sculpteur → œuvre
    (12010, 22573, 'cree'),  # sculpteur → œuvre
    (12011, 22574, 'cree'),  # sculpteur → œuvre
    (12012, 22575, 'cree'),  # sculpteur → œuvre
    (12013, 22576, 'cree'),  # sculpteur → œuvre
    (12014, 22577, 'cree'),  # sculpteur → œuvre
    (163, 22578, 'cree'),  # sculpteur → œuvre
    (22562, 22579, 'cree'),  # sculpteur → œuvre
    (22564, 22580, 'cree'),  # sculpteur → œuvre
    (22563, 22581, 'cree'),  # sculpteur → œuvre
    (12019, 22582, 'cree'),  # sculpteur → œuvre
    (22565, 22583, 'cree'),  # sculpteur → œuvre
    (22572, 8616, 'lie'),  # Voltaire assis de Houdon → Voltaire
    (22575, 354, 'lie'),  # La Danse de Carpeaux, sur la façade de l'Opéra Garnier
    (22574, 351, 'lie'),  # Le Départ des volontaires, sur l'Arc de triomphe
    (22576, 3017, 'lie'),  # Lion de Belfort, souvenir du siège de 1870-1871
    (22564, 5434, 'courant'),  # Marcel Duchamp, figure de Dada
    (22563, 12014, 'lie'),  # François Pompon, praticien de Rodin
    # Musique : compositeurs → œuvres, et familles de musiciens
    (291, 22596, 'cree'),  # Vivaldi → Quatre Saisons
    (293, 22597, 'cree'),  # Bach → Passion selon saint Matthieu
    (294, 22598, 'cree'),  # Haendel → Messie
    (299, 22599, 'cree'),  # Beethoven → 5e symphonie
    (299, 22600, 'cree'),  # Beethoven → 9e symphonie
    (301, 22601, 'cree'),  # Berlioz → Symphonie fantastique
    (310, 22602, 'cree'),  # Johann Strauss fils → Beau Danube bleu
    (315, 22603, 'cree'),  # Dvořák → Nouveau Monde
    (320, 22604, 'cree'),  # Debussy → Prélude à l'après-midi d'un faune
    (326, 22605, 'cree'),  # Gershwin → Rhapsody in Blue
    (325, 22606, 'cree'),  # Prokofiev → Pierre et le Loup
    (329, 22607, 'cree'),  # Messiaen → Quatuor pour la fin du temps
    (15223, 22608, 'cree'),  # John Cage → 4′33″
    (292, 22609, 'cree'),  # Rameau → Indes galantes
    (299, 22610, 'cree'),  # Beethoven → Fidelio
    (307, 22611, 'cree'),  # Verdi → Nabucco
    (318, 22612, 'cree'),  # Puccini → Turandot
    (22590, 302, 'lie'),  # Fanny Mendelssohn, sœur de Felix
    (22591, 304, 'lie'),  # Clara Schumann, épouse de Robert
    (22591, 311, 'lie'),  # Clara Schumann, amie proche de Brahms
    (22592, 14806, 'lie'),  # Lili Boulanger, sœur de Nadia
]
