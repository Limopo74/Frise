# Liens vérifiés entre fiches du catalogue : (personne, fiche liée).
# Lot 1 (5 décembre 2026) : la fiche liée nomme la personne en toutes lettres comme son auteur, son acteur ou son sujet.
# Écartés à la vérification : homonymes (Henri III d'Angleterre, Sadi Carnot président, Martin Luther King, Indira Gandhi,
# Eugène Christophe, Morris Michtom, Auguste Escoffier, Cabaret Voltaire, colonie de Victoria…) et liens sans rapport réel.
# Ajouter un lot : vérifier chaque paire à la main, puis lancer outils/liens.py.

LIENS = [
    (4520, 2),  # Carl Benz → Brevet de Carl Benz
    (4525, 6),  # Louis Renault → Louis Renault monte la rue Lepic
    (4523, 8),  # Henry Ford → Création de Ford Motor Company
    (4524, 15),  # Ferdinand Porsche → Volkswagen Coccinelle
    (4535, 19),  # Alec Issigonis → Mini
    (4528, 34),  # Ettore Bugatti → Bugatti Royale « Coupé Napoléon »
    (210, 265),  # Mick Jagger → The Rolling Stones
    (214, 269),  # Freddie Mercury → Queen
    (6413, 340),  # Guillaume le Conquérant → Tour de Londres
    (6424, 345),  # François Ier → Château de Chambord
    (6431, 346),  # Henri IV → Pont-Neuf
    (6433, 348),  # Louis XIV → Château de Versailles
    (6433, 349),  # Louis XIV → Hôtel des Invalides
    (102, 350),  # Claude-Nicolas Ledoux → Saline royale d'Arc-et-Senans
    (4511, 353),  # Ferdinand de Lesseps → Canal de Suez
    (105, 354),  # Charles Garnier → Opéra Garnier
    (4516, 357),  # Gustave Eiffel → Statue de la Liberté
    (123, 369),  # Jørn Utzon → Opéra de Sydney
    (122, 372),  # Ieoh Ming Pei → Pyramide du Louvre
    (124, 376),  # Frank Gehry → Musée Guggenheim de Bilbao
    (165, 391),  # Claude Monet → Cathédrale Notre-Dame de Rouen
    (116, 402),  # Le Corbusier → Chapelle Notre-Dame-du-Haut de Ronchamp
    (6409, 403),  # Justinien → Sainte-Sophie de Constantinople
    (140, 422),  # Michel-Ange → Basilique Saint-Pierre de Rome
    (99, 426),  # Christopher Wren → Cathédrale Saint-Paul de Londres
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
    (1330, 609),  # Katsuhiro Ōtomo → Akira
    (13611, 614),  # Robin Williams → Aladdin (Disney)
    (586, 618),  # Michel Ocelot → Kirikou et la Sorcière
    (587, 621),  # Sylvain Chomet → Les Triplettes de Belleville
    (1338, 623),  # Marjane Satrapi → Persepolis (film)
    (4037, 1001),  # Clément Ader → L'Éole de Clément Ader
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
    (1324, 1262),  # Gō Nagai → Mazinger Z
    (1318, 1264),  # Leiji Matsumoto → Yamato, le cuirassé de l'espace
    (1318, 1266),  # Leiji Matsumoto → Albator, le corsaire de l'espace
    (585, 1268),  # Hayao Miyazaki → Le Château de Cagliostro
    (1331, 1271),  # Akira Toriyama → Dragon Ball et Dragon Ball Z
    (584, 1274),  # Isao Takahata → Le Tombeau des lucioles
    (1252, 1277),  # Hideaki Anno → Neon Genesis Evangelion
    (1251, 1278),  # Mamoru Oshii → Ghost in the Shell
    (1340, 1281),  # Eiichirō Oda → One Piece (série)
    (1254, 1284),  # Mamoru Hosoda → Les Enfants loups, Ame et Yuki
    (1255, 1287),  # Makoto Shinkai → Your Name
    (1254, 1288),  # Mamoru Hosoda → Miraï, ma petite sœur
    (1293, 1342),  # Rodolphe Töpffer → Histoire de M. Vieux Bois
    (1296, 1343),  # Wilhelm Busch → Max et Moritz
    (1297, 1344),  # Christophe → La Famille Fenouillard
    (577, 1347),  # Winsor McCay → Little Nemo
    (1300, 1349),  # George Herriman → Krazy Kat
    (1301, 1350),  # Alain Saint-Ogan → Zig et Puce
    (1302, 1356),  # Edgar P. Jacobs → Blake et Mortimer
    (1309, 1357),  # Morris → Lucky Luke
    (1308, 1358),  # Charles M. Schulz → Peanuts
    (1320, 1367),  # Jean-Claude Mézières → Valérian et Laureline
    (1312, 1368),  # Hugo Pratt → Corto Maltese
    (1319, 1371),  # Moebius → Métal hurlant
    (1327, 1374),  # Art Spiegelman → Maus
    (1330, 1376),  # Katsuhiro Ōtomo → Akira (manga)
    (1332, 1378),  # François Schuiten → Les Cités obscures
    (1331, 1380),  # Akira Toriyama → Dragon Ball (manga)
    (1335, 1381),  # Bill Watterson → Calvin et Hobbes
    (1340, 1384),  # Eiichirō Oda → One Piece (manga)
    (1338, 1387),  # Marjane Satrapi → Persepolis
    (1339, 1388),  # Joann Sfar → Le Chat du rabbin
    (1341, 1390),  # Riad Sattouf → L'Arabe du futur
    (1341, 1391),  # Riad Sattouf → Les Cahiers d'Esther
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
    (6433, 1543),  # Louis XIV → Affaire des poisons
    (6440, 1545),  # Louis XVI → Fuite à Varennes
    (6443, 1548),  # Charles X → Les Trois Glorieuses
    (6001, 1549),  # Louis-Napoléon Bonaparte → Coup d'État du 2 décembre 1851
    (6141, 1580),  # Bill Clinton → Procès en destitution de Bill Clinton
    (6213, 1582),  # Lionel Jospin → 21 avril 2002
    (6144, 1589),  # Donald Trump → Assaut du Capitole
    (6025, 1590),  # Emmanuel Macron → Dissolution de l'Assemblée nationale
    (4601, 4007),  # Galilée → La lunette astronomique
    (4029, 4011),  # Benjamin Franklin → Le paratonnerre
    (4031, 4013),  # Nicolas Appert → La conserve
    (4035, 4014),  # Louis Braille → L'alphabet braille
    (4033, 4015),  # Barthélemy Thimonnier → La machine à coudre
    (4036, 4016),  # Alfred Nobel → La dynamite
    (4038, 4017),  # Thomas Edison → Le phonographe
    (4042, 4021),  # Percy Spencer → Le four à micro-ondes
    (4043, 4022),  # George de Mestral → Le Velcro
    (4045, 4024),  # Roland Moreno → La carte à puce
    (116, 4106),  # Le Corbusier → Chaise longue LC4
    (116, 4107),  # Le Corbusier → Fauteuil Grand Confort LC2
    (117, 4109),  # Alvar Aalto → Fauteuil Paimio d'Alvar Aalto
    (120, 4120),  # Eero Saarinen → Chaise et table Tulipe d'Eero Saarinen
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
    (4534, 4413),  # Dante Giacosa → Fiat 500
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
    (7107, 5308),  # Paul Poiret → La fin du corset
    (7122, 5317),  # Mary Quant → La minijupe et le Swinging London
    (7128, 5319),  # Yves Saint Laurent → Le smoking pour femme
    (7132, 5322),  # Vivienne Westwood → Le punk
    (7134, 5323),  # Rei Kawakubo → Les créateurs japonais à Paris
    (7136, 5323),  # Yohji Yamamoto → Les créateurs japonais à Paris
    (7135, 5327),  # Calvin Klein → Le minimalisme des années 1990
    (201, 7221),  # Elvis Presley → Rockabilly
    (215, 7229),  # David Bowie → Glam rock
    (140, 5409),  # Michel-Ange → La Haute Renaissance
    (138, 5409),  # Léonard de Vinci → La Haute Renaissance
    (141, 5409),  # Raphaël → La Haute Renaissance
    (142, 5411),  # Titien → L'école de Venise
    (151, 5415),  # Rembrandt → Le Siècle d'or hollandais
    (111, 5519),  # Frank Lloyd Wright → L'architecture organique
    (116, 5523),  # Le Corbusier → Le Mouvement moderne
    (8602, 5901),  # Socrate → Procès de Socrate
    (6417, 5902),  # Philippe le Bel → Procès des Templiers
    (9215, 5905),  # Thomas More → Procès de Thomas More
    (6423, 5905),  # Henri VIII → Procès de Thomas More
    (4601, 5906),  # Galilée → Procès de Galilée
    (6433, 5908),  # Louis XIV → Procès de Fouquet
    (6433, 5909),  # Louis XIV → Procès de la Voisin (affaire des poisons)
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
    (4530, 8701),  # Robert Goddard → Première fusée à carburant liquide
    (6308, 8807),  # Olympe de Gouges → Déclaration des droits de la femme
    (6316, 8814),  # Jules Ferry → École gratuite, obligatoire et laïque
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
    (249, 10113),  # Chuck Berry → Le rock'n'roll
    (201, 10113),  # Elvis Presley → Le rock'n'roll
    (209, 10115),  # Johnny Hallyday → Les yé-yé
    (212, 10115),  # Françoise Hardy → Les yé-yé
    (198, 10116),  # Ray Charles → La soul
    (207, 10116),  # Aretha Franklin → La soul
    (213, 10117),  # Bob Marley → Le reggae
    (6402, 10201),  # Ramsès II → Traité de Qadesh
    (6411, 10202),  # Charlemagne → Traité de Verdun
    (6403, 10306),  # Alexandre le Grand → Fondation d'Alexandrie
    (5719, 10316),  # Samuel de Champlain → Fondation de Québec
    (6435, 10319),  # Pierre le Grand → Fondation de Saint-Pétersbourg
    (119, 10326),  # Oscar Niemeyer → Inauguration de Brasília
    (134, 10501),  # Jan van Eyck → Les Époux Arnolfini
    (138, 10503),  # Léonard de Vinci → La Cène
    (137, 10504),  # Jérôme Bosch → Le Jardin des délices
    (138, 10505),  # Léonard de Vinci → La Joconde
    (140, 10506),  # Michel-Ange → Le plafond de la chapelle Sixtine
    (141, 10507),  # Raphaël → L'École d'Athènes
    (143, 10508),  # Pieter Bruegel l'Ancien → Les Chasseurs dans la neige
    (151, 10509),  # Rembrandt → La Ronde de nuit
    (1292, 10518),  # Hokusai → La Grande Vague de Kanagawa
    (179, 10534),  # Frida Kahlo → Les Deux Frida
    (6439, 10604),  # Catherine II → Musée de l'Ermitage
    (111, 10614),  # Frank Lloyd Wright → Musée Guggenheim de New York
    (190, 10805),  # Yves Montand → Les Feuilles mortes
    (185, 10806),  # Charles Trenet → La Mer
    (186, 10807),  # Édith Piaf → La Vie en rose
    (437, 10808),  # Marcel Cerdan → Hymne à l'amour
    (196, 10811),  # Jacques Brel → Ne me quitte pas
    (212, 10813),  # Françoise Hardy → Tous les garçons et les filles
    (195, 10814),  # Serge Gainsbourg → La Javanaise
    (194, 10814),  # Juliette Gréco → La Javanaise
    (197, 10815),  # Barbara → Göttingen
    (193, 10816),  # Charles Aznavour → La Bohème d'Aznavour
    (203, 10817),  # Claude François → Comme d'habitude
    (188, 10817),  # Frank Sinatra → Comme d'habitude
    (209, 10819),  # Johnny Hallyday → Que je t'aime
    (197, 10821),  # Barbara → L'Aigle noir
    (203, 10823),  # Claude François → Alexandrie Alexandra
    (217, 10825),  # Michel Sardou → Les Lacs du Connemara
    (189, 10827),  # Ella Fitzgerald → Ella, elle l'a
    (232, 10829),  # Stromae → Alors on danse
    (8501, 11003),  # Homère → L'Iliade et l'Odyssée
    (8555, 11126),  # J. K. Rowling → Harry Potter à l'école des sorciers
    (9103, 11202),  # Boccace → Le Décaméron
    (8515, 11209),  # Molière → Tartuffe
    (8616, 11214),  # Voltaire → Candide
    (8519, 11215),  # Jane Austen → Orgueil et Préjugés
    (8520, 11217),  # Stendhal → Le Rouge et le Noir
    (8523, 11221),  # Victor Hugo → Les Misérables
    (8532, 11224),  # Jules Verne → Vingt Mille Lieues sous les mers
    (6320, 11409),  # Gandhi → La marche du sel
    (6410, 11601),  # Clovis → Baptême de Clovis
    (6424, 11603),  # François Ier → Ordonnance de Villers-Cotterêts
    (6433, 11604),  # Louis XIV → La cour s'installe à Versailles
    (6442, 11609),  # Louis XVIII → La Restauration
    (6443, 11609),  # Charles X → La Restauration
    (6021, 11620),  # François Mitterrand → Première alternance de la Ve République
    (6022, 11621),  # Jacques Chirac → Discours du Vél d'Hiv de Jacques Chirac
    (8515, 12105),  # Molière → Dom Juan
    (8515, 12106),  # Molière → Le Misanthrope
    (8515, 12107),  # Molière → Le Malade imaginaire
    (6440, 12110),  # Louis XVI → Le Mariage de Figaro
    (8523, 12111),  # Victor Hugo → Hernani et sa « bataille »
    (8523, 12113),  # Victor Hugo → Ruy Blas
    (6301, 12301),  # Périclès → Oraison funèbre de Périclès
    (6302, 12302),  # Cicéron → Première Catilinaire de Cicéron
    (8523, 12304),  # Victor Hugo → Victor Hugo contre la misère
    (6320, 12309),  # Gandhi → « Quit India » de Gandhi
    (12706, 12314),  # Jean Moulin → Malraux accueille Jean Moulin au Panthéon
    (6022, 12317),  # Jacques Chirac → Discours du Vél' d'Hiv de Jacques Chirac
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
    (7001, 9304),  # Thalès → Théorème de Thalès
    (7005, 9307),  # Euclide → Les Éléments d'Euclide
    (4026, 9308),  # Archimède → Archimède encadre π
    (5202, 9313),  # Brahmagupta → Le zéro comme nombre, en Inde
    (7010, 9314),  # Al-Khwârizmî → L'algèbre d'Al-Khwârizmî
    (7012, 9315),  # Fibonacci → Liber abaci de Fibonacci
    (5205, 9320),  # John Napier → Les logarithmes
    (5228, 9334),  # Sofia Kovalevskaïa → Sofia Kovalevskaïa, docteure
    (5230, 9335),  # David Hilbert → Les 23 problèmes de Hilbert
    (4628, 9337),  # Emmy Noether → Théorème de Noether
    (5238, 9338),  # Kurt Gödel → Théorèmes d'incomplétude de Gödel
    (5245, 9342),  # Benoît Mandelbrot → Les fractales
    (5250, 9345),  # Andrew Wiles → Démonstration du théorème de Fermat
    (5251, 9348),  # Grigori Perelman → Conjecture de Poincaré démontrée
    (5252, 9350),  # Maryam Mirzakhani → Maryam Mirzakhani, médaille Fields
    (7001, 9403),  # Thalès → L'éclipse de Thalès
    (5201, 9405),  # Hipparque → Hipparque et le catalogue des étoiles
    (7007, 9406),  # Ptolémée → L'Almageste de Ptolémée
    (4601, 9414),  # Galilée → Galilée découvre les lunes de Jupiter
    (5210, 9422),  # Charles Messier → Catalogue de Messier
    (5212, 9423),  # William Herschel → Découverte d'Uranus
    (5233, 9431),  # Henrietta Leavitt → Henrietta Leavitt et les céphéides
    (5235, 9434),  # Cecilia Payne → Cecilia Payne : de quoi sont faites les étoiles
    (5246, 9442),  # Vera Rubin → Vera Rubin et la matière noire
    (5248, 9444),  # Michel Mayor → Première exoplanète
    (7008, 9506),  # Galien → Paracelse et les remèdes chimiques
    (5207, 9507),  # Robert Boyle → Le Chimiste sceptique de Boyle
    (4610, 9519),  # Michael Faraday → Découverte du benzène
    (5218, 9520),  # Friedrich Wöhler → Synthèse de l'urée
    (4034, 9521),  # Charles Goodyear → Vulcanisation du caoutchouc
    (4623, 9532),  # Marie Curie → Polonium et radium
    (5232, 9534),  # Fritz Haber → Synthèse de l'ammoniac
    (5236, 9540),  # Linus Pauling → La Nature de la liaison chimique
    (7004, 9701),  # Aristote → Aristote classe les animaux
    (7004, 9702),  # Aristote → Théophraste, père de la botanique
    (7025, 9711),  # Buffon → Histoire naturelle de Buffon
    (5229, 9726),  # Santiago Ramón y Cajal → Cajal et les neurones
    (5237, 9733),  # Barbara McClintock → Barbara McClintock et les gènes sauteurs
    (7046, 9734),  # Rosalind Franklin → La double hélice de l'ADN
    (7048, 9735),  # Jane Goodall → Jane Goodall arrive à Gombe
    (7045, 9738),  # Rachel Carson → Printemps silencieux
    (7050, 9749),  # Emmanuelle Charpentier → Les ciseaux génétiques CRISPR
    (7003, 9904),  # Hippocrate → Le serment d'Hippocrate
    (7011, 9907),  # Avicenne → Le Canon de la médecine d'Avicenne
    (7008, 9910),  # Galien → La Fabrica de Vésale
    (7014, 9911),  # Ambroise Paré → Ambroise Paré et la ligature
    (5222, 9919),  # Florence Nightingale → Florence Nightingale à Scutari
    (5244, 9937),  # Christiaan Barnard → Première greffe du cœur
    (4029, 19008),  # Benjamin Franklin → Carte du Gulf Stream
    (7025, 19010),  # Buffon → Buffon et l'âge de la Terre
    (5215, 19014),  # Joseph Fourier → L'effet de serre
    (6349, 19108),  # Jules César → Le calendrier julien
    (4718, 19111),  # Mahomet → L'Hégire, an 1 musulman
    (5203, 19112),  # Omar Khayyam → Le calendrier d'Omar Khayyam
    (6473, 19120),  # Charles IX → L'année commence le 1er janvier
    (4601, 19123),  # Galilée → Galilée et le pendule
    (4509, 19204),  # George Stephenson → Ligne Stockton–Darlington
    (138, 19302),  # Léonard de Vinci → Les machines volantes de Léonard de Vinci
    (5806, 19317),  # Roland Garros → Roland Garros traverse la Méditerranée
    (4532, 19324),  # Igor Sikorsky → L'hélicoptère de Sikorsky
    (5826, 19332),  # Bertrand Piccard → Tour du monde en ballon
    (4030, 19406),  # James Watt → La machine à vapeur de Watt
    (4607, 19407),  # Alessandro Volta → La pile de Volta
    (4610, 19409),  # Michael Faraday → L'induction électromagnétique
    (4515, 19414),  # Zénobe Gramme → La dynamo de Gramme
    (4636, 19424),  # Enrico Fermi → Premier réacteur nucléaire
    (4620, 19516),  # Heinrich Hertz → Les ondes de Hertz
    (4044, 19527),  # Hedy Lamarr → Le brevet d'Hedy Lamarr
    (6431, 19615),  # Henri IV → Théâtre d'agriculture d'Olivier de Serres
    (6440, 19618),  # Louis XVI → Parmentier et la pomme de terre
    (6335, 19747),  # Deng Xiaoping → Les terres rares chinoises
    (9224, 19820),  # Adam Smith → La Richesse des nations
    (4026, 19901),  # Archimède → La poussée d'Archimède
    (4601, 19904),  # Galilée → Galilée et la chute des corps
    (4609, 19916),  # Augustin Fresnel → La lentille de Fresnel
    (4611, 19917),  # Sadi Carnot → Les Réflexions de Sadi Carnot
    (4617, 19926),  # Wilhelm Röntgen → Les rayons X
    (4618, 19927),  # Henri Becquerel → La radioactivité
    (4621, 19929),  # Max Planck → Les quanta de Planck
    (4624, 19931),  # Ernest Rutherford → Le noyau atomique
    (4631, 19935),  # Louis de Broglie → Les ondes de matière
    (4637, 19936),  # Werner Heisenberg → Le principe d'incertitude
    (4623, 19937),  # Marie Curie → Le congrès Solvay de 1927
    (4634, 19940),  # Frédéric Joliot-Curie → La radioactivité artificielle
    (4626, 19941),  # Lise Meitner → La fission nucléaire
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
]
