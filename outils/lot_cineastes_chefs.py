# Cinéastes, Chefs de guerre (lots 96 et 97)
CIN = 'Cinéastes'
CHE = 'Chefs de guerre'

LOT_CIN = [
    (14201, CIN, 'Georges Méliès', '1861-12-08', '1938-01-21', False, 2, True, 'Illusionniste devenu cinéaste, inventeur des trucages ; Le Voyage dans la Lune.', 'u:https://fr.wikipedia.org/w/index.php?search=Georges%20M%C3%A9li%C3%A8s'),
    (14202, CIN, 'Louis Lumière', '1864-10-05', '1948-06-06', False, 2, True, 'Avec son frère Auguste, il met au point le Cinématographe et tourne les premiers films.', 'u:https://fr.wikipedia.org/w/index.php?search=Louis%20Lumi%C3%A8re'),
    (14203, CIN, 'Alice Guy', '1873-07-01', '1968-03-24', False, 2, True, 'Une des toutes premières réalisatrices de fiction, chez Gaumont puis aux États-Unis.', 'u:https://fr.wikipedia.org/w/index.php?search=Alice%20Guy'),
    (14204, CIN, 'D. W. Griffith', '1875-01-22', '1948-07-23', False, 1, True, 'Il invente une grande partie du langage du cinéma, dans des films parfois ouvertement racistes.', 'u:https://fr.wikipedia.org/w/index.php?search=D.%20W.%20Griffith'),
    (14205, CIN, 'Fritz Lang', '1890-12-05', '1976-08-02', False, 2, True, 'Metropolis, M le maudit ; il fuit le nazisme pour Hollywood.', 'u:https://fr.wikipedia.org/w/index.php?search=Fritz%20Lang'),
    (14206, CIN, 'John Ford', '1894-02-01', '1973-08-31', False, 2, True, 'Maître du western : La Chevauchée fantastique, La Prisonnière du désert.', 'u:https://fr.wikipedia.org/w/index.php?search=John%20Ford'),
    (14207, CIN, 'Jean Renoir', '1894-09-15', '1979-02-12', False, 2, True, 'Fils du peintre ; La Grande Illusion, La Règle du jeu.', 'u:https://fr.wikipedia.org/w/index.php?search=Jean%20Renoir'),
    (14208, CIN, 'Sergueï Eisenstein', '1898-01-22', '1948-02-11', False, 2, True, "Le Cuirassé Potemkine et sa scène de l'escalier d'Odessa ; maître du montage.", 'u:https://fr.wikipedia.org/w/index.php?search=Sergue%C3%AF%20Eisenstein'),
    (14209, CIN, 'Alfred Hitchcock', '1899-08-13', '1980-04-29', False, 3, True, 'Le « maître du suspense », de Londres à Hollywood.', 'u:https://fr.wikipedia.org/w/index.php?search=Alfred%20Hitchcock'),
    (14210, CIN, 'Yasujirō Ozu', '1903-12-12', '1963-12-12', False, 2, True, 'Chroniques familiales japonaises filmées caméra basse ; Voyage à Tokyo. Mort le jour de ses 60 ans.', 'u:https://fr.wikipedia.org/w/index.php?search=Yasujir%C5%8D%20Ozu'),
    (14211, CIN, 'Marcel Carné', '1906-08-18', '1996-10-31', False, 1, True, 'Réalisme poétique avec Prévert : Quai des brumes, Les Enfants du paradis.', 'u:https://fr.wikipedia.org/w/index.php?search=Marcel%20Carn%C3%A9'),
    (14212, CIN, 'Jacques Tati', '1907-10-09', '1982-11-05', False, 2, True, 'Monsieur Hulot, Jour de fête, Playtime : un comique presque sans paroles.', 'u:https://fr.wikipedia.org/w/index.php?search=Jacques%20Tati'),
    (14213, CIN, 'Akira Kurosawa', '1910-03-23', '1998-09-06', False, 2, True, 'Rashōmon, Les Sept Samouraïs : il fait connaître le cinéma japonais au monde.', 'u:https://fr.wikipedia.org/w/index.php?search=Akira%20Kurosawa'),
    (14214, CIN, 'Orson Welles', '1915-05-06', '1985-10-10', False, 2, True, 'Citizen Kane à 25 ans ; auparavant, sa Guerre des mondes radiophonique avait fait sensation.', 'u:https://fr.wikipedia.org/w/index.php?search=Orson%20Welles'),
    (14215, CIN, 'Ingmar Bergman', '1918-07-14', '2007-07-30', False, 2, True, 'Cinéaste suédois du doute et du couple : Le Septième Sceau, Persona.', 'u:https://fr.wikipedia.org/w/index.php?search=Ingmar%20Bergman'),
    (14216, CIN, 'Federico Fellini', '1920-01-20', '1993-10-31', False, 2, True, 'La dolce vita, Huit et demi, Amarcord : le rêve et le carnaval.', 'u:https://fr.wikipedia.org/w/index.php?search=Federico%20Fellini'),
    (14217, CIN, 'Satyajit Ray', '1921-05-02', '1992-04-23', False, 1, True, "Cinéaste bengali de la trilogie d'Apu ; Oscar d'honneur en 1992.", 'u:https://fr.wikipedia.org/w/index.php?search=Satyajit%20Ray'),
    (14218, CIN, 'Agnès Varda', '1928-05-30', '2019-03-29', False, 2, True, 'Pionnière de la Nouvelle Vague avec La Pointe courte ; Cléo de 5 à 7.', 'u:https://fr.wikipedia.org/w/index.php?search=Agn%C3%A8s%20Varda'),
    (14219, CIN, 'Stanley Kubrick', '1928-07-26', '1999-03-07', False, 2, True, 'Chaque film change de genre : 2001, Orange mécanique, Shining.', 'u:https://fr.wikipedia.org/w/index.php?search=Stanley%20Kubrick'),
    (14220, CIN, 'Jean-Luc Godard', '1930-12-03', '2022-09-13', False, 2, True, 'À bout de souffle bouscule les règles du cinéma ; figure de la Nouvelle Vague.', 'u:https://fr.wikipedia.org/w/index.php?search=Jean-Luc%20Godard'),
    (14221, CIN, 'François Truffaut', '1932-02-06', '1984-10-21', False, 2, True, 'Critique devenu cinéaste ; Les Quatre Cents Coups, Le Dernier Métro.', 'u:https://fr.wikipedia.org/w/index.php?search=Fran%C3%A7ois%20Truffaut'),
    (14222, CIN, 'Andreï Tarkovski', '1932-04-04', '1986-12-29', False, 1, True, 'Andreï Roublev, Solaris, Stalker : un cinéma lent et spirituel.', 'u:https://fr.wikipedia.org/w/index.php?search=Andre%C3%AF%20Tarkovski'),
]

LOT_CHE = [
    (14301, CHE, 'Sun Tzu', '-544', '-496', True, 2, True, "Auteur présumé de L'Art de la guerre ; son existence même est discutée. Dates traditionnelles.", 'u:https://fr.wikipedia.org/w/index.php?search=Sun%20Tzu'),
    (14302, CHE, 'Hannibal Barca', '-247', '-183', True, 3, True, 'Général carthaginois qui franchit les Alpes avec ses éléphants et écrase les Romains à Cannes.', 'u:https://fr.wikipedia.org/w/index.php?search=Hannibal%20Barca'),
    (14303, CHE, "Scipion l'Africain", '-235', '-183', True, 2, True, 'Général romain qui bat Hannibal à Zama en -202.', 'u:https://fr.wikipedia.org/w/index.php?search=Scipion%20l%27Africain'),
    (14304, CHE, 'Révolte de Spartacus', '-73', '-71', False, 2, False, "Un gladiateur thrace soulève des dizaines de milliers d'esclaves contre Rome.", 'u:https://fr.wikipedia.org/w/index.php?search=Spartacus'),
    (14305, CHE, 'Vercingétorix', '-80', '-46', True, 2, True, 'Chef arverne qui unit les Gaulois contre César ; vaincu à Alésia, exécuté à Rome.', 'u:https://fr.wikipedia.org/w/index.php?search=Vercing%C3%A9torix'),
    (14306, CHE, 'Attila', '395', '453', True, 2, True, "Roi des Huns qui ravage l'Empire romain ; vaincu aux champs Catalauniques en 451.", 'u:https://fr.wikipedia.org/w/index.php?search=Attila'),
    (14307, CHE, 'Saladin', '1137', '1193-03-04', True, 2, True, "Sultan d'Égypte et de Syrie qui reprend Jérusalem aux croisés en 1187.", 'u:https://fr.wikipedia.org/w/index.php?search=Saladin'),
    (14308, CHE, 'Bertrand du Guesclin', '1320', '1380-07-13', True, 2, True, 'Connétable de Charles V qui reprend aux Anglais une grande partie du royaume.', 'u:https://fr.wikipedia.org/w/index.php?search=Bertrand%20du%20Guesclin'),
    (14309, CHE, 'Tamerlan', '1336-04-09', '1405-02-18', False, 2, True, "Conquérant turco-mongol de Samarcande, de la Perse à l'Inde.", 'u:https://fr.wikipedia.org/w/index.php?search=Tamerlan'),
    (14310, CHE, 'Toyotomi Hideyoshi', '1537', '1598-09-18', True, 1, True, "Fils de paysan devenu maître du Japon, qu'il réunifie.", 'u:https://fr.wikipedia.org/w/index.php?search=Toyotomi%20Hideyoshi'),
    (14311, CHE, 'Turenne', '1611-09-11', '1675-07-27', False, 1, True, 'Maréchal de Louis XIV, tué par un boulet à Salzbach.', 'u:https://fr.wikipedia.org/w/index.php?search=Henri%20de%20La%20Tour%20d%27Auvergne%2C%20vicomte%20de%20Turenne'),
    (14312, CHE, 'Horatio Nelson', '1758-09-29', '1805-10-21', False, 2, True, 'Amiral britannique tué à Trafalgar au moment de sa victoire.', 'u:https://fr.wikipedia.org/w/index.php?search=Horatio%20Nelson'),
    (14313, CHE, 'Duc de Wellington', '1769-05-01', '1852-09-14', False, 2, True, 'Vainqueur de Napoléon à Waterloo, puis Premier ministre britannique.', 'u:https://fr.wikipedia.org/w/index.php?search=Arthur%20Wellesley%20de%20Wellington'),
    (14314, CHE, 'Shaka Zoulou', '1787', '1828-09-22', True, 1, True, 'Roi qui fait des Zoulous une puissance militaire en Afrique australe ; assassiné par ses demi-frères.', 'u:https://fr.wikipedia.org/w/index.php?search=Shaka'),
    (14315, CHE, 'Ferdinand Foch', '1851-10-02', '1929-03-20', False, 2, True, 'Commandant en chef des armées alliées en 1918, il signe l'armistice du 11 novembre à Rethondes.', 'u:https://fr.wikipedia.org/w/index.php?search=Ferdinand%20Foch'),
    (14316, CHE, 'George Patton', '1885-11-11', '1945-12-21', False, 1, True, "Général américain des chars, de la Sicile à la percée d'Avranches.", 'u:https://fr.wikipedia.org/w/index.php?search=George%20Patton'),
    (14317, CHE, 'Jean de Lattre de Tassigny', '1889-02-02', '1952-01-11', False, 1, True, 'Il signe pour la France la capitulation allemande à Berlin en mai 1945.', 'u:https://fr.wikipedia.org/w/index.php?search=Jean%20de%20Lattre%20de%20Tassigny'),
    (14318, CHE, 'Erwin Rommel', '1891-11-15', '1944-10-14', False, 2, True, 'Le « renard du désert » en Afrique du Nord ; contraint au suicide par Hitler.', 'u:https://fr.wikipedia.org/w/index.php?search=Erwin%20Rommel'),
    (14319, CHE, 'Gueorgui Joukov', '1896-12-01', '1974-06-18', False, 2, True, 'Maréchal soviétique de Moscou, Stalingrad et Berlin.', 'u:https://fr.wikipedia.org/w/index.php?search=Gueorgui%20Joukov'),
    (14320, CHE, 'Leclerc', '1902-11-22', '1947-11-28', False, 2, True, 'Le serment de Koufra, puis la 2e DB qui libère Paris et Strasbourg.', 'u:https://fr.wikipedia.org/w/index.php?search=Philippe%20Leclerc%20de%20Hauteclocque'),
    (14321, CHE, 'Võ Nguyên Giáp', '1911-08-25', '2013-10-04', False, 2, True, "Professeur d'histoire devenu stratège du Viêt-minh, vainqueur à Diên Biên Phu.", 'u:https://fr.wikipedia.org/w/index.php?search=V%C3%B5%20Nguy%C3%AAn%20Gi%C3%A1p'),
]

NOUVELLES_FAMILLES_CCG = {CIN: 'let', CHE: 'con'}

PAYS_CCG = """
14201 FR|14202 FR|14203 FR,US|14204 US|14205 DE,US|14206 US|14207 FR|14208 RU|14209 GB,US|14210 JP|14211 FR|14212 FR|14213 JP|14214 US|14215 SE|14216 IT|14217 IN|14218 FR,BE|14219 US,GB|14220 FR,CH|14221 FR|14222 RU|14301 CN|14302 TN,IT|14303 IT,TN|14304 IT|14305 FR|14306 HU,FR,IT|14307 EG,SY,IL|14308 FR|14309 UZ,IR,IN|14310 JP|14311 FR,DE|14312 GB|14313 GB,BE|14314 ZA|14315 FR|14316 US|14317 FR,DE|14318 DE,LY,EG|14319 RU|14320 FR,LY|14321 VN|
"""
