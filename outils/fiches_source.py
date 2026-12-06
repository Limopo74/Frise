# Source des fiches du catalogue de la frise.
# Une ligne par fiche : (n°, rubrique, titre, début, fin, vers, importance, personne, texte, source)
# Dates : "1886-01-29", "1888-08", "1769", "-2650". Fin : None, une date, ou "en cours".
# Ce fichier sert à produire catalogue.js avec generer_catalogue.py.

S = {
    'univ_cugnot': 'https://www.universalis.fr/encyclopedie/fardier-de-cugnot/',
    'mb': 'https://group.mercedes-benz.com/company/tradition/company-history/1885-1886.html',
    'dpma': 'https://dpma.de/dpma/veroeffentlichungen/patentefrauen/berthabenz/index.html',
    'onisr17': 'https://www.onisr.securite-routiere.gouv.fr/sites/default/files/2019-02/Grandes%20dates%20de%20la%20s%C3%A9curit%C3%A9%20routi%C3%A8re.pdf',
    'onisr19': 'https://www.onisr.securite-routiere.gouv.fr/sites/default/files/2019-09/Grandes%20dates%20de%20la%20s%C3%A9curit%C3%A9%20routi%C3%A8re.pdf',
    'onisr20': 'https://www.onisr.securite-routiere.gouv.fr/sites/default/files/2021-09/Les%20grandes%20dates%20de%20la%20s%C3%A9curit%C3%A9%20routi%C3%A8re%20bilan%202020.pdf',
    'eclair': 'https://laventure-association.com/en/article/zoom-on-lightning',
    'renault': 'https://theoriginals.renault.com/en/type-a',
    'jamais': 'https://fr.motor1.com/news/577523/jamais-contente-premiere-electrique-100kmh/',
    'hist_t': 'https://www.history.com/topics/inventions/model-t',
    'asme': 'https://www.asme.org/about-asme/who-we-are/engineering-history/landmarks/233-model-t',
    'hist_ch': 'https://www.history.com/this-day-in-history/October-7/moving-assembly-line-at-ford',
    'gend': 'https://www.gendarmerie.interieur.gouv.fr/gendinfo/histoire/1921-2021-les-gendarmes-et-le-code-de-la-route-un-siecle-d-histoire',
    'traction': 'https://www.media.stellantis.com/be-fr/citroen/press/citroen-celebre-les-90-ans-de-la-traction-avant-modele-emblematique-aux-100-brevets',
    'cox': 'https://fr.motor1.com/news/689208/production-volkswagen-coccinelle-arret-20ans/',
    '2cv': 'https://www.largus.fr/actualite-automobile/citroen-2cv-1948-la-deuche-fete-ses-75-ans-30029642.html',
    'ds': 'https://fr.wikipedia.org/wiki/Citro%C3%ABn_DS',
    'volvo': 'https://www.volvocars.com/us/media/press-releases/AB6920962B1525C9/',
    'mini': 'https://newatlas.com/automotive/happy-birthday-mini',
    'gouv50': 'https://www.info.gouv.fr/actualite/50-ans-de-securite-routiere',
    'an93': 'https://www.assemblee-nationale.fr/dyn/11/questions/QANR5L11QE2450.pdf',
    'prius': 'https://wardsauto.com/engines/groundbreaking-prius-hybrid-evolves-over-20-years',
    'ue2035': 'https://www.connaissancedesenergies.org/afp/la-fin-des-moteurs-thermiques-dans-lue-partir-de-2035-definitivement-validee-par-les-etats-membres-230328',
    'tesla': 'https://journalauto.com/constructeurs/la-voiture-la-plus-vendue-dans-le-monde-en-2023-est-une-tesla/',
    'tulip': 'https://rmsothebys.com/auctions/mo22/lots/p0025-1924-hispanosuiza-h6c-tulipwood-torpedo-by-nieuportastra',
    'delage': 'https://rmsothebys.com/auctions/mo26/lots/s0013-1937-delage-d8120-s-aerodynamic-coupe-by-pourtout/',
    'phantom': 'https://www.motor1.com/features/62272/concept-we-forgot-1938-phantom-corsair/',
    'pegaso': 'https://www.motor1.com/news/727325/pegaso-z102-concept-story/',
    'riviera': 'https://www.autocar.co.uk/node/351428',
    'boomerang': 'https://en.wikipedia.org/wiki/Maserati_Boomerang',
    'perret': 'https://www.britannica.com/biography/Auguste-Perret',
    'morisot': 'https://www.culture.gouv.fr/switchToLanguage/263136/fre-FR',
    'guyane': 'https://hist-geographie.dis.ac-guyane.fr/IMG/pdf/xviiie-xixe.pdf',
    'wikiart': 'https://Wikiart.org/en/popular-artists/text-list',
}

A, BV, AR, PE = 'Automobile', 'Belles voitures', 'Architectes', 'Peintres'

FICHES = [
    (1, A, 'Fardier de Cugnot', '1769', None, False, 4, False, "Premier véhicule qui avance sans chevaux : un chariot à vapeur pour tirer les canons. Il roule à 4 ou 5 km/h. La version de 1770 est au musée des Arts et Métiers.", 'univ_cugnot'),
    (2, A, 'Brevet de Carl Benz', '1886-01-29', None, False, 5, False, "Benz dépose le brevet n° 37435 de son véhicule à moteur à essence, considéré comme l'acte de naissance de l'automobile.", 'mb'),
    (3, A, 'Premier long trajet en voiture : Bertha Benz', '1888-08-05', None, False, 4, False, "Sans prévenir son mari, Bertha Benz conduit ses deux fils de Mannheim à Pforzheim, environ 105 km, puis revient quelques jours plus tard. Elle prouve que la voiture est utilisable.", 'dpma'),
    (4, A, 'Certificat de capacité à Paris', '1893-08-14', None, False, 3, False, "Le préfet Lépine impose un examen pour conduire dans Paris : c'est l'ancêtre du permis. Il est étendu à toute la France en 1899.", 'onisr17'),
    (5, A, "L'Éclair, première voiture sur pneus", '1895-06-11', None, False, 3, False, "Les frères Michelin engagent dans Paris-Bordeaux-Paris une voiture montée sur pneus gonflés. Elle arrive très en retard, mais l'idée s'impose.", 'eclair'),
    (6, A, 'Louis Renault monte la rue Lepic', '1898-12-24', None, False, 3, False, "Avec sa voiturette Type A, Louis Renault gravit la rue la plus raide de Montmartre et reçoit ses premières commandes le soir même.", 'renault'),
    (7, A, 'La Jamais Contente dépasse 100 km/h', '1899-04-29', None, False, 3, False, "À Achères, Camille Jenatzy atteint 105,88 km/h. La première voiture à passer les 100 km/h est électrique.", 'jamais'),
    (8, A, 'Création de Ford Motor Company', '1903-06-16', None, False, 3, False, "Henry Ford fonde son entreprise à Detroit, après deux tentatives qui ont échoué.", 'hist_t'),
    (9, A, 'Ford T', '1908-10-01', '1927-05-26', False, 5, False, "Première voiture que la classe moyenne peut acheter. Plus de 15 millions d'exemplaires.", 'asme'),
    (10, A, 'Chaîne de montage mobile chez Ford', '1913', None, False, 5, False, "À Highland Park, la voiture avance devant les ouvriers. Le temps de montage chute, le prix aussi. Toute l'industrie va copier la méthode.", 'hist_ch'),
    (11, A, 'Premier Code de la route', '1921-05-27', None, False, 4, False, "Un décret réunit enfin les règles de circulation : conduite à droite, dépassement par la gauche, priorité à droite. Rouler à droite était déjà imposé à Paris depuis 1804.", 'gend'),
    (12, A, 'Naissance du permis de conduire', '1922-12-31', None, False, 2, False, "Le certificat de capacité devient le permis de conduire, avec plusieurs catégories et un âge minimum de 18 ans pour l'auto.", 'u:https://fr.wikipedia.org/wiki/Permis_de_conduire_en_France'),
    (13, A, 'Premier feu rouge à Paris', '1923-05-05', None, False, 2, False, "Posé au croisement des boulevards Saint-Denis et Sébastopol.", 'u:https://fr.wikipedia.org/wiki/Feu_de_circulation'),
    (14, A, 'Citroën Traction Avant', '1934-04-18', '1957', False, 3, False, "Roues avant motrices, caisse d'une seule pièce, freins hydrauliques : la voiture « aux 100 brevets ».", 'traction'),
    (15, A, 'Volkswagen Coccinelle', '1938', '2003-07-30', False, 4, False, "Conçue par Ferdinand Porsche sous le régime nazi, produite en masse après 1945. La dernière sort de l'usine de Puebla, au Mexique.", 'cox'),
    (16, A, 'Citroën 2 CV', '1948-10-07', '1990-07-27', False, 4, False, "Présentée au Salon de Paris, fabriquée pendant 42 ans. La dernière sort de l'usine portugaise de Mangualde.", '2cv'),
    (17, A, 'Citroën DS', '1955-10-06', '1975-04-24', False, 3, False, "Présentée au Salon de Paris sous la verrière du Grand Palais, elle provoque un attroupement permanent. Fabriquée jusqu'en 1975.", 'ds'),
    (18, A, 'Ceinture à trois points (Volvo)', '1959-08-13', None, False, 4, False, "Inventée par Nils Bohlin, livrée en série sur une Volvo PV544. Volvo laisse le brevet libre ; elle a sauvé plus d'un million de vies.", 'volvo'),
    (19, A, 'Mini', '1959-08-26', '2000-10-04', False, 2, False, "Petite voiture très logeable conçue par Alec Issigonis, vendue d'abord sous les noms Austin Seven et Morris Mini-Minor. Fabriquée jusqu'en 2000.", 'mini'),
    (20, A, 'Ceinture obligatoire et 100 km/h sur route en France', '1973-07-01', None, False, 3, False, "Après 1972, année la plus meurtrière, la ceinture devient obligatoire à l'avant hors agglomération et la vitesse est limitée sur toutes les routes.", 'gouv50'),
    (21, A, '130 km/h sur autoroute', '1974-11-09', None, False, 2, False, "Limites fixées : 130 sur autoroute, 110 sur route à chaussées séparées, 90 ailleurs.", 'onisr19'),
    (22, A, 'Permis à points', '1992-07-01', None, False, 2, False, "Les infractions retirent des points du permis.", 'onisr20'),
    (23, A, 'Pot catalytique obligatoire', '1993-01-01', None, False, 2, False, "Toutes les voitures à essence neuves en sont équipées (norme Euro 1). Les diesels suivent en 1997.", 'an93'),
    (24, A, 'Toyota Prius, première hybride de série', '1997-12-10', None, False, 4, False, "Moteur à essence et moteur électrique combinés. Lancée au Japon pendant la conférence de Kyoto sur le climat.", 'prius'),
    (25, A, "L'UE vote la fin des voitures thermiques neuves en 2035", '2023-03-28', None, False, 3, False, "Vote final des États membres. En décembre 2025, la Commission propose d'assouplir la règle ; en novembre 2026, la commission environnement du Parlement vote une baisse de 100 % à 87,5 % des émissions en 2035. Vote final encore attendu.", 'ue2035'),
    (26, A, 'Ford F-Series (pick-up)', '1948', 'en cours', False, 4, False, "Gamme de pick-up américains. Environ 43 millions vendus : deuxième nom de voiture le plus vendu de l'histoire, n° 1 aux États-Unis depuis des décennies.", 'u:https://fr.wikipedia.org/wiki/Ford_F-Series'),
    (27, A, 'Toyota Corolla', '1966', 'en cours', False, 5, False, "La voiture la plus vendue de l'histoire : environ 50 millions d'exemplaires, sur douze générations, dans plus de 150 pays.", 'u:https://fr.wikipedia.org/wiki/Toyota_Corolla'),
    (28, A, 'La Coccinelle dépasse la Ford T', '1972-02-17', None, False, 2, False, "Avec son 15 007 034e exemplaire, la Coccinelle devient la voiture la plus produite de son temps. Record repris plus tard par la Corolla.", 'u:https://fr.wikipedia.org/wiki/Volkswagen_Coccinelle'),
    (29, A, 'Honda Civic', '1972', 'en cours', False, 3, False, "Premier grand succès de Honda en voiture, alors que la marque songeait à arrêter. Environ 28 millions vendus.", 'u:https://fr.wikipedia.org/wiki/Honda_Civic'),
    (30, A, 'Volkswagen Passat', '1973', 'en cours', False, 2, False, "Berline familiale de Volkswagen, environ 34 millions vendus.", 'u:https://fr.wikipedia.org/wiki/Volkswagen_Passat'),
    (31, A, 'Volkswagen Golf', '1974', 'en cours', False, 4, False, "Remplaçante de la Coccinelle, huit générations. Environ 37 millions vendus.", 'u:https://fr.wikipedia.org/wiki/Volkswagen_Golf'),
    (32, A, 'Tesla Model Y, n° 1 mondial', '2023', None, False, 3, False, "Première fois qu'une voiture électrique est la plus vendue au monde sur une année : 1,23 million d'exemplaires.", 'tesla'),

    (33, BV, 'Hispano-Suiza H6C « Tulipwood »', '1924', None, False, 1, False, "Carrosserie en bois de tulipier, commandée par le pilote André Dubonnet, qui la fait courir à la Targa Florio.", 'tulip'),
    (34, BV, 'Bugatti Royale « Coupé Napoléon »', '1929', None, True, 1, False, "Exemplaire personnel d'Ettore Bugatti de son immense Royale. Choisie par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Bugatti_Type_41'),
    (35, BV, 'Mercedes-Benz 500K', '1934', None, False, 1, False, "Grande routière de luxe allemande des années 1930. Choisie par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Mercedes-Benz_W_29'),
    (36, BV, 'Alfa Romeo 8C 2900', '1935', None, False, 2, False, "Sportive italienne d'avant-guerre, 6e du classement d'Autocar.", 'u:https://fr.wikipedia.org/wiki/Alfa_Romeo_8C_2900'),
    (37, BV, 'Cord 810', '1935', None, False, 1, False, "Américaine à phares escamotables et sans calandre apparente. Choisie par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Cord_810/812'),
    (38, BV, 'Bugatti Type 57SC Atlantic', '1936', None, False, 2, False, "Quatre exemplaires, reconnaissables à l'arête rivetée qui court sur le toit.", 'u:https://fr.wikipedia.org/wiki/Bugatti_Atlantic'),
    (39, BV, 'Delage D8-120 S (Pourtout)', '1937', None, False, 1, False, "Coupé aérodynamique français, voiture personnelle de Louis Delage. Prix du plus beau à Pebble Beach en 2005.", 'delage'),
    (40, BV, 'Phantom Corsair', '1938', None, False, 1, False, "Prototype unique de Rust Heinz, petit-fils du fondateur de Heinz, mort avant de pouvoir le produire.", 'phantom'),
    (41, BV, 'BMW 328 Mille Miglia', '1940', None, False, 1, False, "Coupé de course allemand profilé. Choisi par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/BMW_328'),
    (42, BV, 'Ferrari 166 Barchetta', '1948', None, False, 1, False, "Petite barquette italienne des débuts de Ferrari. Choisie par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Ferrari_166_S'),
    (43, BV, 'Jaguar XK120', '1948', None, False, 2, False, "Roadster anglais, classé 2e ex aequo par le panel de designers.", 'u:https://fr.wikipedia.org/wiki/Jaguar_XK120'),
    (44, BV, 'Bentley R-Type Continental', '1952', None, False, 1, False, "Grand coupé anglais à poupe fuyante. Choisi par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Bentley_R_Type'),
    (45, BV, 'Pegaso Z-102 « Thrill »', '1953', None, False, 1, False, "Exemplaire unique espagnol carrossé par Touring, présenté au Salon de Turin.", 'pegaso'),
    (46, BV, 'Bertone BAT 5', '1953', None, False, 1, False, "Étude aérodynamique sur base Alfa Romeo, aux ailerons arrière recourbés. Choisie par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Alfa_Romeo_BAT'),
    (47, BV, 'Mercedes-Benz 300 SL « papillon »', '1954', None, False, 3, False, "Ses portes qui s'ouvrent vers le haut lui ont donné son surnom. Choix de Giorgetto Giugiaro.", 'u:https://fr.wikipedia.org/wiki/Mercedes-Benz_300_SL'),
    (48, BV, 'Jaguar XKSS', '1957', None, False, 1, False, "Version route de la Jaguar Type D de course. Choisie par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Jaguar_XKSS'),
    (49, BV, 'Lotus Elite', '1957', None, False, 1, False, "Petit coupé anglais à caisse en fibre de verre, classé dans le top 10 du panel.", 'u:https://en.wikipedia.org/wiki/Lotus_Elite'),
    (50, BV, 'Ferrari 250 GT California', '1957', None, True, 2, False, "Cabriolet italien, 2e du classement de Total Car Score.", 'u:https://fr.wikipedia.org/wiki/Ferrari_250_GT_California_Spyder'),
    (51, BV, 'Ferrari 250 GT SWB', '1959', None, False, 2, False, "Berlinette à châssis court, top 10 du panel et 3e chez Autocar.", 'u:https://fr.wikipedia.org/wiki/Ferrari_250_GT_Berlinetta_SWB'),
    (52, BV, 'Aston Martin DB4 GT Zagato', '1960', None, False, 1, False, "Version allégée carrossée par Zagato, 9e chez Autocar.", 'u:https://fr.wikipedia.org/wiki/Aston_Martin_DB4_GT_Zagato'),
    (53, BV, 'Jaguar Type E', '1961', None, False, 3, False, "Présentée au Salon de Genève. 1re des classements du Telegraph et d'Autocar ; Enzo Ferrari l'aurait jugée la plus belle voiture du monde.", 'u:https://fr.wikipedia.org/wiki/Jaguar_Type_E'),
    (54, BV, 'Lincoln Continental', '1961', None, False, 1, False, "Grande berline américaine aux lignes tendues. Choisie par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Lincoln_Continental'),
    (55, BV, 'Lagonda Rapide', '1961', None, False, 1, False, "Berline anglaise de luxe. Choisie par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Lagonda_Rapide'),
    (56, BV, 'Triumph TR4', '1961', None, False, 1, False, "Roadster anglais populaire, dessiné par Michelotti. Choisi par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Triumph_TR4'),
    (57, BV, 'AC Cobra', '1962', None, False, 2, False, "Roadster anglais à moteur V8 américain, 7e chez Autocar.", 'u:https://fr.wikipedia.org/wiki/AC_Cobra'),
    (58, BV, 'Ferrari 250 GTO', '1962', None, False, 2, False, "Ferrari de course pour la route, l'une des voitures les plus chères du monde aux enchères.", 'u:https://fr.wikipedia.org/wiki/Ferrari_250_GTO'),
    (59, BV, 'Ferrari 250 GT Lusso', '1962', None, False, 1, False, "Coupé de grand tourisme, top 10 du panel de designers.", 'u:https://fr.wikipedia.org/wiki/Ferrari_250_GT_Lusso'),
    (60, BV, 'Lotus Elan', '1962', None, False, 1, False, "Petit roadster anglais léger, top 10 du panel de designers.", 'u:https://fr.wikipedia.org/wiki/Lotus_Elan'),
    (61, BV, 'Buick Riviera', '1963', None, False, 1, False, "Coupé américain sobre, à rebours des ailerons de l'époque.", 'riviera'),
    (62, BV, 'Chevrolet Corvette Sting Ray', '1963', None, False, 2, False, "Coupé américain à lunette arrière en deux parties, 3e chez Total Car Score.", 'u:https://fr.wikipedia.org/wiki/Chevrolet_Corvette'),
    (63, BV, 'Aston Martin DB5', '1963', None, False, 2, False, "La voiture de James Bond, 4e chez Total Car Score.", 'u:https://fr.wikipedia.org/wiki/Aston_Martin_DB5'),
    (64, BV, 'Porsche 911', '1963', None, False, 3, False, "Présentée au Salon de Francfort, toujours produite. 5e chez Autocar, toutes versions confondues.", 'u:https://fr.wikipedia.org/wiki/Porsche_911'),
    (65, BV, 'Ford GT40', '1964', None, False, 2, False, "Voiture de course américaine faite pour battre Ferrari au Mans.", 'u:https://fr.wikipedia.org/wiki/Ford_GT40'),
    (66, BV, 'Ferrari 275 GTB', '1964', None, False, 2, False, "Berlinette classée 2e ex aequo par le panel de designers.", 'u:https://fr.wikipedia.org/wiki/Ferrari_275'),
    (67, BV, 'Alfa Romeo Canguro', '1964', None, False, 1, False, "Prototype de Bertone dessiné par Giugiaro. Choisi par un panel de designers.", 'u:https://en.wikipedia.org/wiki/Alfa_Romeo_Canguro'),
    (68, BV, 'Lamborghini Miura', '1966', None, False, 3, False, "Moteur central derrière les passagers, « cils » autour des phares : souvent appelée la première supercar.", 'u:https://fr.wikipedia.org/wiki/Lamborghini_Miura'),
    (69, BV, 'Ferrari Dino 206 S', '1966', None, False, 1, False, "Petite voiture de course. Choisie par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Dino_206_S'),
    (70, BV, 'Ferrari 330 P3/4', '1967', None, False, 1, False, "Voiture de course, choix de Giorgetto Giugiaro parmi les modèles de compétition.", 'u:https://en.wikipedia.org/wiki/Ferrari_P'),
    (71, BV, 'Alfa Romeo 33 Stradale', '1967', None, False, 2, False, "Dessinée par Franco Scaglione, 18 exemplaires.", 'u:https://en.wikipedia.org/wiki/Alfa_Romeo_33_Stradale'),
    (72, BV, 'Lamborghini Marzal (Bertone)', '1967', None, False, 1, False, "Prototype aux portes et surfaces vitrées. Choisi par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Lamborghini_Marzal'),
    (73, BV, 'Ferrari P6', '1968', None, False, 1, False, "Prototype de Pininfarina. Choisi par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Ferrari_P6'),
    (74, BV, 'Jaguar XJ6', '1968', None, False, 1, False, "Berline anglaise basse et longue. Choisie par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Jaguar_XJ'),
    (75, BV, 'Ferrari Dino 246 GT', '1969', None, False, 2, False, "Petite berlinette, 4e du classement des lecteurs du Telegraph (avec la 206).", 'u:https://en.wikipedia.org/wiki/Dino_206_GT_and_246_GT'),
    (76, BV, 'Maserati Boomerang', '1971', None, False, 1, False, "Concept en forme de coin de Giugiaro, exemplaire unique. Maquette à Turin en 1971, roulante à Genève en 1972.", 'boomerang'),
    (77, BV, 'Lamborghini Countach', '1971', None, False, 2, False, "Silhouette en coin et portes en élytre, dessinée par Marcello Gandini. Prototype présenté à Genève.", 'u:https://fr.wikipedia.org/wiki/Lamborghini_Countach'),
    (78, BV, 'Maserati Khamsin', '1972', None, False, 1, False, "Coupé de grand tourisme dessiné chez Bertone. Choisi par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Maserati_Khamsin'),
    (79, BV, 'Lancia Stratos', '1973', None, True, 1, False, "Voiture de rallye très courte en forme de coin. Choisie par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Lancia_Stratos'),
    (80, BV, 'Bentley Continental GT', '2003', None, False, 1, False, "Grand coupé anglais moderne. Choisi par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Bentley_Continental_GT'),
    (81, BV, 'Lamborghini Gallardo', '2003', None, False, 1, False, "Lamborghini « d'entrée de gamme » des années 2000. Choisie par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Lamborghini_Gallardo'),
    (82, BV, 'Aston Martin DB9', '2004', None, False, 1, False, "Grand coupé anglais. Choisi par un panel de designers.", 'u:https://fr.wikipedia.org/wiki/Aston_Martin_DB9'),
    (83, AR, 'Imhotep', '-2650', None, True, 4, False, "Architecte du pharaon Djéser, à qui l'on attribue la pyramide à degrés de Saqqarah, première grande construction en pierre. Dates de vie inconnues.", 'u:https://fr.wikipedia.org/wiki/Imhotep'),
    (84, AR, 'Ictinos', '-450', None, True, 3, False, "Architecte grec du Parthénon d'Athènes. Actif au milieu du Ve siècle av. J.-C.", 'u:https://fr.wikipedia.org/wiki/Ictinos'),
    (85, AR, 'Vitruve', '-80', '-15', True, 3, True, "Architecte romain, auteur du seul traité d'architecture antique conservé, « De architectura ». Mort après -15.", 'u:https://fr.wikipedia.org/wiki/Vitruve'),
    (86, AR, 'Apollodore de Damas', '100', None, True, 2, False, "Architecte de l'empereur Trajan : forum et colonne Trajane à Rome. Actif au IIe siècle.", 'u:https://fr.wikipedia.org/wiki/Apollodore_de_Damas'),
    (87, AR, 'Anthémius de Tralles', '474', '533', True, 2, True, "Avec Isidore de Milet, bâtit Sainte-Sophie de Constantinople. Mort entre 533 et 558.", 'u:https://fr.wikipedia.org/wiki/Anth%C3%A9mius_de_Tralles'),
    (88, AR, 'Isidore de Milet', '532', None, True, 2, False, "Coarchitecte de Sainte-Sophie de Constantinople. Actif au VIe siècle.", 'u:https://fr.wikipedia.org/wiki/Isidore_de_Milet'),
    (89, AR, 'Villard de Honnecourt', '1230', None, True, 2, False, "Maître d'œuvre picard, connu par son carnet de dessins de cathédrales gothiques. Actif au XIIIe siècle.", 'u:https://fr.wikipedia.org/wiki/Villard_de_Honnecourt'),
    (90, AR, 'Filippo Brunelleschi', '1377', '1446', False, 4, True, "Coupole de la cathédrale de Florence. Il ouvre la Renaissance en architecture.", 'u:https://fr.wikipedia.org/wiki/Filippo_Brunelleschi'),
    (91, AR, 'Leon Battista Alberti', '1404', '1472', False, 2, True, "Théoricien de la Renaissance, façade de Santa Maria Novella à Florence.", 'u:https://fr.wikipedia.org/wiki/Leon_Battista_Alberti'),
    (92, AR, 'Donato Bramante', '1444', '1514', False, 3, True, "Premier plan de la basilique Saint-Pierre de Rome.", 'u:https://fr.wikipedia.org/wiki/Bramante'),
    (93, AR, 'Mimar Sinan', '1489', '1588', True, 3, True, "Architecte des sultans ottomans : mosquées Süleymaniye à Istanbul et Selimiye à Edirne. Naissance vers 1489.", 'u:https://fr.wikipedia.org/wiki/Sinan'),
    (94, AR, 'Andrea Palladio', '1508', '1580', False, 3, True, "Villas de Vénétie et Teatro Olimpico. Son style a été copié dans le monde entier.", 'u:https://fr.wikipedia.org/wiki/Andrea_Palladio'),
    (95, AR, 'François Mansart', '1598', '1666', False, 2, True, "Classicisme français, château de Maisons. A donné son nom aux toits « à la Mansart ».", 'u:https://fr.wikipedia.org/wiki/Fran%C3%A7ois_Mansart'),
    (96, AR, 'Gian Lorenzo Bernini (le Bernin)', '1598', '1680', False, 3, True, "Colonnade de la place Saint-Pierre de Rome. Aussi grand sculpteur.", 'u:https://fr.wikipedia.org/wiki/Le_Bernin'),
    (97, AR, 'Francesco Borromini', '1599', '1667', False, 2, True, "Baroque romain, église Saint-Charles-aux-Quatre-Fontaines. Rival du Bernin.", 'u:https://fr.wikipedia.org/wiki/Francesco_Borromini'),
    (98, AR, 'Louis Le Vau', '1612', '1670', False, 2, True, "Château de Vaux-le-Vicomte, premiers travaux de Versailles.", 'u:https://fr.wikipedia.org/wiki/Louis_Le_Vau'),
    (99, AR, 'Christopher Wren', '1632', '1723', False, 3, True, "Cathédrale Saint-Paul de Londres, reconstruite après le grand incendie de 1666.", 'u:https://fr.wikipedia.org/wiki/Christopher_Wren'),
    (100, AR, 'Jules Hardouin-Mansart', '1646', '1708', False, 3, True, "Galerie des Glaces de Versailles, dôme des Invalides, place Vendôme.", 'u:https://fr.wikipedia.org/wiki/Jules_Hardouin-Mansart'),
    (101, AR, 'Ange-Jacques Gabriel', '1698', '1782', False, 2, True, "Place de la Concorde et Petit Trianon.", 'u:https://fr.wikipedia.org/wiki/Ange-Jacques_Gabriel'),
    (102, AR, 'Claude-Nicolas Ledoux', '1736', '1806', False, 2, True, "Saline royale d'Arc-et-Senans, barrières de l'octroi de Paris.", 'u:https://fr.wikipedia.org/wiki/Claude-Nicolas_Ledoux'),
    (103, AR, 'Karl Friedrich Schinkel', '1781', '1841', False, 2, True, "Néoclassicisme allemand, Altes Museum de Berlin.", 'u:https://fr.wikipedia.org/wiki/Karl_Friedrich_Schinkel'),
    (104, AR, 'Eugène Viollet-le-Duc', '1814', '1879', False, 3, True, "Restaurateur de Notre-Dame de Paris, de la Cité de Carcassonne et de la basilique de Vézelay.", 'u:https://fr.wikipedia.org/wiki/Eug%C3%A8ne_Viollet-le-Duc'),
    (105, AR, 'Charles Garnier', '1825', '1898', False, 3, True, "Opéra de Paris, appelé aujourd'hui palais Garnier.", 'u:https://fr.wikipedia.org/wiki/Charles_Garnier_(architecte)'),
    (106, AR, 'Otto Wagner', '1841', '1918', False, 2, True, "Modernisme viennois, stations du métro de Vienne.", 'u:https://fr.wikipedia.org/wiki/Otto_Wagner'),
    (107, AR, 'Antoni Gaudí', '1852', '1926', False, 4, True, "Sagrada Família et parc Güell à Barcelone.", 'u:https://fr.wikipedia.org/wiki/Antoni_Gaud%C3%AD'),
    (108, AR, 'Louis Sullivan', '1856', '1924', False, 2, True, "Pionnier des gratte-ciel à Chicago. On lui doit la formule « la forme suit la fonction ».", 'u:https://fr.wikipedia.org/wiki/Louis_Sullivan'),
    (109, AR, 'Victor Horta', '1861', '1947', False, 2, True, "Art nouveau à Bruxelles, hôtel Tassel.", 'u:https://fr.wikipedia.org/wiki/Victor_Horta'),
    (110, AR, 'Hector Guimard', '1867', '1942', False, 2, True, "Art nouveau français, entrées du métro de Paris.", 'u:https://fr.wikipedia.org/wiki/Hector_Guimard'),
    (111, AR, 'Frank Lloyd Wright', '1867', '1959', False, 4, True, "Maison sur la cascade et musée Guggenheim de New York.", 'u:https://fr.wikipedia.org/wiki/Frank_Lloyd_Wright'),
    (112, AR, 'Auguste Perret', '1874-02-12', '1954-02-25', False, 3, True, "Pionnier du béton armé : théâtre des Champs-Élysées, reconstruction du Havre.", 'perret'),
    (113, AR, 'Walter Gropius', '1883', '1969', False, 3, True, "Fondateur de l'école du Bauhaus en Allemagne.", 'u:https://fr.wikipedia.org/wiki/Walter_Gropius'),
    (114, AR, 'Ludwig Mies van der Rohe', '1886', '1969', False, 3, True, "Pavillon de Barcelone, Seagram Building à New York. On lui doit la formule « less is more ».", 'u:https://fr.wikipedia.org/wiki/Ludwig_Mies_van_der_Rohe'),
    (115, AR, 'Robert Mallet-Stevens', '1886', '1945', False, 1, True, "Modernisme français, villa Noailles à Hyères, rue Mallet-Stevens à Paris.", 'u:https://fr.wikipedia.org/wiki/Robert_Mallet-Stevens'),
    (116, AR, 'Le Corbusier', '1887', '1965', False, 4, True, "Villa Savoye, Cité radieuse de Marseille, chapelle de Ronchamp.", 'u:https://fr.wikipedia.org/wiki/Le_Corbusier'),
    (117, AR, 'Alvar Aalto', '1898', '1976', False, 2, True, "Modernisme finlandais, sanatorium de Paimio.", 'u:https://fr.wikipedia.org/wiki/Alvar_Aalto'),
    (118, AR, 'Louis Kahn', '1901', '1974', False, 2, True, "Institut Salk en Californie, parlement de Dacca. Né en 1901 ou 1902.", 'u:https://fr.wikipedia.org/wiki/Louis_Kahn_(architecte)'),
    (119, AR, 'Oscar Niemeyer', '1907', '2012', False, 3, True, "Bâtiments de Brasília, siège du Parti communiste à Paris. Mort à 104 ans.", 'u:https://fr.wikipedia.org/wiki/Oscar_Niemeyer'),
    (120, AR, 'Eero Saarinen', '1910', '1961', False, 2, True, "Gateway Arch de Saint-Louis, terminal TWA de New York.", 'u:https://fr.wikipedia.org/wiki/Eero_Saarinen'),
    (121, AR, 'Kenzo Tange', '1913', '2005', False, 2, True, "Parc et musée du Mémorial de la paix d'Hiroshima, stades olympiques de Tokyo 1964.", 'u:https://fr.wikipedia.org/wiki/Kenz%C5%8D_Tange'),
    (122, AR, 'Ieoh Ming Pei', '1917', '2019', False, 3, True, "Pyramide du Louvre.", 'u:https://fr.wikipedia.org/wiki/Ieoh_Ming_Pei'),
    (123, AR, 'Jørn Utzon', '1918', '2008', False, 3, True, "Opéra de Sydney.", 'u:https://fr.wikipedia.org/wiki/J%C3%B8rn_Utzon'),
    (124, AR, 'Frank Gehry', '1929', '2025', False, 3, True, "Musée Guggenheim de Bilbao, Fondation Louis-Vuitton à Paris.", 'u:https://fr.wikipedia.org/wiki/Frank_Gehry'),
    (125, AR, 'Richard Rogers', '1933', '2021', False, 2, True, "Centre Pompidou avec Renzo Piano, Lloyd's à Londres.", 'u:https://fr.wikipedia.org/wiki/Richard_Rogers'),
    (126, AR, 'Norman Foster', '1935', 'en cours', False, 3, True, "Viaduc de Millau, coupole du Reichstag à Berlin.", 'u:https://fr.wikipedia.org/wiki/Norman_Foster_(architecte)'),
    (127, AR, 'Renzo Piano', '1937', 'en cours', False, 3, True, "Centre Pompidou avec Richard Rogers, Shard de Londres.", 'u:https://fr.wikipedia.org/wiki/Renzo_Piano'),
    (128, AR, 'Tadao Ando', '1941', 'en cours', False, 2, True, "Béton lisse et lumière : église de la Lumière près d'Osaka, Bourse de commerce à Paris.", 'u:https://fr.wikipedia.org/wiki/Tadao_And%C5%8D'),
    (129, AR, 'Rem Koolhaas', '1944', 'en cours', False, 2, True, "Siège de la télévision chinoise CCTV à Pékin, Casa da Música à Porto.", 'u:https://fr.wikipedia.org/wiki/Rem_Koolhaas'),
    (130, AR, 'Christian de Portzamparc', '1944', 'en cours', False, 2, True, "Cité de la musique à Paris. Premier Français à recevoir le prix Pritzker (1994).", 'u:https://fr.wikipedia.org/wiki/Christian_de_Portzamparc'),
    (131, AR, 'Jean Nouvel', '1945', 'en cours', False, 3, True, "Institut du monde arabe, musée du quai Branly, Louvre Abu Dhabi.", 'u:https://fr.wikipedia.org/wiki/Jean_Nouvel'),
    (132, AR, 'Zaha Hadid', '1950', '2016', False, 3, True, "Première femme à recevoir le prix Pritzker (2004). Centre Heydar Aliyev à Bakou.", 'u:https://fr.wikipedia.org/wiki/Zaha_Hadid'),
    (133, PE, 'Giotto', '1267', '1337', True, 3, True, "Fresques de la chapelle Scrovegni à Padoue. Il rompt avec l'art byzantin. Naissance vers 1267, parfois 1276.", 'u:https://fr.wikipedia.org/wiki/Giotto_di_Bondone'),
    (134, PE, 'Jan van Eyck', '1390', '1441', True, 3, True, "Peintre flamand, retable de l'Agneau mystique à Gand. Maître de la peinture à l'huile.", 'u:https://fr.wikipedia.org/wiki/Jan_van_Eyck'),
    (135, PE, 'Fra Angelico', '1400', '1455', True, 2, True, "Moine peintre florentin, fresques du couvent San Marco. Né entre 1395 et 1400.", 'u:https://fr.wikipedia.org/wiki/Fra_Angelico'),
    (136, PE, 'Sandro Botticelli', '1445', '1510', True, 3, True, "La Naissance de Vénus, le Printemps.", 'u:https://fr.wikipedia.org/wiki/Sandro_Botticelli'),
    (137, PE, 'Jérôme Bosch', '1450', '1516', False, 2, True, "Le Jardin des délices, peuplé de créatures étranges.", 'u:https://fr.wikipedia.org/wiki/J%C3%A9r%C3%B4me_Bosch'),
    (138, PE, 'Léonard de Vinci', '1452', '1519', False, 5, True, "La Joconde, la Cène. Aussi ingénieur et savant ; mort en France, à Amboise.", 'u:https://fr.wikipedia.org/wiki/L%C3%A9onard_de_Vinci'),
    (139, PE, 'Albrecht Dürer', '1471', '1528', False, 3, True, "Grand maître allemand de la gravure et de l'autoportrait.", 'u:https://fr.wikipedia.org/wiki/Albrecht_D%C3%BCrer'),
    (140, PE, 'Michel-Ange', '1475', '1564', False, 5, True, "Plafond de la chapelle Sixtine, sculpture du David, coupole de Saint-Pierre.", 'u:https://fr.wikipedia.org/wiki/Michel-Ange'),
    (141, PE, 'Raphaël', '1483', '1520', False, 4, True, "L'École d'Athènes au Vatican.", 'u:https://fr.wikipedia.org/wiki/Rapha%C3%ABl_(peintre)'),
    (142, PE, 'Titien', '1488', '1576', True, 3, True, "Maître de la couleur à Venise.", 'u:https://fr.wikipedia.org/wiki/Titien'),
    (143, PE, "Pieter Bruegel l'Ancien", '1525', '1569', True, 3, True, "Scènes de la vie paysanne flamande, la Tour de Babel.", 'u:https://fr.wikipedia.org/wiki/Pieter_Brueghel_l%27Ancien'),
    (144, PE, 'Le Greco', '1541', '1614', False, 2, True, "Peintre crétois installé à Tolède, figures allongées.", 'u:https://fr.wikipedia.org/wiki/Le_Greco'),
    (145, PE, 'Le Caravage', '1571', '1610', False, 3, True, "Contrastes violents d'ombre et de lumière, modèles pris dans la rue.", 'u:https://fr.wikipedia.org/wiki/Le_Caravage'),
    (146, PE, 'Pierre Paul Rubens', '1577', '1640', False, 3, True, "Baroque flamand, cycle de Marie de Médicis au Louvre.", 'u:https://fr.wikipedia.org/wiki/Pierre_Paul_Rubens'),
    (147, PE, 'Artemisia Gentileschi', '1593', '1656', False, 2, True, "Peintre baroque italienne, Judith décapitant Holopherne. Morte vers 1654-1656.", 'u:https://fr.wikipedia.org/wiki/Artemisia_Gentileschi'),
    (148, PE, 'Georges de La Tour', '1593', '1652', False, 2, True, "Peintre lorrain des scènes à la bougie.", 'u:https://fr.wikipedia.org/wiki/Georges_de_La_Tour'),
    (149, PE, 'Nicolas Poussin', '1594', '1665', False, 2, True, "Classicisme français, Les Bergers d'Arcadie.", 'u:https://fr.wikipedia.org/wiki/Nicolas_Poussin'),
    (150, PE, 'Diego Velázquez', '1599', '1660', False, 4, True, "Les Ménines, peintre de la cour d'Espagne.", 'u:https://fr.wikipedia.org/wiki/Diego_V%C3%A9lasquez'),
    (151, PE, 'Rembrandt', '1606', '1669', False, 4, True, "La Ronde de nuit, nombreux autoportraits.", 'u:https://fr.wikipedia.org/wiki/Rembrandt'),
    (152, PE, 'Johannes Vermeer', '1632', '1675', False, 3, True, "La Jeune Fille à la perle, La Laitière.", 'u:https://fr.wikipedia.org/wiki/Johannes_Vermeer'),
    (153, PE, 'Antoine Watteau', '1684', '1721', False, 2, True, "Fêtes galantes, Pèlerinage à l'île de Cythère.", 'u:https://fr.wikipedia.org/wiki/Antoine_Watteau'),
    (154, PE, 'Jean-Honoré Fragonard', '1732', '1806', False, 2, True, "Les Hasards heureux de l'escarpolette.", 'u:https://fr.wikipedia.org/wiki/Jean-Honor%C3%A9_Fragonard'),
    (155, PE, 'Francisco de Goya', '1746', '1828', False, 3, True, "Le Tres de Mayo, peintures noires.", 'u:https://fr.wikipedia.org/wiki/Francisco_de_Goya'),
    (156, PE, 'Jacques-Louis David', '1748', '1825', False, 3, True, "Le Sacre de Napoléon, La Mort de Marat.", 'u:https://fr.wikipedia.org/wiki/Jacques-Louis_David'),
    (157, PE, 'Élisabeth Vigée Le Brun', '1755', '1842', False, 2, True, "Portraitiste de Marie-Antoinette.", 'u:https://fr.wikipedia.org/wiki/%C3%89lisabeth_Vig%C3%A9e_Le_Brun'),
    (158, PE, 'William Turner', '1775', '1851', False, 3, True, "Paysages de lumière et de tempête, précurseur de l'impressionnisme.", 'u:https://fr.wikipedia.org/wiki/William_Turner'),
    (159, PE, 'Jean-Auguste-Dominique Ingres', '1780', '1867', False, 2, True, "La Grande Odalisque, Le Bain turc.", 'u:https://fr.wikipedia.org/wiki/Jean-Auguste-Dominique_Ingres'),
    (160, PE, 'Eugène Delacroix', '1798', '1863', False, 3, True, "La Liberté guidant le peuple.", 'u:https://fr.wikipedia.org/wiki/Eug%C3%A8ne_Delacroix'),
    (161, PE, 'Gustave Courbet', '1819', '1877', False, 3, True, "Chef du réalisme : Un enterrement à Ornans.", 'u:https://fr.wikipedia.org/wiki/Gustave_Courbet'),
    (162, PE, 'Édouard Manet', '1832', '1883', False, 3, True, "Le Déjeuner sur l'herbe, Olympia. Précurseur de l'impressionnisme.", 'u:https://fr.wikipedia.org/wiki/%C3%89douard_Manet'),
    (163, PE, 'Edgar Degas', '1834', '1917', False, 3, True, "Danseuses de l'Opéra, scènes de courses.", 'u:https://fr.wikipedia.org/wiki/Edgar_Degas'),
    (164, PE, 'Paul Cézanne', '1839', '1906', False, 3, True, "La montagne Sainte-Victoire. Ouvre la voie au cubisme.", 'u:https://fr.wikipedia.org/wiki/Paul_C%C3%A9zanne'),
    (165, PE, 'Claude Monet', '1840', '1926', False, 5, True, "Impression, soleil levant donne son nom à l'impressionnisme. Les Nymphéas.", 'u:https://fr.wikipedia.org/wiki/Claude_Monet'),
    (166, PE, 'Berthe Morisot', '1841', '1895', False, 2, True, "Peintre impressionniste, présente à presque toutes leurs expositions.", 'morisot'),
    (167, PE, 'Pierre-Auguste Renoir', '1841', '1919', False, 3, True, "Bal du moulin de la Galette.", 'u:https://fr.wikipedia.org/wiki/Auguste_Renoir'),
    (168, PE, 'Paul Gauguin', '1848', '1903', False, 3, True, "Pont-Aven puis Tahiti et les Marquises, couleurs en aplats.", 'u:https://fr.wikipedia.org/wiki/Paul_Gauguin'),
    (169, PE, 'Vincent van Gogh', '1853', '1890', False, 5, True, "Les Tournesols, La Nuit étoilée. Mort à Auvers-sur-Oise.", 'u:https://fr.wikipedia.org/wiki/Vincent_van_Gogh'),
    (170, PE, 'Gustav Klimt', '1862', '1918', False, 3, True, "Le Baiser, période dorée à Vienne.", 'u:https://fr.wikipedia.org/wiki/Gustav_Klimt'),
    (171, PE, 'Edvard Munch', '1863', '1944', False, 3, True, "Le Cri.", 'guyane'),
    (172, PE, 'Henri de Toulouse-Lautrec', '1864', '1901', False, 2, True, "Affiches et scènes du Moulin-Rouge.", 'u:https://fr.wikipedia.org/wiki/Henri_de_Toulouse-Lautrec'),
    (173, PE, 'Wassily Kandinsky', '1866', '1944', False, 3, True, "Pionnier de la peinture abstraite.", 'u:https://fr.wikipedia.org/wiki/Vassily_Kandinsky'),
    (174, PE, 'Henri Matisse', '1869', '1954', False, 4, True, "Chef du fauvisme, papiers découpés de la fin de sa vie.", 'u:https://fr.wikipedia.org/wiki/Henri_Matisse'),
    (175, PE, 'Pablo Picasso', '1881', '1973', False, 5, True, "Les Demoiselles d'Avignon, Guernica. Cofondateur du cubisme.", 'u:https://fr.wikipedia.org/wiki/Pablo_Picasso'),
    (176, PE, 'Marc Chagall', '1887', '1985', False, 3, True, "Personnages qui volent, plafond de l'Opéra Garnier.", 'u:https://fr.wikipedia.org/wiki/Marc_Chagall'),
    (177, PE, 'René Magritte', '1898', '1967', False, 3, True, "Surréaliste belge : « Ceci n'est pas une pipe ».", 'wikiart'),
    (178, PE, 'Salvador Dalí', '1904', '1989', False, 4, True, "Surréaliste espagnol, montres molles de La Persistance de la mémoire.", 'u:https://fr.wikipedia.org/wiki/Salvador_Dal%C3%AD'),
    (179, PE, 'Frida Kahlo', '1907', '1954', False, 3, True, "Peintre mexicaine, célèbre pour ses autoportraits.", 'u:https://fr.wikipedia.org/wiki/Frida_Kahlo'),
    (180, PE, 'Jackson Pollock', '1912', '1956', False, 2, True, "Peinture projetée au sol (dripping), expressionnisme abstrait américain.", 'u:https://fr.wikipedia.org/wiki/Jackson_Pollock'),
    (181, PE, 'Pierre Soulages', '1919', '2022', False, 2, True, "Peintre de l'« outrenoir », mort à 102 ans. Musée à Rodez.", 'u:https://fr.wikipedia.org/wiki/Pierre_Soulages'),
    (182, PE, 'Andy Warhol', '1928', '1987', False, 3, True, "Pop art : boîtes de soupe Campbell, portraits de Marilyn.", 'u:https://fr.wikipedia.org/wiki/Andy_Warhol'),
]


S.update({
    'aotm96': 'https://www.albumoftheyear.org/artists/died/1996/',
    'rockroll': 'https://thehistoryofrockandroll.net/?p=35842',
    'rs200': 'https://en.wikipedia.org/wiki/Rolling_Stone%27s_200_Greatest_Singers_of_All_Time',
    'chevalier': 'https://ebsco.com/research-starters/history/maurice-chevalier',
    'sinatra': 'https://www.cineserie.com/persons/558091/',
    'pavarotti': 'https://www.cinefil.com/star/luciano-pavarotti',
})

CH = 'Chanteuses et chanteurs'

FICHES += [
    (183, CH, 'Enrico Caruso', '1873-02-25', '1921', False, 3, True, "Ténor napolitain, l'une des premières vedettes mondiales du disque.", 'u:https://fr.wikipedia.org/wiki/Enrico_Caruso'),
    (184, CH, 'Maurice Chevalier', '1888-09-12', '1972-01-01', False, 2, True, "Canotier et accent parisien : Valentine, Prosper. Vedette à Hollywood.", 'chevalier'),
    (185, CH, 'Charles Trenet', '1913-05-18', '2001-02-19', False, 3, True, "« Le fou chantant » : Y'a d'la joie, La Mer, Douce France.", 'u:https://fr.wikipedia.org/wiki/Charles_Trenet'),
    (186, CH, 'Édith Piaf', '1915-12-19', '1963-10-10', False, 5, True, "« La Môme » : La Vie en rose, Non, je ne regrette rien, L'Hymne à l'amour.", 'u:https://fr.wikipedia.org/wiki/%C3%89dith_Piaf'),
    (187, CH, 'Billie Holiday', '1915-04-07', '1959-07-17', False, 3, True, "Grande voix du jazz : Strange Fruit.", 'u:https://fr.wikipedia.org/wiki/Billie_Holiday'),
    (188, CH, 'Frank Sinatra', '1915-12-12', '1998-05-14', False, 4, True, "Crooner américain : My Way, New York, New York.", 'sinatra'),
    (189, CH, 'Ella Fitzgerald', '1917-04-25', '1996-06-15', False, 3, True, "« La First Lady du jazz », reine du scat.", 'aotm96'),
    (190, CH, 'Yves Montand', '1921', '1991', False, 3, True, "Chanteur et acteur : Les Feuilles mortes, À bicyclette.", 'u:https://fr.wikipedia.org/wiki/Yves_Montand'),
    (191, CH, 'Georges Brassens', '1921', '1981', False, 4, True, "Poète à la guitare et à la moustache : Les Copains d'abord, Chanson pour l'Auvergnat.", 'u:https://fr.wikipedia.org/wiki/Georges_Brassens'),
    (192, CH, 'Maria Callas', '1923-12-02', '1977', False, 3, True, "La plus célèbre cantatrice d'opéra du XXe siècle.", 'u:https://fr.wikipedia.org/wiki/Maria_Callas'),
    (193, CH, 'Charles Aznavour', '1924-05-22', '2018-10-01', False, 4, True, "La Bohème, Emmenez-moi, Hier encore. Chanteur français le plus connu à l'étranger.", 'u:https://fr.wikipedia.org/wiki/Charles_Aznavour'),
    (194, CH, 'Juliette Gréco', '1927', '2020', False, 2, True, "Muse de Saint-Germain-des-Prés, chante Prévert et Gainsbourg.", 'u:https://fr.wikipedia.org/wiki/Juliette_Gr%C3%A9co'),
    (195, CH, 'Serge Gainsbourg', '1928-04-02', '1991-03-02', False, 4, True, "Le Poinçonneur des Lilas, La Javanaise, Je t'aime… moi non plus.", 'u:https://fr.wikipedia.org/wiki/Serge_Gainsbourg'),
    (196, CH, 'Jacques Brel', '1929', '1978', False, 4, True, "Chanteur belge : Ne me quitte pas, Amsterdam, Le Plat Pays.", 'u:https://fr.wikipedia.org/wiki/Jacques_Brel'),
    (197, CH, 'Barbara', '1930-06-09', '1997-11-25', False, 3, True, "La « longue dame brune » : L'Aigle noir, Göttingen, Nantes.", 'u:https://fr.wikipedia.org/wiki/Barbara'),
    (198, CH, 'Ray Charles', '1930-09-23', '2004-06-10', False, 3, True, "Pianiste aveugle, invente la soul : Georgia on My Mind, Hit the Road Jack.", 'u:https://fr.wikipedia.org/wiki/Ray_Charles'),
    (199, CH, 'Dalida', '1933-01-17', '1987-05-03', False, 3, True, "Née au Caire : Bambino, Gigi l'amoroso, Paroles, paroles.", 'u:https://fr.wikipedia.org/wiki/Dalida'),
    (200, CH, 'Nina Simone', '1933-02-21', '2003-04-21', False, 3, True, "Pianiste et chanteuse, militante des droits civiques. Morte en Provence.", 'u:https://fr.wikipedia.org/wiki/Nina_Simone'),
    (201, CH, 'Elvis Presley', '1935-01-08', '1977-08-16', False, 5, True, "« Le King » du rock'n'roll : Heartbreak Hotel, Love Me Tender.", 'u:https://fr.wikipedia.org/wiki/Elvis_Presley'),
    (202, CH, 'Luciano Pavarotti', '1935-10-12', '2007-09-06', False, 3, True, "Ténor italien, l'un des « Trois Ténors » : Nessun dorma.", 'pavarotti'),
    (203, CH, 'Claude François', '1939', '1978', False, 3, True, "« Cloclo » : Comme d'habitude (devenu My Way), Alexandrie Alexandra.", 'u:https://fr.wikipedia.org/wiki/Claude_Fran%C3%A7ois'),
    (204, CH, 'Tina Turner', '1939-11-26', '2023-05-24', False, 3, True, "« Reine du rock'n'roll » : Proud Mary, What's Love Got to Do with It.", 'u:https://fr.wikipedia.org/wiki/Tina_Turner'),
    (205, CH, 'John Lennon', '1940', '1980', False, 4, True, "Chanteur des Beatles, puis Imagine. Assassiné à New York.", 'rockroll'),
    (206, CH, 'Bob Dylan', '1941-05-24', 'en cours', False, 4, True, "Blowin' in the Wind, Like a Rolling Stone. Prix Nobel de littérature 2016.", 'u:https://fr.wikipedia.org/wiki/Bob_Dylan'),
    (207, CH, 'Aretha Franklin', '1942-03-25', '2018-08-16', False, 4, True, "« Reine de la soul » : Respect. 1re du classement Rolling Stone des plus grands chanteurs (2023).", 'u:https://fr.wikipedia.org/wiki/Aretha_Franklin'),
    (208, CH, 'Paul McCartney', '1942-06-18', 'en cours', False, 4, True, "Chanteur et bassiste des Beatles : Yesterday, Hey Jude.", 'u:https://fr.wikipedia.org/wiki/Paul_McCartney'),
    (209, CH, 'Johnny Hallyday', '1943-06-15', '2017-12-05', False, 4, True, "Le rockeur français : Que je t'aime, Allumer le feu.", 'u:https://fr.wikipedia.org/wiki/Johnny_Hallyday'),
    (210, CH, 'Mick Jagger', '1943-07-26', 'en cours', False, 3, True, "Chanteur des Rolling Stones depuis 1962.", 'u:https://fr.wikipedia.org/wiki/Mick_Jagger'),
    (211, CH, 'Janis Joplin', '1943-01-19', '1970-10-04', False, 2, True, "Voix rauque du rock et du blues, morte à 27 ans.", 'u:https://fr.wikipedia.org/wiki/Janis_Joplin'),
    (212, CH, 'Françoise Hardy', '1944', '2024', False, 3, True, "Figure des années yéyé : Tous les garçons et les filles.", 'u:https://fr.wikipedia.org/wiki/Fran%C3%A7oise_Hardy'),
    (213, CH, 'Bob Marley', '1945-02-06', '1981-05-11', False, 4, True, "Le reggae jamaïcain dans le monde entier : No Woman, No Cry, One Love.", 'u:https://fr.wikipedia.org/wiki/Bob_Marley'),
    (214, CH, 'Freddie Mercury', '1946-09-05', '1991-11-24', False, 4, True, "Chanteur de Queen : Bohemian Rhapsody, We Are the Champions.", 'u:https://fr.wikipedia.org/wiki/Freddie_Mercury'),
    (215, CH, 'David Bowie', '1947-01-08', '2016-01-10', False, 4, True, "Caméléon du rock, alias Ziggy Stardust : Space Oddity, Heroes.", 'u:https://fr.wikipedia.org/wiki/David_Bowie'),
    (216, CH, 'Elton John', '1947-03-25', 'en cours', False, 3, True, "Pianiste et chanteur anglais : Your Song, Candle in the Wind.", 'u:https://fr.wikipedia.org/wiki/Elton_John'),
    (217, CH, 'Michel Sardou', '1947-01-26', 'en cours', False, 3, True, "Les Lacs du Connemara, La Maladie d'amour.", 'u:https://fr.wikipedia.org/wiki/Michel_Sardou'),
    (218, CH, 'Alain Bashung', '1947-12-01', '2009-03-14', False, 2, True, "Gaby oh Gaby, Osez Joséphine, La nuit je mens.", 'u:https://fr.wikipedia.org/wiki/Alain_Bashung'),
    (219, CH, 'Bruce Springsteen', '1949-09-23', 'en cours', False, 3, True, "« The Boss » du rock américain : Born to Run, Born in the U.S.A.", 'u:https://fr.wikipedia.org/wiki/Bruce_Springsteen'),
    (220, CH, 'Stevie Wonder', '1950-05-13', 'en cours', False, 3, True, "Aveugle dès ses premières semaines, génie de la soul : Superstition, Isn't She Lovely.", 'u:https://fr.wikipedia.org/wiki/Stevie_Wonder'),
    (221, CH, 'Jean-Jacques Goldman', '1951-10-11', 'en cours', False, 3, True, "Auteur de tubes pour lui et pour d'autres, dont Céline Dion et Johnny Hallyday.", 'u:https://fr.wikipedia.org/wiki/Jean-Jacques_Goldman'),
    (222, CH, 'Francis Cabrel', '1953-11-23', 'en cours', False, 3, True, "Né à Agen : Je l'aime à mourir, La Corrida.", 'u:https://fr.wikipedia.org/wiki/Francis_Cabrel'),
    (223, CH, 'Michael Jackson', '1958-08-29', '2009-06-25', False, 5, True, "« Le roi de la pop » : Thriller, l'album le plus vendu de l'histoire.", 'u:https://fr.wikipedia.org/wiki/Michael_Jackson'),
    (224, CH, 'Prince', '1958-06-07', '2016-04-21', False, 3, True, "Purple Rain. Multi-instrumentiste, mêle funk, rock et pop.", 'u:https://fr.wikipedia.org/wiki/Prince_(musicien)'),
    (225, CH, 'Madonna', '1958-08-16', 'en cours', False, 4, True, "« Reine de la pop » : Like a Virgin, Like a Prayer.", 'u:https://fr.wikipedia.org/wiki/Madonna'),
    (226, CH, 'Mylène Farmer', '1961-09-12', 'en cours', False, 3, True, "Née au Québec, star française des grands spectacles : Libertine, Désenchantée.", 'u:https://fr.wikipedia.org/wiki/Myl%C3%A8ne_Farmer'),
    (227, CH, 'Whitney Houston', '1963-08-09', '2012-02-11', False, 3, True, "I Will Always Love You. 2e du classement Rolling Stone (2023).", 'u:https://fr.wikipedia.org/wiki/Whitney_Houston'),
    (228, CH, 'Céline Dion', '1968-03-30', 'en cours', False, 4, True, "Chanteuse québécoise : My Heart Will Go On, Pour que tu m'aimes encore. Absente du classement Rolling Stone.", 'u:https://fr.wikipedia.org/wiki/C%C3%A9line_Dion'),
    (229, CH, 'Mariah Carey', '1969', 'en cours', False, 2, True, "Voix de cinq octaves : All I Want for Christmas Is You. Année de naissance discutée (1969 ou 1970).", 'u:https://fr.wikipedia.org/wiki/Mariah_Carey'),
    (230, CH, 'Beyoncé', '1981', 'en cours', False, 3, True, "Destiny's Child puis Crazy in Love. 8e du classement Rolling Stone (2023).", 'rs200'),
    (231, CH, 'Amy Winehouse', '1983', '2011', False, 2, True, "Voix soul de Back to Black, morte à 27 ans.", 'u:https://fr.wikipedia.org/wiki/Amy_Winehouse'),
    (232, CH, 'Stromae', '1985', 'en cours', False, 2, True, "Chanteur belge : Alors on danse, Papaoutai, Formidable.", 'u:https://fr.wikipedia.org/wiki/Stromae'),
]

S.update({
    'amsong60': 'https://americansongwriter.com/3-classic-rock-bands-that-formed-in-the-1960s-whose-melodies-still-echo-decades-later/',
    'satpost73': 'https://www.saturdayeveningpost.com/2023/03/the-bands-of-73-shaped-classic-rock/',
    'amsong76': 'https://americansongwriter.com/5-bands-formed-in-1976-that-helped-shape-popular-music-as-we-know-it-today/',
    'larousse_tel': 'https://www.larousse.fr/encyclopedie/groupe-musical/wd/155846',
    'larousse_rita': 'https://www.larousse.fr/encyclopedie/groupe-musical/Les_Rita_Mitsouko/155688',
    'larousse_indo': 'https://www.larousse.fr/encyclopedie/groupe-musical/wd/155305',
    'europe1_daft': 'https://www.europe1.fr/node/113995',
    'coldplay': 'https://planetradio.co.uk/absolute-radio/music/news/coldplay-career',
    'bechet': 'https://Www.Wikipedia.org/wiki/Sidney_Bechet',
    'miles': 'https://en.citizendium.org/wiki/Miles_Davis',
    'jarre': 'https://cine-melody.radio-site.com/artistes-M-1',
})
MU = 'Musiciens et groupes'
FICHES += [
    (233, MU, 'Sidney Bechet', '1897-05-14', '1959-05-14', False, 3, True, "Clarinettiste et saxophoniste de La Nouvelle-Orléans, vedette en France : Petite Fleur. Mort à Garches.", 'bechet'),
    (234, MU, 'Duke Ellington', '1899', '1974', False, 3, True, "Pianiste et chef du plus grand orchestre de jazz : Take the A Train.", 'u:https://fr.wikipedia.org/wiki/Duke_Ellington'),
    (235, MU, 'Louis Armstrong', '1901', '1971', False, 4, True, "Trompettiste et chanteur, père du jazz soliste : What a Wonderful World.", 'u:https://fr.wikipedia.org/wiki/Louis_Armstrong'),
    (236, MU, 'Pablo Casals', '1876', '1973', False, 2, True, "Violoncelliste catalan, révèle les Suites de Bach.", 'u:https://fr.wikipedia.org/wiki/Pablo_Casals'),
    (237, MU, 'Stéphane Grappelli', '1908-01-26', '1997-12-01', False, 2, True, "Violoniste de jazz, fonde avec Django Reinhardt le Quintette du Hot Club de France (1934).", 'u:https://fr.wikipedia.org/wiki/St%C3%A9phane_Grappelli'),
    (238, MU, 'Django Reinhardt', '1910', '1953', False, 4, True, "Guitariste manouche, invente le jazz manouche : Nuages, Minor Swing.", 'u:https://fr.wikipedia.org/wiki/Django_Reinhardt'),
    (239, MU, 'Yehudi Menuhin', '1916', '1999', False, 3, True, "Violoniste prodige, enfant star puis grand pédagogue.", 'u:https://fr.wikipedia.org/wiki/Yehudi_Menuhin'),
    (240, MU, 'Thelonious Monk', '1917', '1982', False, 2, True, "Pianiste de jazz au style anguleux : Round Midnight.", 'u:https://fr.wikipedia.org/wiki/Thelonious_Monk'),
    (241, MU, 'Dizzy Gillespie', '1917', '1993', False, 2, True, "Trompettiste aux joues gonflées, pionnier du bebop.", 'u:https://fr.wikipedia.org/wiki/Dizzy_Gillespie'),
    (242, MU, 'Charlie Parker', '1920', '1955', False, 3, True, "Saxophoniste surnommé « Bird », inventeur du bebop.", 'u:https://fr.wikipedia.org/wiki/Charlie_Parker'),
    (243, MU, 'Ravi Shankar', '1920-04-07', '2012-12-11', False, 2, True, "Joueur de sitar indien, fait connaître sa musique aux Beatles et à l'Occident.", 'u:https://fr.wikipedia.org/wiki/Ravi_Shankar'),
    (244, MU, 'Jean-Pierre Rampal', '1922', '2000', False, 2, True, "Considéré comme le plus grand flûtiste du XXe siècle.", 'u:https://fr.wikipedia.org/wiki/Jean-Pierre_Rampal'),
    (245, MU, 'B.B. King', '1925-09-16', '2015-05-14', False, 3, True, "Guitariste et chanteur, « roi du blues », et sa guitare Lucille.", 'u:https://fr.wikipedia.org/wiki/B._B._King'),
    (246, MU, 'Oscar Peterson', '1925', '2007', False, 2, True, "Pianiste de jazz canadien d'une virtuosité légendaire.", 'u:https://fr.wikipedia.org/wiki/Oscar_Peterson'),
    (247, MU, 'Miles Davis', '1926-05-26', '1991-09-28', False, 4, True, "Trompettiste qui a changé le jazz plusieurs fois : Kind of Blue.", 'miles'),
    (248, MU, 'John Coltrane', '1926', '1967', False, 3, True, "Saxophoniste : A Love Supreme.", 'u:https://fr.wikipedia.org/wiki/John_Coltrane'),
    (249, MU, 'Chuck Berry', '1926', '2017', False, 3, True, "Guitariste pionnier du rock'n'roll : Johnny B. Goode.", 'u:https://fr.wikipedia.org/wiki/Chuck_Berry'),
    (250, MU, 'Mstislav Rostropovitch', '1927', '2007', False, 2, True, "Violoncelliste russe ; joue au pied du mur de Berlin qui tombe en 1989.", 'u:https://fr.wikipedia.org/wiki/Mstislav_Rostropovitch'),
    (251, MU, 'Glenn Gould', '1932', '1982', False, 2, True, "Pianiste canadien, célèbre pour ses Variations Goldberg de Bach.", 'u:https://fr.wikipedia.org/wiki/Glenn_Gould'),
    (252, MU, 'Maurice André', '1933-05-21', '2012-02-25', False, 2, True, "Trompettiste né à Alès, ancien mineur, star mondiale de la trompette classique.", 'u:https://fr.wikipedia.org/wiki/Maurice_Andr%C3%A9'),
    (253, MU, 'Herbie Hancock', '1940', 'en cours', False, 2, True, "Pianiste de jazz et de funk : Cantaloupe Island, Rockit.", 'u:https://fr.wikipedia.org/wiki/Herbie_Hancock'),
    (254, MU, 'Martha Argerich', '1941', 'en cours', False, 2, True, "Pianiste argentine, l'une des plus grandes de son temps.", 'u:https://fr.wikipedia.org/wiki/Martha_Argerich'),
    (255, MU, 'Jimi Hendrix', '1942', '1970', False, 4, True, "Guitariste qui a réinventé la guitare électrique, mort à 27 ans.", 'u:https://fr.wikipedia.org/wiki/Jimi_Hendrix'),
    (256, MU, 'Eric Clapton', '1945', 'en cours', False, 3, True, "Guitariste anglais du blues et du rock : Layla, Tears in Heaven.", 'u:https://fr.wikipedia.org/wiki/Eric_Clapton'),
    (257, MU, 'Carlos Santana', '1947-07-20', 'en cours', False, 2, True, "Guitariste mexicain du rock latino : Samba Pa Ti, Smooth.", 'u:https://fr.wikipedia.org/wiki/Carlos_Santana'),
    (258, MU, 'Jean-Michel Jarre', '1948-08-24', 'en cours', False, 3, True, "Pionnier de la musique électronique (Oxygène, 1976) et des concerts géants.", 'jarre'),
    (259, MU, 'Richard Clayderman', '1953-12-28', 'en cours', False, 2, True, "Pianiste français : Ballade pour Adeline, succès mondial.", 'u:https://fr.wikipedia.org/wiki/Richard_Clayderman'),
    (260, MU, 'Yo-Yo Ma', '1955', 'en cours', False, 2, True, "Violoncelliste né à Paris, l'un des plus célèbres au monde.", 'u:https://fr.wikipedia.org/wiki/Yo-Yo_Ma'),
    (261, MU, 'Didier Lockwood', '1956-02-11', '2018-02-18', False, 2, True, "Violoniste qui a donné une grande place au violon dans le jazz en France.", 'u:https://fr.wikipedia.org/wiki/Didier_Lockwood'),
    (262, MU, 'Michel Petrucciani', '1962', '1999', False, 2, True, "Pianiste de jazz français, atteint de la maladie des os de verre.", 'u:https://fr.wikipedia.org/wiki/Michel_Petrucciani'),
    (263, MU, 'Bee Gees', '1958', '2003', False, 3, False, "Les trois frères Gibb : Stayin' Alive, How Deep Is Your Love. Fin après la mort de Maurice Gibb.", 'u:https://fr.wikipedia.org/wiki/Bee_Gees'),
    (264, MU, 'The Beatles', '1960', '1970', False, 5, False, "John, Paul, George et Ringo : le groupe le plus vendu de l'histoire.", 'u:https://fr.wikipedia.org/wiki/The_Beatles'),
    (265, MU, 'The Rolling Stones', '1962', 'en cours', False, 4, False, "Groupe de rock anglais de Mick Jagger et Keith Richards : Satisfaction.", 'u:https://fr.wikipedia.org/wiki/The_Rolling_Stones'),
    (266, MU, 'Pink Floyd', '1965', '2014', False, 4, False, "Rock psychédélique puis progressif : The Dark Side of the Moon, The Wall. Fin : dernier album en 2014, suivi d'un seul titre en 2022.", 'u:https://fr.wikipedia.org/wiki/Pink_Floyd'),
    (267, MU, 'The Doors', '1965', '1973', False, 2, False, "Groupe de Jim Morrison : Light My Fire. Séparé deux ans après sa mort.", 'u:https://fr.wikipedia.org/wiki/The_Doors'),
    (268, MU, 'Led Zeppelin', '1968', '1980', False, 3, False, "Hard rock anglais : Stairway to Heaven. Fin à la mort du batteur John Bonham.", 'amsong60'),
    (269, MU, 'Queen', '1970', 'en cours', False, 4, False, "Freddie Mercury, Brian May, Roger Taylor, John Deacon : Bohemian Rhapsody.", 'u:https://fr.wikipedia.org/wiki/Queen'),
    (270, MU, 'ABBA', '1972', '1982', False, 3, False, "Groupe suédois révélé par l'Eurovision 1974 avec Waterloo. Revenu en studio en 2021.", 'u:https://fr.wikipedia.org/wiki/ABBA'),
    (271, MU, 'AC/DC', '1973-11', 'en cours', False, 2, False, "Hard rock australien des frères Young : Highway to Hell, Back in Black.", 'satpost73'),
    (272, MU, 'Téléphone', '1976', '1986', False, 3, False, "L'un des premiers grands groupes de rock chantant en français : Un autre monde, Ça (c'est vraiment toi).", 'larousse_tel'),
    (273, MU, 'U2', '1976', 'en cours', False, 3, False, "Groupe irlandais de Bono : With or Without You, Sunday Bloody Sunday.", 'amsong76'),
    (274, MU, 'The Police', '1977', '1986', False, 2, False, "Trio de Sting : Roxanne, Every Breath You Take. Brève reformation en 2007-2008.", 'u:https://fr.wikipedia.org/wiki/The_Police'),
    (275, MU, 'Dire Straits', '1977', '1995', False, 3, False, "Groupe de Mark Knopfler : Sultans of Swing, Money for Nothing.", 'u:https://fr.wikipedia.org/wiki/Dire_Straits'),
    (276, MU, 'The Cure', '1978', 'en cours', False, 2, False, "Groupe new wave de Robert Smith : Boys Don't Cry, Lovesong.", 'u:https://fr.wikipedia.org/wiki/The_Cure'),
    (277, MU, 'Les Rita Mitsouko', '1980', '2007', True, 2, False, "Duo de Catherine Ringer et Fred Chichin : Marcia Baïla, C'est comme ça. Fin à la mort de Fred Chichin.", 'larousse_rita'),
    (278, MU, 'Indochine', '1981', 'en cours', False, 3, False, "Groupe de Nicola Sirkis : L'Aventurier, J'ai demandé à la lune.", 'larousse_indo'),
    (279, MU, 'Metallica', '1981', 'en cours', False, 2, False, "Groupe américain de heavy metal : Enter Sandman, Nothing Else Matters.", 'u:https://fr.wikipedia.org/wiki/Metallica'),
    (280, MU, 'Nirvana', '1987', '1994', False, 2, False, "Groupe grunge de Kurt Cobain : Smells Like Teen Spirit. Formé en 1987 ou 1988 selon les sources.", 'u:https://fr.wikipedia.org/wiki/Nirvana_(groupe)'),
    (281, MU, 'Daft Punk', '1993', '2021', False, 3, False, "Duo casqué de la French Touch : Around the World, Get Lucky. Séparation annoncée en février 2021.", 'europe1_daft'),
    (282, MU, 'Coldplay', '1996', 'en cours', False, 2, False, "Groupe anglais de Chris Martin : Yellow, Viva la Vida.", 'coldplay'),
]

S.update({
    'wp_boulez': 'https://Www.Wikipedia.org/wiki/Boulez',
    'cnc_morricone': 'https://www.cnc.fr/cinema/actualites/le-celebre-compositeur-italien-ennio-morricone-est-decede_1239834',
})
CO = 'Compositeurs'
FICHES += [
    (283, CO, 'Hildegarde de Bingen', '1098', '1179', False, 2, True, "Abbesse allemande, l'une des premières compositrices dont on connaît le nom et l'œuvre.", 'u:https://fr.wikipedia.org/wiki/Hildegarde_de_Bingen'),
    (284, CO, 'Josquin des Prés', '1450', '1521', True, 2, True, "Maître franco-flamand de la polyphonie de la Renaissance.", 'u:https://fr.wikipedia.org/wiki/Josquin_des_Pr%C3%A9s'),
    (285, CO, 'Giovanni Pierluigi da Palestrina', '1525', '1594', True, 2, True, "Musique sacrée de la Renaissance romaine : Messe du pape Marcel.", 'u:https://fr.wikipedia.org/wiki/Giovanni_Pierluigi_da_Palestrina'),
    (286, CO, 'Claudio Monteverdi', '1567', '1643', False, 3, True, "L'Orfeo (1607), l'un des premiers opéras.", 'u:https://fr.wikipedia.org/wiki/Claudio_Monteverdi'),
    (287, CO, 'Jean-Baptiste Lully', '1632', '1687', False, 3, True, "Musicien de Louis XIV, crée l'opéra français.", 'u:https://fr.wikipedia.org/wiki/Jean-Baptiste_Lully'),
    (288, CO, 'Marc-Antoine Charpentier', '1643', '1704', False, 2, True, "Te Deum, dont le prélude est l'indicatif de l'Eurovision.", 'u:https://fr.wikipedia.org/wiki/Marc-Antoine_Charpentier'),
    (289, CO, 'Henry Purcell', '1659', '1695', False, 2, True, "Compositeur anglais : Didon et Énée.", 'u:https://fr.wikipedia.org/wiki/Henry_Purcell'),
    (290, CO, 'François Couperin', '1668', '1733', False, 2, True, "« Couperin le Grand », pièces de clavecin.", 'u:https://fr.wikipedia.org/wiki/Fran%C3%A7ois_Couperin'),
    (291, CO, 'Antonio Vivaldi', '1678', '1741', False, 4, True, "Prêtre vénitien : Les Quatre Saisons.", 'u:https://fr.wikipedia.org/wiki/Antonio_Vivaldi'),
    (292, CO, 'Jean-Philippe Rameau', '1683', '1764', False, 3, True, "Les Indes galantes, théoricien de l'harmonie.", 'u:https://fr.wikipedia.org/wiki/Jean-Philippe_Rameau'),
    (293, CO, 'Jean-Sébastien Bach', '1685', '1750', False, 5, True, "Passions, cantates, Concertos brandebourgeois, Clavier bien tempéré.", 'u:https://fr.wikipedia.org/wiki/Jean-S%C3%A9bastien_Bach'),
    (294, CO, 'Georg Friedrich Haendel', '1685', '1759', False, 4, True, "Le Messie (Alléluia), Water Music. Allemand installé à Londres.", 'u:https://fr.wikipedia.org/wiki/Georg_Friedrich_Haendel'),
    (295, CO, 'Domenico Scarlatti', '1685', '1757', False, 2, True, "Plus de 500 sonates pour clavecin.", 'u:https://fr.wikipedia.org/wiki/Domenico_Scarlatti'),
    (296, CO, 'Christoph Willibald Gluck', '1714', '1787', False, 2, True, "Réformateur de l'opéra : Orphée et Eurydice.", 'u:https://fr.wikipedia.org/wiki/Christoph_Willibald_Gluck'),
    (297, CO, 'Joseph Haydn', '1732', '1809', False, 3, True, "Père de la symphonie et du quatuor à cordes.", 'u:https://fr.wikipedia.org/wiki/Joseph_Haydn'),
    (298, CO, 'Wolfgang Amadeus Mozart', '1756', '1791', False, 5, True, "Enfant prodige : La Flûte enchantée, Don Giovanni, Requiem. Mort à 35 ans.", 'u:https://fr.wikipedia.org/wiki/Wolfgang_Amadeus_Mozart'),
    (299, CO, 'Ludwig van Beethoven', '1770', '1827', False, 5, True, "Neuf symphonies, dont la 9e et son Hymne à la joie, écrite alors qu'il est presque sourd.", 'u:https://fr.wikipedia.org/wiki/Ludwig_van_Beethoven'),
    (300, CO, 'Franz Schubert', '1797', '1828', False, 3, True, "Plus de 600 lieder, La Truite. Mort à 31 ans.", 'u:https://fr.wikipedia.org/wiki/Franz_Schubert'),
    (301, CO, 'Hector Berlioz', '1803', '1869', False, 3, True, "La Symphonie fantastique, Les Troyens.", 'u:https://fr.wikipedia.org/wiki/Hector_Berlioz'),
    (302, CO, 'Felix Mendelssohn', '1809', '1847', False, 2, True, "Le Songe d'une nuit d'été et sa Marche nuptiale.", 'u:https://fr.wikipedia.org/wiki/Felix_Mendelssohn'),
    (303, CO, 'Frédéric Chopin', '1810', '1849', False, 4, True, "Pianiste polonais installé à Paris : nocturnes, valses, polonaises.", 'u:https://fr.wikipedia.org/wiki/Fr%C3%A9d%C3%A9ric_Chopin'),
    (304, CO, 'Robert Schumann', '1810', '1856', False, 2, True, "Romantique allemand : Scènes d'enfants.", 'u:https://fr.wikipedia.org/wiki/Robert_Schumann'),
    (305, CO, 'Franz Liszt', '1811', '1886', False, 3, True, "Pianiste virtuose, première « star » des concerts : Rhapsodies hongroises.", 'u:https://fr.wikipedia.org/wiki/Franz_Liszt'),
    (306, CO, 'Richard Wagner', '1813', '1883', False, 4, True, "La Tétralogie (L'Anneau du Nibelung), Tristan et Isolde. Théâtre de Bayreuth.", 'u:https://fr.wikipedia.org/wiki/Richard_Wagner'),
    (307, CO, 'Giuseppe Verdi', '1813', '1901', False, 4, True, "La Traviata, Aida, Nabucco : le grand opéra italien.", 'u:https://fr.wikipedia.org/wiki/Giuseppe_Verdi'),
    (308, CO, 'Charles Gounod', '1818', '1893', False, 2, True, "Faust, Roméo et Juliette, Ave Maria.", 'u:https://fr.wikipedia.org/wiki/Charles_Gounod'),
    (309, CO, 'Jacques Offenbach', '1819', '1880', False, 3, True, "Opérettes parisiennes : Orphée aux Enfers et son French cancan.", 'u:https://fr.wikipedia.org/wiki/Jacques_Offenbach'),
    (310, CO, 'Johann Strauss II (fils)', '1825', '1899', False, 3, True, "« Roi de la valse » : Le Beau Danube bleu.", 'u:https://fr.wikipedia.org/wiki/Johann_Strauss_II'),
    (311, CO, 'Johannes Brahms', '1833', '1897', False, 3, True, "Danses hongroises, Requiem allemand, berceuse.", 'u:https://fr.wikipedia.org/wiki/Johannes_Brahms'),
    (312, CO, 'Camille Saint-Saëns', '1835', '1921', False, 3, True, "Le Carnaval des animaux, Danse macabre.", 'u:https://fr.wikipedia.org/wiki/Camille_Saint-Sa%C3%ABns'),
    (313, CO, 'Georges Bizet', '1838', '1875', False, 3, True, "Carmen, mort trois mois après sa création.", 'u:https://fr.wikipedia.org/wiki/Georges_Bizet'),
    (314, CO, 'Piotr Ilitch Tchaïkovski', '1840', '1893', False, 4, True, "Le Lac des cygnes, Casse-Noisette, La Belle au bois dormant.", 'u:https://fr.wikipedia.org/wiki/Piotr_Ilitch_Tcha%C3%AFkovski'),
    (315, CO, 'Antonín Dvořák', '1841', '1904', False, 2, True, "Symphonie du Nouveau Monde.", 'u:https://fr.wikipedia.org/wiki/Anton%C3%ADn_Dvo%C5%99%C3%A1k'),
    (316, CO, 'Edvard Grieg', '1843', '1907', False, 2, True, "Peer Gynt et Dans l'antre du roi de la montagne.", 'u:https://fr.wikipedia.org/wiki/Edvard_Grieg'),
    (317, CO, 'Gabriel Fauré', '1845', '1924', False, 2, True, "Requiem, Pavane.", 'u:https://fr.wikipedia.org/wiki/Gabriel_Faur%C3%A9'),
    (318, CO, 'Giacomo Puccini', '1858', '1924', False, 3, True, "La Bohème, Tosca, Madame Butterfly, Turandot.", 'u:https://fr.wikipedia.org/wiki/Giacomo_Puccini'),
    (319, CO, 'Gustav Mahler', '1860', '1911', False, 3, True, "Symphonies immenses, directeur de l'Opéra de Vienne.", 'u:https://fr.wikipedia.org/wiki/Gustav_Mahler'),
    (320, CO, 'Claude Debussy', '1862', '1918', False, 4, True, "Clair de lune, La Mer, Prélude à l'après-midi d'un faune.", 'u:https://fr.wikipedia.org/wiki/Claude_Debussy'),
    (321, CO, 'Erik Satie', '1866', '1925', False, 2, True, "Gymnopédies, humour et simplicité.", 'u:https://fr.wikipedia.org/wiki/Erik_Satie'),
    (322, CO, 'Sergueï Rachmaninov', '1873', '1943', False, 3, True, "Concertos pour piano, pianiste virtuose russe.", 'u:https://fr.wikipedia.org/wiki/Sergue%C3%AF_Rachmaninov'),
    (323, CO, 'Maurice Ravel', '1875', '1937', False, 4, True, "Le Boléro, Pavane pour une infante défunte.", 'u:https://fr.wikipedia.org/wiki/Maurice_Ravel'),
    (324, CO, 'Igor Stravinsky', '1882', '1971', False, 3, True, "Le Sacre du printemps, scandale de 1913 au théâtre des Champs-Élysées.", 'u:https://fr.wikipedia.org/wiki/Igor_Stravinsky'),
    (325, CO, 'Sergueï Prokofiev', '1891', '1953', False, 3, True, "Pierre et le Loup, Roméo et Juliette.", 'u:https://fr.wikipedia.org/wiki/Sergue%C3%AF_Prokofiev'),
    (326, CO, 'George Gershwin', '1898', '1937', False, 3, True, "Rhapsody in Blue, Porgy and Bess : jazz et classique mêlés.", 'u:https://fr.wikipedia.org/wiki/George_Gershwin'),
    (327, CO, 'Francis Poulenc', '1899', '1963', False, 2, True, "Membre du Groupe des Six : Dialogues des carmélites.", 'u:https://fr.wikipedia.org/wiki/Francis_Poulenc'),
    (328, CO, 'Dmitri Chostakovitch', '1906', '1975', False, 3, True, "Symphonies sous Staline, Valse n° 2.", 'u:https://fr.wikipedia.org/wiki/Dmitri_Chostakovitch'),
    (329, CO, 'Olivier Messiaen', '1908', '1992', False, 2, True, "Organiste, Quatuor pour la fin du Temps, chants d'oiseaux.", 'u:https://fr.wikipedia.org/wiki/Olivier_Messiaen'),
    (330, CO, 'Leonard Bernstein', '1918', '1990', False, 3, True, "West Side Story, chef d'orchestre de New York.", 'u:https://fr.wikipedia.org/wiki/Leonard_Bernstein'),
    (331, CO, 'Pierre Boulez', '1925-03-26', '2016-01-05', False, 2, True, "Compositeur et chef d'orchestre, fondateur de l'Ircam.", 'wp_boulez'),
    (332, CO, 'Ennio Morricone', '1928', '2020-07-06', False, 3, True, "Musiques de film : Le Bon, la Brute et le Truand, Il était une fois dans l'Ouest.", 'cnc_morricone'),
]

S['wp_mc_333'] = 'https://fr.wikipedia.org/wiki/Stonehenge'
S['wp_mc_334'] = 'https://fr.wikipedia.org/wiki/Pyramide_de_Khéops'
S['wp_mc_335'] = 'https://fr.wikipedia.org/wiki/Grande_Muraille'
S['wp_mc_336'] = 'https://fr.wikipedia.org/wiki/Parthénon'
S['wp_mc_337'] = 'https://fr.wikipedia.org/wiki/Pont_du_Gard'
S['wp_mc_338'] = 'https://fr.wikipedia.org/wiki/Colisée'
S['wp_mc_339'] = 'https://fr.wikipedia.org/wiki/Panthéon_(Rome)'
S['wp_mc_340'] = 'https://fr.wikipedia.org/wiki/Tour_de_Londres'
S['wp_mc_341'] = 'https://fr.wikipedia.org/wiki/Alhambra_(Grenade)'
S['wp_mc_342'] = 'https://fr.wikipedia.org/wiki/Palais_des_papes_d%27Avignon'
S['wp_mc_343'] = 'https://fr.wikipedia.org/wiki/Cité_interdite'
S['wp_mc_344'] = 'https://fr.wikipedia.org/wiki/Machu_Picchu'
S['wp_mc_345'] = 'https://fr.wikipedia.org/wiki/Château_de_Chambord'
S['wp_mc_346'] = 'https://fr.wikipedia.org/wiki/Pont_Neuf'
S['wp_mc_347'] = 'https://fr.wikipedia.org/wiki/Taj_Mahal'
S['wp_mc_348'] = 'https://fr.wikipedia.org/wiki/Château_de_Versailles'
S['wp_mc_349'] = 'https://fr.wikipedia.org/wiki/Hôtel_des_Invalides'
S['wp_mc_350'] = 'https://fr.wikipedia.org/wiki/Saline_royale_d%27Arc-et-Senans'
S['wp_mc_351'] = 'https://fr.wikipedia.org/wiki/Arc_de_triomphe_de_l%27Étoile'
S['wp_mc_352'] = 'https://fr.wikipedia.org/wiki/Palais_de_Westminster'
S['wp_mc_353'] = 'https://fr.wikipedia.org/wiki/Canal_de_Suez'
S['wp_mc_354'] = 'https://fr.wikipedia.org/wiki/Opéra_Garnier'
S['wp_mc_355'] = 'https://fr.wikipedia.org/wiki/Pont_de_Brooklyn'
S['wp_mc_356'] = 'https://fr.wikipedia.org/wiki/Château_de_Neuschwanstein'
S['wp_mc_357'] = 'https://fr.wikipedia.org/wiki/Statue_de_la_Liberté'
S['wp_mc_358'] = 'https://fr.wikipedia.org/wiki/Tower_Bridge'
S['wp_mc_359'] = 'https://fr.wikipedia.org/wiki/Tour_Eiffel'
S['wp_mc_360'] = 'https://fr.wikipedia.org/wiki/Grand_Palais_(Paris)'
S['wp_mc_361'] = 'https://fr.wikipedia.org/wiki/Canal_de_Panama'
S['wp_mc_362'] = 'https://fr.wikipedia.org/wiki/Christ_Rédempteur_(Rio_de_Janeiro)'
S['wp_mc_363'] = 'https://fr.wikipedia.org/wiki/Mont_Rushmore'
S['wp_mc_364'] = 'https://fr.wikipedia.org/wiki/Chrysler_Building'
S['wp_mc_365'] = 'https://fr.wikipedia.org/wiki/Empire_State_Building'
S['wp_mc_366'] = 'https://fr.wikipedia.org/wiki/Barrage_Hoover'
S['wp_mc_367'] = 'https://fr.wikipedia.org/wiki/Golden_Gate_Bridge'
S['wp_mc_368'] = 'https://fr.wikipedia.org/wiki/Atomium'
S['wp_mc_369'] = 'https://fr.wikipedia.org/wiki/Opéra_de_Sydney'
S['wp_mc_370'] = 'https://fr.wikipedia.org/wiki/Centre_Pompidou'
S['wp_mc_371'] = 'https://fr.wikipedia.org/wiki/Tour_CN'
S['wp_mc_372'] = 'https://fr.wikipedia.org/wiki/Pyramide_du_Louvre'
S['wp_mc_373'] = 'https://fr.wikipedia.org/wiki/Grande_Arche'
S['wp_mc_374'] = 'https://fr.wikipedia.org/wiki/Tunnel_sous_la_Manche'
S['wp_mc_375'] = 'https://fr.wikipedia.org/wiki/Pont_de_Normandie'
S['wp_mc_376'] = 'https://fr.wikipedia.org/wiki/Musée_Guggenheim_de_Bilbao'
S['wp_mc_377'] = 'https://fr.wikipedia.org/wiki/Tours_Petronas'
S['wp_mc_378'] = 'https://fr.wikipedia.org/wiki/Barrage_des_Trois-Gorges'
S['wp_mc_379'] = 'https://fr.wikipedia.org/wiki/Stade_de_France'
S['wp_mc_380'] = 'https://fr.wikipedia.org/wiki/Moaï'
S['wp_mc_381'] = 'https://fr.wikipedia.org/wiki/Viaduc_de_Millau'
S['wp_mc_382'] = 'https://fr.wikipedia.org/wiki/Burj_Khalifa'

# Monuments et chantiers (lot 9) : sources Wikipédia en français
MC = 'Monuments et chantiers'
FICHES += [
    (333, MC, 'Stonehenge', '-3000', '-2000', True, 3, False, "Cercle de pierres levées dans le sud de l'Angleterre, bâti et remanié pendant un millénaire.", 'wp_mc_333'),
    (334, MC, 'Pyramide de Khéops', '-2580', '-2560', True, 3, False, 'Tombeau du pharaon Khéops à Gizeh, seule merveille antique encore debout.', 'wp_mc_334'),
    (335, MC, 'Grande Muraille de Chine', '-700', '1644', True, 3, False, 'Murailles successives contre les peuples du Nord ; la partie la mieux conservée date des Ming.', 'wp_mc_335'),
    (336, MC, 'Parthénon', '-447', '-432', False, 3, False, "Temple d'Athéna sur l'Acropole d'Athènes, achevé en 438 av. J.-C., décor terminé en 432.", 'wp_mc_336'),
    (337, MC, 'Pont du Gard', '40', '60', True, 2, False, "Pont-aqueduc romain qui portait l'eau jusqu'à Nîmes.", 'wp_mc_337'),
    (338, MC, 'Colisée', '72', '80', True, 3, False, 'Amphithéâtre de Rome lancé par Vespasien, inauguré par Titus en 80.', 'wp_mc_338'),
    (339, MC, 'Panthéon de Rome', '118', '125', True, 2, False, 'Temple reconstruit sous Hadrien, avec la plus grande coupole antique en béton.', 'wp_mc_339'),
    (340, MC, 'Tour de Londres', '1078', '1100', True, 2, False, 'Forteresse lancée par Guillaume le Conquérant autour de la Tour blanche.', 'wp_mc_340'),
    (341, MC, 'Alhambra de Grenade', '1238', '1391', True, 2, False, "Palais et forteresse des rois nasrides d'Andalousie.", 'wp_mc_341'),
    (342, MC, "Palais des papes d'Avignon", '1335', '1352', False, 2, False, "Plus grand palais gothique d'Europe, résidence des papes au XIVe siècle.", 'wp_mc_342'),
    (343, MC, 'Cité interdite', '1406', '1420', False, 3, False, "Palais impérial de Pékin, voulu par l'empereur Yongle.", 'wp_mc_343'),
    (344, MC, 'Machu Picchu', '1440', '1470', True, 3, False, 'Cité inca perchée dans les Andes péruviennes, révélée au monde en 1911.', 'wp_mc_344'),
    (345, MC, 'Château de Chambord', '1519', '1547', False, 3, False, 'Château de la Renaissance voulu par François Ier, célèbre pour son escalier à double vis.', 'wp_mc_345'),
    (346, MC, 'Pont-Neuf', '1578', '1607', False, 2, False, 'Plus vieux pont de Paris encore debout, achevé sous Henri IV.', 'wp_mc_346'),
    (347, MC, 'Taj Mahal', '1632', '1653', False, 3, False, 'Mausolée de marbre blanc élevé à Agra par Shah Jahan pour son épouse.', 'wp_mc_347'),
    (348, MC, 'Château de Versailles', '1661', '1710', True, 3, False, 'Le pavillon de chasse devient sous Louis XIV le palais du pouvoir royal.', 'wp_mc_348'),
    (349, MC, 'Hôtel des Invalides', '1671', '1706', False, 2, False, 'Hôpital des soldats voulu par Louis XIV ; le dôme est achevé en 1706.', 'wp_mc_349'),
    (350, MC, "Saline royale d'Arc-et-Senans", '1775', '1779', False, 1, False, 'Manufacture de sel en demi-cercle dessinée par Claude-Nicolas Ledoux.', 'wp_mc_350'),
    (351, MC, "Arc de Triomphe de l'Étoile", '1806', '1836', False, 3, False, 'Commandé par Napoléon après Austerlitz, achevé sous Louis-Philippe.', 'wp_mc_351'),
    (352, MC, 'Palais de Westminster', '1840', '1870', True, 2, False, "Parlement britannique reconstruit en néogothique après l'incendie de 1834 ; Big Ben sonne dès 1859.", 'wp_mc_352'),
    (353, MC, 'Canal de Suez', '1859-04-25', '1869-11-17', False, 3, False, 'Canal entre Méditerranée et mer Rouge, mené par Ferdinand de Lesseps.', 'wp_mc_353'),
    (354, MC, 'Opéra Garnier', '1861', '1875', False, 2, False, 'Opéra de Paris dessiné par Charles Garnier, symbole du Second Empire.', 'wp_mc_354'),
    (355, MC, 'Pont de Brooklyn', '1870', '1883', False, 2, False, 'Plus long pont suspendu du monde à son ouverture, à New York.', 'wp_mc_355'),
    (356, MC, 'Château de Neuschwanstein', '1869', '1886', False, 2, False, 'Château de conte de fées de Louis II de Bavière, resté inachevé à sa mort.', 'wp_mc_356'),
    (357, MC, 'Statue de la Liberté', '1875', '1886-10-28', False, 3, False, 'Œuvre de Bartholdi, charpente de Gustave Eiffel, offerte par la France aux États-Unis.', 'wp_mc_357'),
    (358, MC, 'Tower Bridge', '1886', '1894', False, 2, False, 'Pont basculant de Londres près de la Tour, ouvert en 1894.', 'wp_mc_358'),
    (359, MC, 'Tour Eiffel', '1887-01-28', '1889-03-31', False, 3, False, "Tour de fer de 300 mètres bâtie pour l'Exposition universelle de 1889.", 'wp_mc_359'),
    (360, MC, 'Grand Palais', '1897', '1900', False, 2, False, "Palais à verrière bâti pour l'Exposition universelle de 1900.", 'wp_mc_360'),
    (361, MC, 'Canal de Panama', '1880', '1914-08-15', False, 3, False, 'Commencé par les Français, abandonné, puis achevé par les États-Unis à partir de 1904.', 'wp_mc_361'),
    (362, MC, 'Christ Rédempteur', '1922', '1931-10-12', False, 2, False, 'Statue Art déco qui domine Rio de Janeiro du haut du Corcovado.', 'wp_mc_362'),
    (363, MC, 'Mont Rushmore', '1927', '1941', False, 2, False, 'Visages de quatre présidents américains sculptés dans la montagne du Dakota du Sud.', 'wp_mc_363'),
    (364, MC, 'Chrysler Building', '1928', '1930', False, 2, False, 'Gratte-ciel Art déco de New York, plus haut du monde quelques mois.', 'wp_mc_364'),
    (365, MC, 'Empire State Building', '1930-03-17', '1931-05-01', False, 3, False, "Gratte-ciel de New York construit en treize mois et demi, plus haut du monde jusqu'en 1970.", 'wp_mc_365'),
    (366, MC, 'Barrage Hoover', '1931', '1936', False, 2, False, 'Barrage géant du Colorado qui a créé le lac Mead.', 'wp_mc_366'),
    (367, MC, 'Golden Gate Bridge', '1933-01-05', '1937', False, 3, False, 'Pont suspendu de San Francisco, plus long du monde à son ouverture.', 'wp_mc_367'),
    (368, MC, 'Atomium', '1956', '1958', False, 2, False, "Atome de fer agrandi, construit à Bruxelles pour l'Exposition universelle de 1958.", 'wp_mc_368'),
    (369, MC, 'Opéra de Sydney', '1959', '1973', False, 3, False, 'Coques blanches de Jørn Utzon, quatorze ans de chantier.', 'wp_mc_369'),
    (370, MC, 'Centre Pompidou', '1972', '1977-01-31', False, 2, False, 'Musée de Piano et Rogers aux tuyaux apparents, ouvert au public en février 1977.', 'wp_mc_370'),
    (371, MC, 'Tour CN', '1973', '1976', False, 1, False, "Tour de télécommunication de Toronto, plus haute structure du monde jusqu'en 2007.", 'wp_mc_371'),
    (372, MC, 'Pyramide du Louvre', '1985', '1989', True, 2, False, 'Pyramide de verre de Ieoh Ming Pei, entrée du Grand Louvre.', 'wp_mc_372'),
    (373, MC, 'Grande Arche de la Défense', '1985', '1989-07-14', False, 2, False, 'Cube creux de Spreckelsen, inauguré pour le bicentenaire de la Révolution.', 'wp_mc_373'),
    (374, MC, 'Tunnel sous la Manche', '1988', '1994-05-06', False, 3, False, "Tunnel ferroviaire entre la France et l'Angleterre, plus longue partie sous la mer au monde.", 'wp_mc_374'),
    (375, MC, 'Pont de Normandie', '1988', '1995', False, 1, False, "Pont à haubans sur l'estuaire de la Seine, record mondial à son ouverture.", 'wp_mc_375'),
    (376, MC, 'Musée Guggenheim de Bilbao', '1993', '1997', False, 2, False, 'Musée de titane de Frank Gehry qui a relancé la ville de Bilbao.', 'wp_mc_376'),
    (377, MC, 'Tours Petronas', '1993', '1998', False, 1, False, 'Tours jumelles de Kuala Lumpur, plus hautes du monde de 1998 à 2004.', 'wp_mc_377'),
    (378, MC, 'Barrage des Trois-Gorges', '1994', '2012', False, 2, False, 'Plus grande centrale hydroélectrique du monde, sur le Yangzi.', 'wp_mc_378'),
    (379, MC, 'Stade de France', '1995', '1998', False, 1, False, 'Stade de Saint-Denis bâti pour la Coupe du monde 1998.', 'wp_mc_379'),
    (380, MC, "Moaï de l'île de Pâques", '1250', '1500', True, 2, False, 'Statues géantes taillées par les Rapa Nui dans le Pacifique.', 'wp_mc_380'),
    (381, MC, 'Viaduc de Millau', '2001-10', '2004-12-14', False, 3, False, 'Pont à haubans le plus haut du monde, plus haut que la tour Eiffel.', 'wp_mc_381'),
    (382, MC, 'Burj Khalifa', '2004-01', '2010-01-04', False, 3, False, 'Plus haute tour du monde, 828 mètres, à Dubaï.', 'wp_mc_382'),
]

S['wp_ce_383'] = 'https://fr.wikipedia.org/wiki/Basilique_Saint-Denis'
S['wp_ce_384'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Saint-Étienne_de_Sens'
S['wp_ce_385'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Notre-Dame_de_Laon'
S['wp_ce_386'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Notre-Dame_de_Paris'
S['wp_ce_387'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Notre-Dame_de_Chartres'
S['wp_ce_388'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Saint-Étienne_de_Bourges'
S['wp_ce_389'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Notre-Dame_de_Reims'
S['wp_ce_390'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Notre-Dame_d%27Amiens'
S['wp_ce_391'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Notre-Dame_de_Rouen'
S['wp_ce_392'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Notre-Dame_de_Strasbourg'
S['wp_ce_393'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Saint-Étienne_de_Metz'
S['wp_ce_394'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Saint-Julien_du_Mans'
S['wp_ce_395'] = 'https://fr.wikipedia.org/wiki/Sainte-Chapelle'
S['wp_ce_396'] = 'https://fr.wikipedia.org/wiki/Abbaye_du_Mont-Saint-Michel'
S['wp_ce_397'] = 'https://fr.wikipedia.org/wiki/Abbaye_de_Cluny'
S['wp_ce_398'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Sainte-Cécile_d%27Albi'
S['wp_ce_399'] = 'https://fr.wikipedia.org/wiki/Église_Saint-Étienne-du-Mont'
S['wp_ce_400'] = 'https://fr.wikipedia.org/wiki/Église_Saint-Eustache_de_Paris'
S['wp_ce_401'] = 'https://fr.wikipedia.org/wiki/Basilique_du_Sacré-Cœur_de_Montmartre'
S['wp_ce_402'] = 'https://fr.wikipedia.org/wiki/Chapelle_Notre-Dame-du-Haut_de_Ronchamp'
S['wp_ce_403'] = 'https://fr.wikipedia.org/wiki/Sainte-Sophie_(Istanbul)'
S['wp_ce_404'] = 'https://fr.wikipedia.org/wiki/Dôme_du_Rocher'
S['wp_ce_405'] = 'https://fr.wikipedia.org/wiki/Grande_Mosquée_des_Omeyyades'
S['wp_ce_406'] = 'https://fr.wikipedia.org/wiki/Mosquée-cathédrale_de_Cordoue'
S['wp_ce_407'] = 'https://fr.wikipedia.org/wiki/Borobudur'
S['wp_ce_408'] = 'https://fr.wikipedia.org/wiki/Basilique_Saint-Marc_de_Venise'
S['wp_ce_409'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Notre-Dame-de-l%27Assomption_de_Pise'
S['wp_ce_410'] = 'https://fr.wikipedia.org/wiki/Tour_de_Pise'
S['wp_ce_411'] = 'https://fr.wikipedia.org/wiki/Angkor_Vat'
S['wp_ce_412'] = 'https://fr.wikipedia.org/wiki/Cathédrale_de_Salisbury'
S['wp_ce_413'] = 'https://fr.wikipedia.org/wiki/Abbaye_de_Westminster'
S['wp_ce_414'] = 'https://fr.wikipedia.org/wiki/Cathédrale_de_Cologne'
S['wp_ce_415'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Santa_Maria_del_Fiore_de_Florence'
S['wp_ce_416'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Saint-Guy_de_Prague'
S['wp_ce_417'] = 'https://fr.wikipedia.org/wiki/Cathédrale_d%27Ulm'
S['wp_ce_418'] = 'https://fr.wikipedia.org/wiki/Cathédrale_de_Milan'
S['wp_ce_419'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Notre-Dame-du-Siège_de_Séville'
S['wp_ce_420'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Sainte-Marie_de_Burgos'
S['wp_ce_421'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Sainte-Marie_de_Tolède'
S['wp_ce_422'] = 'https://fr.wikipedia.org/wiki/Basilique_Saint-Pierre'
S['wp_ce_423'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Saint-Basile-le-Bienheureux'
S['wp_ce_424'] = 'https://fr.wikipedia.org/wiki/Harmandir_Sahib'
S['wp_ce_425'] = 'https://fr.wikipedia.org/wiki/Mosquée_Sultan_Ahmet'
S['wp_ce_426'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Saint-Paul_de_Londres'
S['wp_ce_427'] = 'https://fr.wikipedia.org/wiki/Cathédrale_Saint-Isaac_de_Saint-Pétersbourg'
S['wp_ce_428'] = 'https://fr.wikipedia.org/wiki/Sagrada_Família'
S['wp_ce_429'] = 'https://fr.wikipedia.org/wiki/Grande_mosquée_de_Djenné'
S['wp_ce_430'] = 'https://fr.wikipedia.org/wiki/Basilique_Notre-Dame-de-la-Paix_de_Yamoussoukro'
S['wp_ce_431'] = 'https://fr.wikipedia.org/wiki/Mosquée_Hassan-II'
S['wp_ce_432'] = 'https://fr.wikipedia.org/wiki/Mosquée_Cheikh_Zayed'
# Cathédrales et édifices religieux (lot 10) : sources Wikipédia en français
CE = 'Cathédrales et édifices religieux'
FICHES += [
    (383, CE, 'Basilique Saint-Denis', '1135', '1281', False, 2, False, "Berceau du gothique avec l'abbé Suger, nécropole des rois de France.", 'wp_ce_383'),
    (384, CE, 'Cathédrale de Sens', '1135', '1517', False, 1, False, 'Une des toutes premières cathédrales gothiques.', 'wp_ce_384'),
    (385, CE, 'Cathédrale Notre-Dame de Laon', '1155', '1235', False, 1, False, 'Gothique primitif, tours ornées de bœufs sculptés.', 'wp_ce_385'),
    (386, CE, 'Notre-Dame de Paris', '1163', '1345', False, 3, False, "Lancée par l'évêque Maurice de Sully ; incendiée en 2019, rouverte en décembre 2024.", 'wp_ce_386'),
    (387, CE, 'Cathédrale Notre-Dame de Chartres', '1194', '1220', False, 3, False, "Rebâtie très vite après l'incendie de 1194, célèbre pour ses vitraux bleus.", 'wp_ce_387'),
    (388, CE, 'Cathédrale Saint-Étienne de Bourges', '1195', '1230', True, 2, False, 'Nef sans transept et cinq portails en façade.', 'wp_ce_388'),
    (389, CE, 'Cathédrale Notre-Dame de Reims', '1211', '1275', False, 3, False, "Cathédrale du sacre des rois de France, célèbre pour l'Ange au sourire.", 'wp_ce_389'),
    (390, CE, "Cathédrale Notre-Dame d'Amiens", '1220', '1269', False, 2, False, 'Plus vaste cathédrale gothique de France.', 'wp_ce_390'),
    (391, CE, 'Cathédrale Notre-Dame de Rouen', '1145', '1506', False, 2, False, 'Peinte en série par Claude Monet ; flèche de fonte la plus haute de France.', 'wp_ce_391'),
    (392, CE, 'Cathédrale Notre-Dame de Strasbourg', '1176', '1439', False, 3, False, "Sa flèche de 142 mètres en fit le plus haut édifice du monde jusqu'au XIXe siècle.", 'wp_ce_392'),
    (393, CE, 'Cathédrale Saint-Étienne de Metz', '1220', '1552', False, 1, False, 'La « lanterne du Bon Dieu », aux immenses surfaces de vitraux.', 'wp_ce_393'),
    (394, CE, 'Cathédrale Saint-Julien du Mans', '1138', '1430', False, 1, False, 'Nef romane et chœur gothique géant.', 'wp_ce_394'),
    (395, CE, 'Sainte-Chapelle', '1242', '1248-04-26', False, 3, False, "Écrin de vitraux bâti par Saint Louis pour la Couronne d'épines.", 'wp_ce_395'),
    (396, CE, 'Abbaye du Mont-Saint-Michel', '1023', '1523', True, 3, False, 'Abbaye bâtie sur un rocher en mer pendant cinq siècles ; abbaye fondée en 966.', 'wp_ce_396'),
    (397, CE, 'Abbaye de Cluny (Cluny III)', '1088', '1130', True, 2, False, "Plus grande église de la chrétienté jusqu'à Saint-Pierre de Rome, détruite après la Révolution.", 'wp_ce_397'),
    (398, CE, "Cathédrale Sainte-Cécile d'Albi", '1282', '1480', True, 2, False, 'Cathédrale-forteresse de briques bâtie après la croisade contre les cathares.', 'wp_ce_398'),
    (399, CE, 'Église Saint-Étienne-du-Mont', '1494', '1624', False, 1, False, 'Église de Paris au seul jubé encore en place dans la capitale.', 'wp_ce_399'),
    (400, CE, 'Église Saint-Eustache', '1532', '1632', False, 1, False, 'Grande église des Halles, gothique de plan et Renaissance de décor.', 'wp_ce_400'),
    (401, CE, 'Basilique du Sacré-Cœur', '1875', '1914', False, 2, False, 'Basilique blanche au sommet de Montmartre.', 'wp_ce_401'),
    (402, CE, 'Chapelle Notre-Dame-du-Haut de Ronchamp', '1953', '1955', False, 1, False, 'Chapelle aux formes courbes de Le Corbusier.', 'wp_ce_402'),
    (403, CE, 'Sainte-Sophie de Constantinople', '532-02-23', '537-12-27', False, 3, False, 'Basilique de Justinien, plus grande église du monde pendant près de mille ans ; mosquée après 1453.', 'wp_ce_403'),
    (404, CE, 'Dôme du Rocher', '685', '691', True, 2, False, "Sanctuaire de Jérusalem, plus ancien grand édifice de l'islam encore debout.", 'wp_ce_404'),
    (405, CE, 'Grande Mosquée des Omeyyades de Damas', '705', '715', False, 2, False, 'Mosquée bâtie par le calife al-Walid Ier sur une ancienne église.', 'wp_ce_405'),
    (406, CE, 'Mosquée-cathédrale de Cordoue', '785', '987', False, 2, False, 'Forêt de colonnes agrandie pendant deux siècles, devenue cathédrale en 1236.', 'wp_ce_406'),
    (407, CE, 'Borobudur', '780', '830', True, 2, False, "Plus grand monument bouddhiste du monde, sur l'île de Java.", 'wp_ce_407'),
    (408, CE, 'Basilique Saint-Marc de Venise', '1063', '1094', False, 2, False, "Basilique byzantine aux coupoles et mosaïques d'or.", 'wp_ce_408'),
    (409, CE, 'Cathédrale de Pise', '1063', '1118', False, 1, False, "Chef-d'œuvre roman de Pise, consacrée en 1118.", 'wp_ce_409'),
    (410, CE, 'Tour de Pise', '1173', '1372', False, 3, False, 'Campanile de la cathédrale, penché dès le début du chantier.', 'wp_ce_410'),
    (411, CE, 'Angkor Vat', '1113', '1150', True, 3, False, 'Temple khmer dédié à Vishnou, plus grand monument religieux du monde.', 'wp_ce_411'),
    (412, CE, 'Cathédrale de Salisbury', '1220', '1258', False, 1, False, "Cathédrale anglaise bâtie d'un seul jet, plus haute flèche du pays.", 'wp_ce_412'),
    (413, CE, 'Abbaye de Westminster', '1245', '1269', False, 2, False, "Église gothique d'Henri III, lieu des couronnements anglais.", 'wp_ce_413'),
    (414, CE, 'Cathédrale de Cologne', '1248', '1880', False, 3, False, 'Chantier arrêté au XVIe siècle et repris au XIXe ; flèches de 157 mètres.', 'wp_ce_414'),
    (415, CE, 'Cathédrale de Florence', '1296-09', '1436-03-25', False, 3, False, 'Santa Maria del Fiore et sa coupole de Brunelleschi.', 'wp_ce_415'),
    (416, CE, 'Cathédrale Saint-Guy de Prague', '1344', '1929', False, 2, False, 'Près de six siècles de chantier au château de Prague.', 'wp_ce_416'),
    (417, CE, "Cathédrale d'Ulm", '1377', '1890', False, 1, False, "Plus haut clocher d'église du monde, 161 mètres.", 'wp_ce_417'),
    (418, CE, 'Cathédrale de Milan', '1386', '1965', False, 3, False, 'Plus de 3 400 statues ; derniers détails achevés en 1965.', 'wp_ce_418'),
    (419, CE, 'Cathédrale de Séville', '1402', '1507', False, 2, False, 'Plus grande cathédrale gothique du monde, bâtie sur une ancienne mosquée.', 'wp_ce_419'),
    (420, CE, 'Cathédrale de Burgos', '1221', '1567', False, 1, False, 'Gothique espagnol aux flèches ajourées.', 'wp_ce_420'),
    (421, CE, 'Cathédrale de Tolède', '1227', '1493', True, 1, False, "Siège du primat d'Espagne, gothique et baroque.", 'wp_ce_421'),
    (422, CE, 'Basilique Saint-Pierre de Rome', '1506-04-18', '1626-11-18', False, 3, False, 'Vingt papes, Bramante, Michel-Ange et Bernin : cent vingt ans de chantier.', 'wp_ce_422'),
    (423, CE, 'Cathédrale Saint-Basile de Moscou', '1555', '1561', False, 2, False, 'Bulbes colorés sur la place Rouge, voulue par Ivan le Terrible.', 'wp_ce_423'),
    (424, CE, "Temple d'or d'Amritsar", '1581', '1604', True, 2, False, "Lieu saint des sikhs, au milieu d'un bassin.", 'wp_ce_424'),
    (425, CE, 'Mosquée bleue', '1609', '1616', False, 2, False, 'Mosquée du sultan Ahmet Ier à Istanbul, face à Sainte-Sophie.', 'wp_ce_425'),
    (426, CE, 'Cathédrale Saint-Paul de Londres', '1675', '1710', False, 2, False, 'Rebâtie par Christopher Wren après le grand incendie de 1666.', 'wp_ce_426'),
    (427, CE, 'Cathédrale Saint-Isaac de Saint-Pétersbourg', '1818', '1858', False, 1, False, 'Coupole dorée et quarante ans de chantier.', 'wp_ce_427'),
    (428, CE, 'Sagrada Família', '1882-03-19', 'en cours', False, 3, False, 'Basilique de Gaudí à Barcelone, encore en chantier ; sa tour centrale a atteint sa hauteur en 2026.', 'wp_ce_428'),
    (429, CE, 'Grande Mosquée de Djenné', '1906', '1907', True, 1, False, 'Plus grand édifice en terre crue du monde, au Mali.', 'wp_ce_429'),
    (430, CE, 'Basilique Notre-Dame de la Paix de Yamoussoukro', '1985', '1989', False, 1, False, "Basilique géante de Côte d'Ivoire inspirée de Saint-Pierre de Rome.", 'wp_ce_430'),
    (431, CE, 'Mosquée Hassan II', '1986', '1993', False, 2, False, 'Mosquée de Casablanca bâtie en partie sur la mer, minaret de 210 mètres.', 'wp_ce_431'),
    (432, CE, 'Mosquée Cheikh Zayed', '1996', '2007', False, 1, False, "Grande mosquée blanche d'Abou Dabi aux 82 coupoles.", 'wp_ce_432'),
]

S['wp_sp_433'] = 'https://fr.wikipedia.org/wiki/Babe_Ruth'
S['wp_sp_434'] = 'https://fr.wikipedia.org/wiki/Paavo_Nurmi'
S['wp_sp_435'] = 'https://fr.wikipedia.org/wiki/Suzanne_Lenglen'
S['wp_sp_436'] = 'https://fr.wikipedia.org/wiki/Jesse_Owens'
S['wp_sp_437'] = 'https://fr.wikipedia.org/wiki/Marcel_Cerdan'
S['wp_sp_438'] = 'https://fr.wikipedia.org/wiki/Fanny_Blankers-Koen'
S['wp_sp_439'] = 'https://fr.wikipedia.org/wiki/Emil_Zátopek'
S['wp_sp_440'] = 'https://fr.wikipedia.org/wiki/Jacques_Anquetil'
S['wp_sp_441'] = 'https://fr.wikipedia.org/wiki/Pelé'
S['wp_sp_442'] = 'https://fr.wikipedia.org/wiki/Mohamed_Ali'
S['wp_sp_443'] = 'https://fr.wikipedia.org/wiki/Jean-Claude_Killy'
S['wp_sp_444'] = 'https://fr.wikipedia.org/wiki/Eddy_Merckx'
S['wp_sp_445'] = 'https://fr.wikipedia.org/wiki/Franz_Beckenbauer'
S['wp_sp_446'] = 'https://fr.wikipedia.org/wiki/Johan_Cruyff'
S['wp_sp_447'] = 'https://fr.wikipedia.org/wiki/Mark_Spitz'
S['wp_sp_448'] = 'https://fr.wikipedia.org/wiki/Bernard_Hinault'
S['wp_sp_449'] = 'https://fr.wikipedia.org/wiki/Alain_Prost'
S['wp_sp_450'] = 'https://fr.wikipedia.org/wiki/Michel_Platini'
S['wp_sp_451'] = 'https://fr.wikipedia.org/wiki/Björn_Borg'
S['wp_sp_452'] = 'https://fr.wikipedia.org/wiki/Martina_Navrátilová'
S['wp_sp_453'] = 'https://fr.wikipedia.org/wiki/Yannick_Noah'
S['wp_sp_454'] = 'https://fr.wikipedia.org/wiki/Ayrton_Senna'
S['wp_sp_455'] = 'https://fr.wikipedia.org/wiki/Diego_Maradona'
S['wp_sp_456'] = 'https://fr.wikipedia.org/wiki/Wayne_Gretzky'
S['wp_sp_457'] = 'https://fr.wikipedia.org/wiki/Carl_Lewis'
S['wp_sp_458'] = 'https://fr.wikipedia.org/wiki/Nadia_Comăneci'
S['wp_sp_459'] = 'https://fr.wikipedia.org/wiki/Michael_Jordan'
S['wp_sp_460'] = 'https://fr.wikipedia.org/wiki/Sergueï_Bubka'
S['wp_sp_461'] = 'https://fr.wikipedia.org/wiki/Marie-José_Pérec'
S['wp_sp_462'] = 'https://fr.wikipedia.org/wiki/Steffi_Graf'
S['wp_sp_463'] = 'https://fr.wikipedia.org/wiki/Michael_Schumacher'
S['wp_sp_464'] = 'https://fr.wikipedia.org/wiki/Zinédine_Zidane'
S['wp_sp_465'] = 'https://fr.wikipedia.org/wiki/Tiger_Woods'
S['wp_sp_466'] = 'https://fr.wikipedia.org/wiki/Roger_Federer'
S['wp_sp_467'] = 'https://fr.wikipedia.org/wiki/Serena_Williams'
S['wp_sp_468'] = 'https://fr.wikipedia.org/wiki/Tony_Parker'
S['wp_sp_469'] = 'https://fr.wikipedia.org/wiki/Lewis_Hamilton'
S['wp_sp_470'] = 'https://fr.wikipedia.org/wiki/Cristiano_Ronaldo'
S['wp_sp_471'] = 'https://fr.wikipedia.org/wiki/Michael_Phelps'
S['wp_sp_472'] = 'https://fr.wikipedia.org/wiki/Laure_Manaudou'
S['wp_sp_473'] = 'https://fr.wikipedia.org/wiki/Rafael_Nadal'
S['wp_sp_474'] = 'https://fr.wikipedia.org/wiki/Usain_Bolt'
S['wp_sp_475'] = 'https://fr.wikipedia.org/wiki/Lionel_Messi'
S['wp_sp_476'] = 'https://fr.wikipedia.org/wiki/Novak_Djokovic'
S['wp_sp_477'] = 'https://fr.wikipedia.org/wiki/Martin_Fourcade'
S['wp_sp_478'] = 'https://fr.wikipedia.org/wiki/Teddy_Riner'
S['wp_sp_479'] = 'https://fr.wikipedia.org/wiki/Antoine_Dupont'
S['wp_sp_480'] = 'https://fr.wikipedia.org/wiki/Simone_Biles'
S['wp_sp_481'] = 'https://fr.wikipedia.org/wiki/Kylian_Mbappé'
S['wp_sp_482'] = 'https://fr.wikipedia.org/wiki/Léon_Marchand'
# Sportives et sportifs (lot 11) : sources Wikipédia en français
SP = 'Sportives et sportifs'
FICHES += [
    (433, SP, 'Babe Ruth', '1895-02-06', '1948-08-16', False, 2, True, 'Légende du baseball américain aux New York Yankees.', 'wp_sp_433'),
    (434, SP, 'Paavo Nurmi', '1897-06-13', '1973-10-02', False, 2, True, 'Le « Finlandais volant » : neuf titres olympiques en course de fond.', 'wp_sp_434'),
    (435, SP, 'Suzanne Lenglen', '1899-05-24', '1938-07-04', False, 3, True, 'Première star du tennis féminin, six fois victorieuse à Wimbledon.', 'wp_sp_435'),
    (436, SP, 'Jesse Owens', '1913-09-12', '1980-03-31', False, 3, True, "Quatre médailles d'or aux Jeux de Berlin en 1936.", 'wp_sp_436'),
    (437, SP, 'Marcel Cerdan', '1916-07-22', '1949-10-28', False, 2, True, "Champion du monde de boxe des poids moyens, mort dans un accident d'avion.", 'wp_sp_437'),
    (438, SP, 'Fanny Blankers-Koen', '1918-04-26', '2004-01-25', False, 2, True, 'Quatre titres olympiques en 1948, élue athlète du siècle.', 'wp_sp_438'),
    (439, SP, 'Emil Zátopek', '1922-09-19', '2000-11-22', False, 2, True, "Triplé 5 000 m, 10 000 m et marathon aux Jeux d'Helsinki en 1952.", 'wp_sp_439'),
    (440, SP, 'Jacques Anquetil', '1934-01-08', '1987-11-18', False, 2, True, 'Premier coureur à gagner cinq Tours de France.', 'wp_sp_440'),
    (441, SP, 'Pelé', '1940-10-23', '2022-12-29', False, 3, True, 'Trois fois champion du monde de football avec le Brésil.', 'wp_sp_441'),
    (442, SP, 'Muhammad Ali', '1942-01-17', '2016-06-03', False, 3, True, 'Champion olympique puis trois fois champion du monde des poids lourds.', 'wp_sp_442'),
    (443, SP, 'Jean-Claude Killy', '1943-08-30', 'en cours', False, 2, True, 'Trois titres olympiques en ski alpin à Grenoble en 1968.', 'wp_sp_443'),
    (444, SP, 'Eddy Merckx', '1945-06-17', 'en cours', False, 3, True, 'Le « Cannibale » : cinq Tours de France et 525 victoires.', 'wp_sp_444'),
    (445, SP, 'Franz Beckenbauer', '1945-09-11', '2024-01-07', False, 2, True, 'Le « Kaiser », champion du monde comme joueur puis comme entraîneur.', 'wp_sp_445'),
    (446, SP, 'Johan Cruyff', '1947-04-25', '2016-03-24', False, 2, True, "Trois Ballons d'or, figure du football total néerlandais.", 'wp_sp_446'),
    (447, SP, 'Mark Spitz', '1950-02-10', 'en cours', False, 1, True, "Sept médailles d'or en natation aux Jeux de Munich en 1972.", 'wp_sp_447'),
    (448, SP, 'Bernard Hinault', '1954-11-14', 'en cours', False, 2, True, 'Cinq Tours de France, dernier Français vainqueur en 1985.', 'wp_sp_448'),
    (449, SP, 'Alain Prost', '1955-02-24', 'en cours', False, 2, True, 'Quatre fois champion du monde de Formule 1.', 'wp_sp_449'),
    (450, SP, 'Michel Platini', '1955-06-21', 'en cours', False, 2, True, "Trois Ballons d'or, champion d'Europe 1984 avec la France.", 'wp_sp_450'),
    (451, SP, 'Björn Borg', '1956-06-06', 'en cours', False, 2, True, 'Cinq Wimbledon de suite et six Roland-Garros.', 'wp_sp_451'),
    (452, SP, 'Martina Navrátilová', '1956-10-18', 'en cours', False, 2, True, 'Neuf titres à Wimbledon, record en simple.', 'wp_sp_452'),
    (453, SP, 'Yannick Noah', '1960-05-18', 'en cours', False, 2, True, 'Vainqueur de Roland-Garros en 1983, puis chanteur.', 'wp_sp_453'),
    (454, SP, 'Ayrton Senna', '1960-03-21', '1994-05-01', False, 3, True, "Trois titres de Formule 1, mort au Grand Prix d'Imola.", 'wp_sp_454'),
    (455, SP, 'Diego Maradona', '1960-10-30', '2020-11-25', False, 3, True, "Champion du monde 1986 avec l'Argentine.", 'wp_sp_455'),
    (456, SP, 'Wayne Gretzky', '1961-01-26', 'en cours', False, 1, True, "« The Great One », plus grand marqueur de l'histoire du hockey sur glace.", 'wp_sp_456'),
    (457, SP, 'Carl Lewis', '1961-07-01', 'en cours', False, 2, True, 'Neuf titres olympiques en sprint et en saut en longueur.', 'wp_sp_457'),
    (458, SP, 'Nadia Comăneci', '1961-11-12', 'en cours', False, 3, True, "Premier 10 parfait de l'histoire en gymnastique, à 14 ans en 1976.", 'wp_sp_458'),
    (459, SP, 'Michael Jordan', '1963-02-17', 'en cours', False, 3, True, 'Six titres NBA avec les Chicago Bulls.', 'wp_sp_459'),
    (460, SP, 'Sergueï Bubka', '1963-12-04', 'en cours', False, 1, True, 'A battu 35 fois le record du monde du saut à la perche.', 'wp_sp_460'),
    (461, SP, 'Marie-José Pérec', '1968-05-09', 'en cours', False, 2, True, 'Trois titres olympiques sur 200 et 400 mètres.', 'wp_sp_461'),
    (462, SP, 'Steffi Graf', '1969-06-14', 'en cours', False, 2, True, "Grand Chelem doré en 1988 : les quatre tournois et l'or olympique.", 'wp_sp_462'),
    (463, SP, 'Michael Schumacher', '1969-01-03', 'en cours', False, 2, True, 'Sept fois champion du monde de Formule 1.', 'wp_sp_463'),
    (464, SP, 'Zinédine Zidane', '1972-06-23', 'en cours', False, 3, True, 'Champion du monde 1998, deux buts en finale.', 'wp_sp_464'),
    (465, SP, 'Tiger Woods', '1975-12-30', 'en cours', False, 2, True, 'Quinze tournois majeurs de golf.', 'wp_sp_465'),
    (466, SP, 'Roger Federer', '1981-08-08', 'en cours', False, 3, True, 'Vingt titres du Grand Chelem, huit fois vainqueur à Wimbledon.', 'wp_sp_466'),
    (467, SP, 'Serena Williams', '1981-09-26', 'en cours', False, 3, True, 'Vingt-trois titres du Grand Chelem en simple.', 'wp_sp_467'),
    (468, SP, 'Tony Parker', '1982-05-17', 'en cours', False, 2, True, 'Quatre titres NBA avec les San Antonio Spurs.', 'wp_sp_468'),
    (469, SP, 'Lewis Hamilton', '1985-01-07', 'en cours', False, 2, True, 'Sept titres de Formule 1, record partagé avec Schumacher.', 'wp_sp_469'),
    (470, SP, 'Cristiano Ronaldo', '1985-02-05', 'en cours', False, 3, True, "Cinq Ballons d'or, meilleur buteur de l'histoire en sélection.", 'wp_sp_470'),
    (471, SP, 'Michael Phelps', '1985-06-30', 'en cours', False, 3, True, 'Vingt-trois titres olympiques en natation, record absolu.', 'wp_sp_471'),
    (472, SP, 'Laure Manaudou', '1986-10-09', 'en cours', False, 1, True, 'Championne olympique du 400 m nage libre en 2004.', 'wp_sp_472'),
    (473, SP, 'Rafael Nadal', '1986-06-03', 'en cours', False, 3, True, 'Quatorze victoires à Roland-Garros, record dans un même tournoi.', 'wp_sp_473'),
    (474, SP, 'Usain Bolt', '1986-08-21', 'en cours', False, 3, True, 'Records du monde du 100 et du 200 mètres depuis 2009.', 'wp_sp_474'),
    (475, SP, 'Lionel Messi', '1987-06-24', 'en cours', False, 3, True, "Huit Ballons d'or, champion du monde 2022.", 'wp_sp_475'),
    (476, SP, 'Novak Djokovic', '1987-05-22', 'en cours', False, 3, True, 'Au moins vingt-quatre titres du Grand Chelem, record masculin.', 'wp_sp_476'),
    (477, SP, 'Martin Fourcade', '1988-09-14', 'en cours', False, 2, True, 'Cinq titres olympiques en biathlon, retraité en 2020.', 'wp_sp_477'),
    (478, SP, 'Teddy Riner', '1989-04-07', 'en cours', False, 3, True, "Judoka aux onze titres mondiaux et cinq médailles d'or olympiques.", 'wp_sp_478'),
    (479, SP, 'Antoine Dupont', '1996-11-15', 'en cours', False, 2, True, 'Demi de mêlée du XV de France, champion olympique de rugby à sept en 2024.', 'wp_sp_479'),
    (480, SP, 'Simone Biles', '1997-03-14', 'en cours', False, 2, True, "Gymnaste la plus titrée de l'histoire.", 'wp_sp_480'),
    (481, SP, 'Kylian Mbappé', '1998-12-20', 'en cours', False, 3, True, 'Champion du monde 2018, triplé en finale 2022.', 'wp_sp_481'),
    (482, SP, 'Léon Marchand', '2002-05-17', 'en cours', False, 3, True, 'Quatre titres olympiques en natation aux Jeux de Paris 2024.', 'wp_sp_482'),
]

# Jeux Olympiques (lot 12)
JO = 'Jeux Olympiques modernes'
S['wp_olympie'] = 'https://fr.wikipedia.org/wiki/Jeux_olympiques_antiques'
S['wp_sorbonne'] = 'https://fr.wikipedia.org/wiki/Congrès_olympique_de_1894'
FICHES += [
    (483, "Jeux d'Olympie", 'Jeux antiques d\'Olympie', '-776', '393', True, 3, False, "Jeux en l'honneur de Zeus, tous les quatre ans pendant plus d'un millénaire, jusqu'à leur interdiction sous Théodose.", 'wp_olympie'),
    (484, JO, 'Congrès de la Sorbonne', '1894-06-23', None, False, 2, False, "Pierre de Coubertin fait voter le retour des Jeux et la création du Comité international olympique.", 'wp_sorbonne'),
    (485, JO, "Jeux d'été d'Athènes 1896", '1896-04-06', '1896-04-15', False, 3, False, 'Premiers Jeux modernes, voulus par Pierre de Coubertin.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_de_1896'),
    (486, JO, "Jeux d'été de Paris 1900", '1900-05-14', '1900-10-28', False, 2, False, "Mêlés à l'Exposition universelle ; premières femmes en compétition.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_de_1900'),
    (487, JO, "Jeux d'été de Saint-Louis 1904", '1904-07-01', '1904-11-23', False, 1, False, 'Premiers Jeux en Amérique, peu de pays présents.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_de_1904'),
    (488, JO, "Jeux d'été de Londres 1908", '1908-04-27', '1908-10-31', False, 1, False, 'Premier stade construit pour les Jeux.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_de_1908'),
    (489, JO, "Jeux d'été de Stockholm 1912", '1912-07-06', '1912-07-22', False, 1, False, 'Premier chronométrage électrique.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_de_1912'),
    (490, JO, "Jeux d'été d'Anvers 1920", '1920-08-14', '1920-09-12', False, 1, False, "Premiers Jeux d'après-guerre ; serment et drapeau olympiques.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_de_1920'),
    (491, JO, "Jeux d'hiver de Chamonix 1924", '1924-01-25', '1924-02-05', False, 3, False, "Premiers Jeux d'hiver, en France.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1924'),
    (492, JO, "Jeux d'été de Paris 1924", '1924-07-05', '1924-07-27', False, 2, False, 'Derniers Jeux de Coubertin ; première devise « plus vite, plus haut, plus fort ».', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1924'),
    (493, JO, "Jeux d'hiver de Saint-Moritz 1928", '1928-02-11', '1928-02-19', False, 1, False, "Premiers Jeux d'hiver séparés d'un pays d'été.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1928'),
    (494, JO, "Jeux d'été d'Amsterdam 1928", '1928-07-28', '1928-08-12', False, 1, False, 'Première flamme olympique allumée dans le stade.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1928'),
    (495, JO, "Jeux d'hiver de Lake Placid 1932", '1932-02-04', '1932-02-13', False, 1, False, "Premiers Jeux d'hiver aux États-Unis.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1932'),
    (496, JO, "Jeux d'été de Los Angeles 1932", '1932-07-30', '1932-08-14', False, 1, False, 'Premier village olympique et premiers podiums.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1932'),
    (497, JO, "Jeux d'hiver de Garmisch-Partenkirchen 1936", '1936-02-06', '1936-02-16', False, 1, False, 'Ski alpin au programme pour la première fois.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1936'),
    (498, JO, "Jeux d'été de Berlin 1936", '1936-08-01', '1936-08-16', False, 3, False, "Jeux de propagande nazie ; Jesse Owens y gagne quatre médailles d'or.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1936'),
    (499, JO, "Jeux d'hiver de Saint-Moritz 1948", '1948-01-30', '1948-02-08', False, 1, False, "Retour des Jeux d'hiver après la guerre.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1948'),
    (500, JO, "Jeux d'été de Londres 1948", '1948-07-29', '1948-08-14', False, 2, False, "Les « Jeux de l'austérité » ; Fanny Blankers-Koen y gagne quatre titres.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1948'),
    (501, JO, "Jeux d'hiver d'Oslo 1952", '1952-02-14', '1952-02-25', False, 1, False, "Premiers Jeux d'hiver dans un pays nordique.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1952'),
    (502, JO, "Jeux d'été d'Helsinki 1952", '1952-07-19', '1952-08-03', False, 1, False, "Premiers Jeux de l'URSS ; triplé de Zátopek.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1952'),
    (503, JO, "Jeux d'hiver de Cortina d'Ampezzo 1956", '1956-01-26', '1956-02-05', False, 1, False, "Premiers Jeux d'hiver télévisés.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1956'),
    (504, JO, "Jeux d'été de Melbourne 1956", '1956-11-22', '1956-12-08', False, 1, False, "Premiers Jeux de l'hémisphère sud ; équitation courue à Stockholm.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1956'),
    (505, JO, "Jeux d'hiver de Squaw Valley 1960", '1960-02-18', '1960-02-28', False, 1, False, 'Premiers résultats calculés par ordinateur.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1960'),
    (506, JO, "Jeux d'été de Rome 1960", '1960-08-25', '1960-09-11', False, 1, False, 'Abebe Bikila gagne le marathon pieds nus.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1960'),
    (507, JO, "Jeux d'hiver d'Innsbruck 1964", '1964-01-29', '1964-02-09', False, 1, False, 'Luge au programme pour la première fois.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1964'),
    (508, JO, "Jeux d'été de Tokyo 1964", '1964-10-10', '1964-10-24', False, 2, False, 'Premiers Jeux en Asie.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1964'),
    (509, JO, "Jeux d'hiver de Grenoble 1968", '1968-02-06', '1968-02-18', False, 2, False, 'Triplé de Jean-Claude Killy en ski alpin.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1968'),
    (510, JO, "Jeux d'été de Mexico 1968", '1968-10-12', '1968-10-27', False, 2, False, 'Saut de Bob Beamon et poings levés de Tommie Smith et John Carlos.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1968'),
    (511, JO, "Jeux d'hiver de Sapporo 1972", '1972-02-03', '1972-02-13', False, 1, False, "Premiers Jeux d'hiver en Asie.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1972'),
    (512, JO, "Jeux d'été de Munich 1972", '1972-08-26', '1972-09-11', False, 2, False, "Prise d'otages et assassinat d'athlètes israéliens ; sept titres de Mark Spitz.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1972'),
    (513, JO, "Jeux d'hiver d'Innsbruck 1976", '1976-02-04', '1976-02-15', False, 1, False, 'Innsbruck accueille les Jeux une deuxième fois.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1976'),
    (514, JO, "Jeux d'été de Montréal 1976", '1976-07-17', '1976-08-01', False, 2, False, 'Boycott de pays africains ; premier 10 de Nadia Comăneci.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1976'),
    (515, JO, "Jeux d'hiver de Lake Placid 1980", '1980-02-13', '1980-02-24', False, 1, False, "Victoire des étudiants américains sur l'URSS en hockey.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1980'),
    (516, JO, "Jeux d'été de Moscou 1980", '1980-07-19', '1980-08-03', False, 2, False, 'Boycottés par les États-Unis et une soixantaine de pays.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1980'),
    (517, JO, "Jeux d'hiver de Sarajevo 1984", '1984-02-08', '1984-02-19', False, 1, False, "Premiers Jeux d'hiver dans un pays socialiste.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1984'),
    (518, JO, "Jeux d'été de Los Angeles 1984", '1984-07-28', '1984-08-12', False, 2, False, "Boycottés par l'URSS ; quatre titres de Carl Lewis.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1984'),
    (519, JO, "Jeux d'hiver de Calgary 1988", '1988-02-13', '1988-02-28', False, 1, False, "Premiers Jeux d'hiver sur seize jours.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1988'),
    (520, JO, "Jeux d'été de Séoul 1988", '1988-09-17', '1988-10-02', False, 2, False, 'Ben Johnson déchu de son titre du 100 m pour dopage.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1988'),
    (521, JO, "Jeux d'hiver d'Albertville 1992", '1992-02-08', '1992-02-23', False, 2, False, 'Cérémonies de Philippe Decouflé, en Savoie.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1992'),
    (522, JO, "Jeux d'été de Barcelone 1992", '1992-07-25', '1992-08-09', False, 2, False, 'La « Dream Team » américaine en basket.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1992'),
    (523, JO, "Jeux d'hiver de Lillehammer 1994", '1994-02-12', '1994-02-27', False, 1, False, "Premiers Jeux d'hiver décalés de deux ans.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1994'),
    (524, JO, "Jeux d'été d'Atlanta 1996", '1996-07-19', '1996-08-04', False, 2, False, 'Doublé 200-400 m de Marie-José Pérec.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_1996'),
    (525, JO, "Jeux d'hiver de Nagano 1998", '1998-02-07', '1998-02-22', False, 1, False, 'Arrivée du snowboard aux Jeux.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_1998'),
    (526, JO, "Jeux d'été de Sydney 2000", '2000-09-15', '2000-10-01', False, 2, False, 'Victoire de Cathy Freeman sur 400 m.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_2000'),
    (527, JO, "Jeux d'hiver de Salt Lake City 2002", '2002-02-08', '2002-02-24', False, 1, False, 'Jeux marqués par un scandale de jugement en patinage.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_2002'),
    (528, JO, "Jeux d'été d'Athènes 2004", '2004-08-13', '2004-08-29', False, 2, False, 'Retour des Jeux en Grèce.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_2004'),
    (529, JO, "Jeux d'hiver de Turin 2006", '2006-02-10', '2006-02-26', False, 1, False, "Jeux d'hiver dans les Alpes italiennes.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_2006'),
    (530, JO, "Jeux d'été de Pékin 2008", '2008-08-08', '2008-08-24', False, 3, False, "Huit titres de Michael Phelps, triplé d'Usain Bolt.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_2008'),
    (531, JO, "Jeux d'hiver de Vancouver 2010", '2010-02-12', '2010-02-28', False, 1, False, 'Titre olympique du Canada en hockey à domicile.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_2010'),
    (532, JO, "Jeux d'été de Londres 2012", '2012-07-27', '2012-08-12', False, 2, False, 'Londres accueille les Jeux pour la troisième fois.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_2012'),
    (533, JO, "Jeux d'hiver de Sotchi 2014", '2014-02-07', '2014-02-23', False, 1, False, "Jeux d'hiver les plus chers de l'histoire ; dopage organisé russe révélé ensuite.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_2014'),
    (534, JO, "Jeux d'été de Rio de Janeiro 2016", '2016-08-05', '2016-08-21', False, 2, False, 'Premiers Jeux en Amérique du Sud.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_2016'),
    (535, JO, "Jeux d'hiver de PyeongChang 2018", '2018-02-09', '2018-02-25', False, 1, False, 'Les deux Corées défilent ensemble.', 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_2018'),
    (536, JO, "Jeux d'été de Tokyo 2020", '2021-07-23', '2021-08-08', False, 2, False, "Reportés d'un an à cause du Covid-19, tenus sans public.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_2020'),
    (537, JO, "Jeux d'hiver de Pékin 2022", '2022-02-04', '2022-02-20', False, 1, False, "Pékin, première ville hôte des Jeux d'été et d'hiver.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_2022'),
    (538, JO, "Jeux d'été de Paris 2024", '2024-07-26', '2024-08-11', False, 3, False, "Cérémonie d'ouverture sur la Seine ; quatre titres de Léon Marchand.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27%C3%A9t%C3%A9_de_2024'),
    (539, JO, "Jeux d'hiver de Milan-Cortina 2026", '2026-02-06', '2026-02-22', False, 2, False, "Jeux partagés entre Milan et Cortina d'Ampezzo.", 'u:https://fr.wikipedia.org/wiki/Jeux_olympiques_d%27hiver_de_2026'),
]

S['wp_ex_540'] = 'https://fr.wikipedia.org/w/index.php?search=Great%20Exhibition'
S['wp_ex_541'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201855'
S['wp_ex_542'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20internationale%20de%201862'
S['wp_ex_543'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201867'
S['wp_ex_544'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201873'
S['wp_ex_545'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201876'
S['wp_ex_546'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201878'
S['wp_ex_547'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201888'
S['wp_ex_548'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201889'
S['wp_ex_549'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201893'
S['wp_ex_550'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20internationale%20de%20Bruxelles%20de%201897'
S['wp_ex_551'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201900'
S['wp_ex_552'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201904'
S['wp_ex_553'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%20Li%C3%A8ge%20de%201905'
S['wp_ex_554'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20internationale%20de%20Milan%20de%201906'
S['wp_ex_555'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20internationale%20de%20Panama-Pacifique'
S['wp_ex_556'] = 'https://fr.wikipedia.org/w/index.php?search=Century%20of%20Progress'
S['wp_ex_557'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20internationale%20de%201937'
S['wp_ex_558'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201939'
S['wp_ex_559'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201958'
S['wp_ex_560'] = 'https://fr.wikipedia.org/w/index.php?search=Century%2021%20Exposition'
S['wp_ex_561'] = 'https://fr.wikipedia.org/w/index.php?search=Foire%20internationale%20de%20New%20York%201964-1965'
S['wp_ex_562'] = 'https://fr.wikipedia.org/w/index.php?search=Expo%2067'
S['wp_ex_563'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201970'
S['wp_ex_564'] = 'https://fr.wikipedia.org/w/index.php?search=Expo%2074'
S['wp_ex_565'] = 'https://fr.wikipedia.org/w/index.php?search=Expo%2086'
S['wp_ex_566'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%201992'
S['wp_ex_567'] = 'https://fr.wikipedia.org/w/index.php?search=Expo%2098'
S['wp_ex_568'] = 'https://fr.wikipedia.org/w/index.php?search=Expo%202000'
S['wp_ex_569'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%202005'
S['wp_ex_570'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20internationale%20de%202008'
S['wp_ex_571'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%202010'
S['wp_ex_572'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%202015'
S['wp_ex_573'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%202020'
S['wp_ex_574'] = 'https://fr.wikipedia.org/w/index.php?search=Exposition%20universelle%20de%202025'
# Expositions universelles (lot 13)
EX = 'Expositions universelles'
FICHES += [
    (540, EX, 'Great Exhibition de Londres 1851', '1851-05-01', '1851-10-15', False, 3, False, 'Première exposition universelle, dans le Crystal Palace de verre et de fer.', 'wp_ex_540'),
    (541, EX, 'Exposition universelle de Paris 1855', '1855-05-15', '1855-11-15', False, 2, False, 'Première exposition parisienne, sur les Champs-Élysées ; classement des vins de Bordeaux.', 'wp_ex_541'),
    (542, EX, 'Exposition internationale de Londres 1862', '1862-05-01', '1862-11', False, 1, False, 'Seconde exposition londonienne, à South Kensington.', 'wp_ex_542'),
    (543, EX, 'Exposition universelle de Paris 1867', '1867-04-01', '1867-11-03', False, 2, False, 'Sur le Champ-de-Mars, sous Napoléon III ; premier pavillon du Japon.', 'wp_ex_543'),
    (544, EX, 'Exposition universelle de Vienne 1873', '1873-05-01', '1873-10-31', False, 1, False, 'Dans le parc du Prater ; perturbée par un krach boursier et le choléra.', 'wp_ex_544'),
    (545, EX, 'Exposition du Centenaire de Philadelphie 1876', '1876-05-10', '1876-11-10', False, 2, False, "Centenaire de l'indépendance américaine ; le téléphone de Bell y est présenté.", 'wp_ex_545'),
    (546, EX, 'Exposition universelle de Paris 1878', '1878-05-01', '1878-11-10', False, 2, False, 'Palais du Trocadéro ; la tête de la statue de la Liberté y est exposée.', 'wp_ex_546'),
    (547, EX, 'Exposition universelle de Barcelone 1888', '1888-05-20', '1888-12-09', False, 1, False, 'Première exposition universelle en Espagne ; Arc de triomphe de Barcelone.', 'wp_ex_547'),
    (548, EX, 'Exposition universelle de Paris 1889', '1889-05-06', '1889-10-31', False, 3, False, 'Centenaire de la Révolution : la tour Eiffel et la galerie des Machines.', 'wp_ex_548'),
    (549, EX, 'Exposition colombienne de Chicago 1893', '1893-05-01', '1893-10-30', False, 2, False, "Quatre cents ans de l'arrivée de Colomb ; première grande roue.", 'wp_ex_549'),
    (550, EX, 'Exposition internationale de Bruxelles 1897', '1897-05-10', '1897-11-08', False, 1, False, 'Exposition partagée entre Bruxelles et Tervuren.', 'wp_ex_550'),
    (551, EX, 'Exposition universelle de Paris 1900', '1900-04-14', '1900-11-12', False, 3, False, 'Grand et Petit Palais, pont Alexandre-III, première ligne de métro ; 50 millions de visiteurs.', 'wp_ex_551'),
    (552, EX, 'Exposition de Saint-Louis 1904', '1904-04-30', '1904-12-01', False, 2, False, "Centenaire de l'achat de la Louisiane, avec les Jeux olympiques la même année.", 'wp_ex_552'),
    (553, EX, 'Exposition universelle de Liège 1905', '1905-04', '1905-11', False, 1, False, "Soixante-quinze ans de l'indépendance belge.", 'wp_ex_553'),
    (554, EX, 'Exposition internationale de Milan 1906', '1906-04', '1906-11', False, 1, False, "Consacrée aux transports, pour l'ouverture du tunnel du Simplon.", 'wp_ex_554'),
    (555, EX, 'Exposition Panama-Pacifique de San Francisco 1915', '1915-02-20', '1915-12-04', False, 1, False, 'Ouverture du canal de Panama et renaissance de la ville après le séisme de 1906.', 'wp_ex_555'),
    (556, EX, 'Century of Progress de Chicago', '1933-05-27', '1934-10-31', False, 1, False, 'Centenaire de Chicago, deux saisons en 1933 et 1934.', 'wp_ex_556'),
    (557, EX, 'Exposition internationale de Paris 1937', '1937-05-25', '1937-11-25', False, 2, False, 'Palais de Chaillot ; pavillons allemand et soviétique face à face, Guernica de Picasso.', 'wp_ex_557'),
    (558, EX, 'Exposition universelle de New York 1939', '1939-04-30', '1940-10-27', False, 2, False, '« Le monde de demain » : premières démonstrations publiques de la télévision.', 'wp_ex_558'),
    (559, EX, 'Expo 58 de Bruxelles', '1958-04-17', '1958-10-19', False, 3, False, "Première grande exposition après la guerre ; l'Atomium.", 'wp_ex_559'),
    (560, EX, 'Century 21 de Seattle', '1962-04-21', '1962-10-21', False, 1, False, "L'homme à l'ère spatiale ; la Space Needle.", 'wp_ex_560'),
    (561, EX, 'Foire internationale de New York 1964', '1964-04-22', '1965-10-17', False, 1, False, "L'Unisphère ; exposition non reconnue par le Bureau international des expositions.", 'wp_ex_561'),
    (562, EX, 'Expo 67 de Montréal', '1967-04-28', '1967-10-27', False, 3, False, 'Centenaire du Canada, « Terre des Hommes » ; Habitat 67.', 'wp_ex_562'),
    (563, EX, "Expo 70 d'Osaka", '1970-03-15', '1970-09-13', False, 2, False, 'Première exposition universelle en Asie, 64 millions de visiteurs.', 'wp_ex_563'),
    (564, EX, 'Expo 74 de Spokane', '1974-05-04', '1974-11-03', False, 1, False, "Première exposition consacrée à l'environnement.", 'wp_ex_564'),
    (565, EX, 'Expo 86 de Vancouver', '1986-05', '1986-10', False, 1, False, 'Exposition sur les transports et les communications.', 'wp_ex_565'),
    (566, EX, 'Expo 92 de Séville', '1992-04-20', '1992-10-12', False, 2, False, "Cinq cents ans des voyages de Colomb, sur l'île de la Cartuja.", 'wp_ex_566'),
    (567, EX, 'Expo 98 de Lisbonne', '1998-05-22', '1998-09-30', False, 2, False, "Les océans ; l'Oceanário de Lisbonne.", 'wp_ex_567'),
    (568, EX, 'Expo 2000 de Hanovre', '2000-06-01', '2000-10-31', False, 1, False, "L'homme, la nature et la technique ; 180 pays présents.", 'wp_ex_568'),
    (569, EX, "Expo 2005 d'Aichi", '2005-03-25', '2005-09-25', False, 1, False, '« La sagesse de la nature », près de Nagoya.', 'wp_ex_569'),
    (570, EX, 'Expo 2008 de Saragosse', '2008-06', '2008-09', False, 1, False, "Exposition consacrée à l'eau.", 'wp_ex_570'),
    (571, EX, 'Expo 2010 de Shanghai', '2010-05-01', '2010-10-31', False, 2, False, "Plus grande exposition de l'histoire, plus de 70 millions de visiteurs.", 'wp_ex_571'),
    (572, EX, 'Expo 2015 de Milan', '2015-05-01', '2015-10-31', False, 1, False, '« Nourrir la planète, énergie pour la vie ».', 'wp_ex_572'),
    (573, EX, 'Expo 2020 de Dubaï', '2021-10-01', '2022-03-31', False, 2, False, "Repoussée d'un an à cause du Covid-19 ; première au Moyen-Orient.", 'wp_ex_573'),
    (574, EX, "Expo 2025 d'Osaka", '2025-04-13', '2025-10-13', False, 2, False, "« Concevoir la société future pour nos vies », sur l'île de Yumeshima.", 'wp_ex_574'),
]

# Dessins animés (lot 14)
DA = 'Dessins animés'
DJ = 'Dessins animés japonais'
FICHES += [
    (575, DA, 'Émile Reynaud', '1844', '1918', False, 3, True, 'Inventeur du praxinoscope et du théâtre optique, père du dessin animé projeté.', 'u:https://fr.wikipedia.org/w/index.php?search=%C3%89mile%20Reynaud'),
    (576, DA, 'Émile Cohl', '1857', '1938', False, 3, True, 'Auteur de Fantasmagorie, premier dessin animé sur pellicule.', 'u:https://fr.wikipedia.org/w/index.php?search=%C3%89mile%20Cohl'),
    (577, DA, 'Winsor McCay', '1871-09-26', '1934-07-26', False, 2, True, 'Dessinateur de Little Nemo et de Gertie le dinosaure.', 'u:https://fr.wikipedia.org/w/index.php?search=Winsor%20McCay'),
    (578, DA, 'Max Fleischer', '1883', '1972', False, 2, True, 'Créateur de Betty Boop et adaptateur de Popeye au cinéma.', 'u:https://fr.wikipedia.org/w/index.php?search=Max%20Fleischer'),
    (579, DA, 'Walt Disney', '1901-12-05', '1966-12-15', False, 3, True, 'Créateur de Mickey, du premier long métrage animé en couleurs et de Disneyland.', 'u:https://fr.wikipedia.org/w/index.php?search=Walt%20Disney'),
    (580, DA, 'Paul Grimault', '1905', '1994', False, 2, True, "Grand nom de l'animation française, auteur du Roi et l'Oiseau avec Jacques Prévert.", 'u:https://fr.wikipedia.org/w/index.php?search=Paul%20Grimault'),
    (581, DA, 'Tex Avery', '1908-02-26', '1980-08-26', False, 2, True, 'Maître du burlesque chez Warner puis MGM, créateur de Droopy.', 'u:https://fr.wikipedia.org/w/index.php?search=Tex%20Avery'),
    (582, DA, 'Chuck Jones', '1912-09-21', '2002-02-22', False, 2, True, 'Réalisateur des Looney Tunes : Bip Bip et Coyote, Bugs Bunny.', 'u:https://fr.wikipedia.org/w/index.php?search=Chuck%20Jones'),
    (583, DJ, 'Osamu Tezuka', '1928-11-03', '1989', False, 2, True, "Le « dieu du manga », créateur d'Astro le petit robot.", 'u:https://fr.wikipedia.org/w/index.php?search=Osamu%20Tezuka'),
    (584, DJ, 'Isao Takahata', '1935-10-29', '2018-04-05', False, 2, True, 'Cofondateur du studio Ghibli, auteur du Tombeau des lucioles.', 'u:https://fr.wikipedia.org/w/index.php?search=Isao%20Takahata'),
    (585, DJ, 'Hayao Miyazaki', '1941-01-05', 'en cours', False, 3, True, 'Cofondateur du studio Ghibli : Totoro, Princesse Mononoké, Le Voyage de Chihiro.', 'u:https://fr.wikipedia.org/w/index.php?search=Hayao%20Miyazaki'),
    (586, DA, 'Michel Ocelot', '1943', 'en cours', False, 2, True, 'Créateur de Kirikou et des contes en silhouettes.', 'u:https://fr.wikipedia.org/w/index.php?search=Michel%20Ocelot'),
    (587, DA, 'Sylvain Chomet', '1963-11-10', 'en cours', False, 1, True, "Auteur des Triplettes de Belleville et de L'Illusionniste.", 'u:https://fr.wikipedia.org/w/index.php?search=Sylvain%20Chomet'),
    (588, DA, "Pantomimes lumineuses d'Émile Reynaud", '1892-10-28', None, False, 3, False, "Premières projections publiques de dessins animés, au musée Grévin ; date de la Journée mondiale de l'animation.", 'u:https://fr.wikipedia.org/w/index.php?search=Pantomimes%20lumineuses'),
    (589, DA, 'Fantasmagorie', '1908-08-17', None, False, 3, False, "Film d'Émile Cohl, considéré comme le premier dessin animé.", 'u:https://fr.wikipedia.org/w/index.php?search=Fantasmagorie%20film'),
    (590, DA, 'Gertie le dinosaure', '1914', None, False, 2, False, "Film de Winsor McCay, l'un des premiers personnages animés à avoir une vraie personnalité.", 'u:https://fr.wikipedia.org/w/index.php?search=Gertie%20le%20dinosaure'),
    (591, DA, 'Steamboat Willie', '1928-11-18', None, False, 3, False, 'Première apparition de Mickey avec un son synchronisé.', 'u:https://fr.wikipedia.org/w/index.php?search=Steamboat%20Willie'),
    (592, DA, 'Blanche-Neige et les Sept Nains', '1937-12-21', None, False, 3, False, "Premier long métrage d'animation de Disney.", 'u:https://fr.wikipedia.org/wiki/Blanche-Neige_et_les_Sept_Nains'),
    (593, DA, 'Pinocchio (Disney)', '1940-02-07', None, False, 2, False, 'Deuxième long métrage de Disney.', 'u:https://fr.wikipedia.org/wiki/Pinocchio_(film,_1940)'),
    (594, DA, 'Fantasia', '1940-11-13', None, False, 2, False, "Musique classique et animation, avec l'Apprenti sorcier.", 'u:https://fr.wikipedia.org/wiki/Fantasia_(film,_1940)'),
    (595, DA, 'Bambi', '1942-08-13', None, False, 2, False, "Long métrage de Disney sur la vie d'un faon.", 'u:https://fr.wikipedia.org/wiki/Bambi_(film,_1942)'),
    (596, DA, 'Cendrillon (Disney)', '1950-02-15', None, False, 2, False, 'Le succès qui sauve le studio Disney après la guerre.', 'u:https://fr.wikipedia.org/wiki/Cendrillon_(film,_1950)'),
    (597, DA, 'Peter Pan (Disney)', '1953-02-05', None, False, 2, False, 'Adaptation du roman de J. M. Barrie.', 'u:https://fr.wikipedia.org/wiki/Peter_Pan_(film,_1953)'),
    (598, DA, 'La Belle et le Clochard', '1955-06-22', None, False, 1, False, 'Premier long métrage animé de Disney en CinémaScope.', 'u:https://fr.wikipedia.org/wiki/La_Belle_et_le_Clochard'),
    (599, DA, 'Ouverture de Disneyland', '1955-07-17', None, False, 3, False, 'Premier parc Disney, à Anaheim en Californie.', 'u:https://fr.wikipedia.org/w/index.php?search=Disneyland'),
    (600, DA, 'La Belle au bois dormant (Disney)', '1959-01-29', None, False, 1, False, 'Conte de Perrault animé par Disney.', 'u:https://fr.wikipedia.org/wiki/La_Belle_au_bois_dormant_(film,_1959)'),
    (601, DA, 'Les 101 Dalmatiens', '1961-01-25', None, False, 2, False, 'Premier film Disney animé par photocopie des dessins.', 'u:https://fr.wikipedia.org/wiki/Les_101_Dalmatiens_(film,_1961)'),
    (602, DA, 'Le Livre de la jungle (Disney)', '1967-10-18', None, False, 2, False, 'Dernier film supervisé par Walt Disney, sorti après sa mort.', 'u:https://fr.wikipedia.org/wiki/Le_Livre_de_la_jungle_(film,_1967)'),
    (603, DA, 'Astérix le Gaulois (dessin animé)', '1967-12-20', None, False, 2, False, "Premier film d'animation d'Astérix.", 'u:https://fr.wikipedia.org/w/index.php?search=Ast%C3%A9rix%20le%20Gaulois%20film%201967'),
    (604, DA, 'Les Aristochats', '1970-12-24', None, False, 2, False, "Premier long métrage de Disney fait entièrement après la mort de Walt Disney ; l'histoire se passe à Paris.", 'u:https://fr.wikipedia.org/wiki/Les_Aristochats'),
    (605, DJ, 'Goldorak à la télévision française', '1978-07-03', None, False, 2, False, 'Première diffusion dans Récré A2 ; début de la vague des dessins animés japonais en France.', 'u:https://fr.wikipedia.org/w/index.php?search=Goldorak'),
    (606, DA, "Le Roi et l'Oiseau", '1980-03-19', None, False, 2, False, 'Film de Paul Grimault et Jacques Prévert, commencé en 1948.', 'u:https://fr.wikipedia.org/w/index.php?search=Le%20Roi%20et%20l%27Oiseau'),
    (607, DJ, 'Création du studio Ghibli', '1985', None, False, 3, False, 'Studio japonais fondé par Hayao Miyazaki et Isao Takahata.', 'u:https://fr.wikipedia.org/w/index.php?search=Studio%20Ghibli'),
    (608, DJ, 'Mon voisin Totoro', '1988-04-16', None, False, 2, False, "Film de Hayao Miyazaki, devenu l'emblème du studio Ghibli.", 'u:https://fr.wikipedia.org/w/index.php?search=Mon%20voisin%20Totoro'),
    (609, DJ, 'Akira', '1988-07-16', None, False, 2, False, "Film de Katsuhiro Ōtomo qui fait connaître l'animation japonaise adulte en Occident.", 'u:https://fr.wikipedia.org/w/index.php?search=Akira%20film'),
    (610, DA, 'La Petite Sirène (Disney)', '1989-11-17', None, False, 2, False, 'Début de la « renaissance » de Disney.', 'u:https://fr.wikipedia.org/wiki/La_Petite_Sir%C3%A8ne_(film,_1989)'),
    (611, DA, 'Les Simpson', '1989-12-17', None, False, 2, False, 'Série de Matt Groening, plus longue série animée américaine.', 'u:https://fr.wikipedia.org/w/index.php?search=Les%20Simpson'),
    (612, DA, 'La Belle et la Bête (Disney)', '1991-11-22', None, False, 2, False, "Premier film d'animation nommé à l'Oscar du meilleur film.", 'u:https://fr.wikipedia.org/wiki/La_Belle_et_la_B%C3%AAte_(film,_1991)'),
    (613, DA, 'Ouverture de Disneyland Paris', '1992-04-12', None, False, 2, False, "Parc Disney de Marne-la-Vallée, d'abord appelé Euro Disney.", 'u:https://fr.wikipedia.org/w/index.php?search=Disneyland%20Paris'),
    (614, DA, 'Aladdin (Disney)', '1992-11-25', None, False, 2, False, 'Le génie doublé par Robin Williams en version originale.', 'u:https://fr.wikipedia.org/wiki/Aladdin_(film,_1992)'),
    (615, DA, 'Le Roi lion', '1994-06-24', None, False, 3, False, "Un des plus grands succès de l'animation dessinée à la main.", 'u:https://fr.wikipedia.org/wiki/Le_Roi_lion'),
    (616, DA, 'Toy Story', '1995-11-22', None, False, 3, False, 'Premier long métrage entièrement en images de synthèse, par Pixar.', 'u:https://fr.wikipedia.org/w/index.php?search=Toy%20Story'),
    (617, DJ, 'Princesse Mononoké', '1997', None, False, 2, False, 'Film de Miyazaki, plus gros succès du cinéma japonais à sa sortie.', 'u:https://fr.wikipedia.org/w/index.php?search=Princesse%20Mononok%C3%A9'),
    (618, DA, 'Kirikou et la Sorcière', '1998-12-09', None, False, 3, False, "Film de Michel Ocelot d'après un conte africain.", 'u:https://fr.wikipedia.org/w/index.php?search=Kirikou%20et%20la%20Sorci%C3%A8re'),
    (619, DJ, 'Le Voyage de Chihiro', '2001', None, False, 3, False, "Film de Miyazaki, Ours d'or à Berlin et Oscar du meilleur film d'animation.", 'u:https://fr.wikipedia.org/w/index.php?search=Le%20Voyage%20de%20Chihiro'),
    (620, DA, 'Shrek', '2001', None, False, 2, False, "Film de DreamWorks, premier Oscar du meilleur film d'animation.", 'u:https://fr.wikipedia.org/w/index.php?search=Shrek%20film'),
    (621, DA, 'Les Triplettes de Belleville', '2003-06-11', None, False, 2, False, 'Film presque sans dialogue de Sylvain Chomet, deux fois nommé aux Oscars.', 'u:https://fr.wikipedia.org/w/index.php?search=Les%20Triplettes%20de%20Belleville'),
    (622, DA, 'Le Monde de Nemo', '2003', None, False, 2, False, 'Film de Pixar dans les fonds marins.', 'u:https://fr.wikipedia.org/w/index.php?search=Le%20Monde%20de%20Nemo'),
    (623, DA, 'Persepolis (film)', '2007-06-27', None, False, 2, False, 'Film de Marjane Satrapi et Vincent Paronnaud, prix du jury à Cannes.', 'u:https://fr.wikipedia.org/w/index.php?search=Persepolis%20film'),
    (624, DA, 'Ratatouille', '2007-06-29', None, False, 2, False, 'Film de Pixar sur un rat cuisinier à Paris.', 'u:https://fr.wikipedia.org/w/index.php?search=Ratatouille%20film'),
    (625, DA, 'La Reine des neiges', '2013-11-27', None, False, 3, False, "Plus gros succès de l'animation à sa sortie.", 'u:https://fr.wikipedia.org/wiki/La_Reine_des_neiges_(film,_2013)'),
    (626, DA, 'Zootopie', '2016-03-04', None, False, 1, False, "Ville d'animaux de Disney, Oscar du meilleur film d'animation.", 'u:https://fr.wikipedia.org/wiki/Zootopie'),
    (627, DA, 'Encanto', '2021-11-24', None, False, 1, False, 'Famille colombienne aux pouvoirs magiques.', 'u:https://fr.wikipedia.org/wiki/Encanto_%3A_La_Fantastique_Famille_Madrigal'),
]

# Avions civils, avions militaires, bateaux de croisière (lots 15 à 17) : sources Wikipédia en français
from urllib.parse import quote as _q


def W(terme):
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + _q(terme)


AC, AM, BC = 'Avions civils', 'Avions militaires', 'Bateaux de croisière'
FICHES += [
    (1001, AC, "L'Éole de Clément Ader", '1890-10-09', None, False, 4, False, "À Armainvilliers, l'Éole décolle de quelques centimètres sur une cinquantaine de mètres. Ader invente aussi le mot « avion ».", W('Éole (avion)')),
    (1002, AC, 'Premier vol des frères Wright', '1903-12-17', None, False, 5, False, "À Kitty Hawk, le Flyer vole 12 secondes : premier vol motorisé et piloté d'un appareil plus lourd que l'air.", W('Wright Flyer')),
    (1003, AC, 'Le 14-bis de Santos-Dumont', '1906-11-12', None, False, 3, False, "À Bagatelle, Santos-Dumont parcourt 220 mètres devant témoins : premier record homologué en avion.", W('14-bis')),
    (1004, AC, 'Blériot traverse la Manche', '1909-07-25', None, False, 5, False, "Louis Blériot relie Calais à Douvres en 37 minutes sur son Blériot XI. L'Angleterre n'est plus une île.", W('Blériot XI')),
    (1005, AC, "Premier hydravion d'Henri Fabre", '1910-03-28', None, False, 2, False, "Sur l'étang de Berre, l'Hydravion d'Henri Fabre décolle de l'eau pour la première fois.", W('Henri Fabre')),
    (1006, AC, 'Première ligne aérienne régulière', '1914-01-01', None, False, 3, False, "Un hydravion Benoist relie Saint-Pétersbourg à Tampa, en Floride, avec un passager par vol.", W('St. Petersburg-Tampa Airboat Line')),
    (1007, AC, "Lignes Latécoère, futur Aéropostale", '1918-12-25', None, False, 3, False, "Premier vol Toulouse-Barcelone. La ligne ira jusqu'à Dakar puis l'Amérique du Sud, avec Mermoz et Saint-Exupéry.", W('Aéropostale (compagnie)')),
    (1008, AC, 'Farman Goliath', '1919', None, False, 2, False, "Un des premiers avions de ligne, qui assure dès 1919 des vols entre Paris et Londres.", W('Farman F.60 Goliath')),
    (1009, AC, 'Ford Trimotor', '1926-06-11', None, False, 2, False, "Avion de ligne américain tout en métal, surnommé « Tin Goose ». Il lance le transport aérien de passagers aux États-Unis.", W('Ford Trimotor')),
    (1010, AC, "Lindbergh traverse l'Atlantique", '1927-05-20', '1927-05-21', False, 5, False, "Seul à bord du Spirit of St. Louis, Charles Lindbergh relie New York à Paris sans escale en 33 heures et demie.", W('Spirit of St. Louis')),
    (1011, AC, 'Boeing 247', '1933-02-08', None, False, 2, False, "Premier avion de ligne moderne : monoplan tout métal, train rentrant, deux moteurs.", W('Boeing 247')),
    (1012, AC, "Création d'Air France", '1933-10-07', None, False, 3, False, "Cinq compagnies, dont l'Aéropostale, se réunissent pour former Air France.", W('Air France')),
    (1013, AC, 'Douglas DC-3', '1935-12-17', None, False, 5, False, "L'avion qui rend le transport aérien rentable. Plus de 16 000 exemplaires en comptant la version militaire Dakota.", W('Douglas DC-3')),
    (1014, AC, 'Boeing 314 Clipper', '1938-06-07', None, False, 2, False, "Grand hydravion de la Pan Am pour traverser l'Atlantique et le Pacifique avec couchettes et salle à manger.", W('Boeing 314 Clipper')),
    (1015, AC, 'Piper J-3 Cub', '1938', None, False, 2, False, "Petit avion jaune d'école et de tourisme, construit à près de 20 000 exemplaires.", W('Piper J-3 Cub')),
    (1016, AC, 'Boeing 307 Stratoliner', '1938-12-31', None, False, 2, False, "Premier avion de ligne à cabine pressurisée : il vole au-dessus des intempéries.", W('Boeing 307 Stratoliner')),
    (1017, AC, 'Lockheed Constellation', '1943-01-09', None, False, 3, False, "Reconnaissable à sa triple dérive, il assure les grandes lignes transatlantiques de l'après-guerre.", W('Lockheed Constellation')),
    (1018, AC, 'Vickers Viscount', '1948-07-16', None, False, 2, False, "Premier avion de ligne à turbopropulseurs mis en service, en 1953.", W('Vickers Viscount')),
    (1019, AC, 'De Havilland Comet', '1949-07-27', None, False, 4, False, "Premier avion de ligne à réaction, en service en 1952. Des accidents dus à la fatigue du métal le clouent au sol en 1954.", W('De Havilland Comet')),
    (1020, AC, 'Sud-Aviation Caravelle', '1955-05-27', None, False, 4, False, "Premier moyen-courrier à réaction français, construit à Toulouse, avec ses réacteurs à l'arrière. Air France l'exploite dès 1959.", W('Sud-Aviation Caravelle')),
    (1021, AC, 'Tupolev Tu-104', '1955-06-17', None, False, 1, False, "Avion de ligne à réaction soviétique, le deuxième au monde à entrer en service.", W('Tupolev Tu-104')),
    (1022, AC, 'Cessna 172', '1955-06-12', None, False, 2, False, "Avion d'aéroclub le plus construit de l'histoire, plus de 45 000 exemplaires.", W('Cessna 172')),
    (1023, AC, 'Boeing 707', '1957-12-20', None, False, 5, False, "Le long-courrier qui ouvre l'ère du jet pour tous. La Pan Am le met en service en 1958.", W('Boeing 707')),
    (1024, AC, 'Douglas DC-8', '1958-05-30', None, False, 2, False, "Le grand rival du Boeing 707 sur les lignes long-courriers.", W('Douglas DC-8')),
    (1025, AC, 'Boeing 727', '1963-02-09', None, False, 2, False, "Triréacteur moyen-courrier, longtemps l'avion de ligne le plus vendu.", W('Boeing 727')),
    (1026, AC, 'Learjet 23', '1963-10-07', None, False, 1, False, "Premier avion d'affaires à réaction vendu en grand nombre.", W('Learjet 23')),
    (1027, AC, 'Douglas DC-9', '1965-02-25', None, False, 1, False, "Biréacteur court-courrier, ancêtre des MD-80 et du Boeing 717.", W('Douglas DC-9')),
    (1028, AC, 'Boeing 737', '1967-04-09', None, False, 4, False, "Longtemps l'avion de ligne le plus produit de l'histoire, sans cesse modernisé. La famille A320 le dépasse en octobre 2025.", W('Boeing 737')),
    (1029, AC, 'Canadair CL-215', '1967-10-23', None, False, 2, False, "Bombardier d'eau qui écope dans les lacs et la mer. Avec son successeur, c'est le « Canadair » des feux de forêt.", W('Canadair CL-215')),
    (1030, AC, 'Tupolev Tu-144', '1968-12-31', None, False, 2, False, "Premier avion de ligne supersonique à voler, deux mois avant Concorde. Il s'écrase au salon du Bourget en 1973.", W('Tupolev Tu-144')),
    (1031, AC, 'Boeing 747', '1969-02-09', None, False, 5, False, "Le premier « jumbo jet », avec sa bosse. Il rend les longs voyages en avion accessibles au plus grand nombre.", W('Boeing 747')),
    (1032, AC, 'Concorde', '1969-03-02', '2003-10-24', False, 5, False, "Avion de ligne supersonique franco-britannique : Paris-New York en 3 h 30. En service de 1976 à 2003.", W('Concorde (avion)')),
    (1033, AC, 'Accident du Concorde à Gonesse', '2000-07-25', None, False, 3, False, "Un Concorde d'Air France s'écrase peu après le décollage de Roissy : 113 morts. Le début de la fin pour l'appareil.", W('Accident du Concorde à Gonesse')),
    (1034, AC, 'McDonnell Douglas DC-10', '1970-08-29', None, False, 1, False, "Triréacteur gros-porteur, concurrent du Lockheed TriStar.", W('McDonnell Douglas DC-10')),
    (1035, AC, "Naissance d'Airbus", '1970-12-18', None, False, 4, False, "France et Allemagne, rejointes ensuite par l'Espagne et le Royaume-Uni, créent le GIE Airbus Industrie.", W('Airbus')),
    (1036, AC, 'Airbus A300', '1972-10-28', None, False, 4, False, "Premier Airbus et premier gros-porteur biréacteur au monde. Il décolle de Toulouse et entre en service chez Air France en 1974.", W('Airbus A300')),
    (1037, AC, 'Boeing 767', '1981-09-26', None, False, 1, False, "Gros-porteur biréacteur qui ouvre la traversée de l'Atlantique à deux moteurs.", W('Boeing 767')),
    (1038, AC, 'ATR 42', '1984-08-16', None, False, 2, False, "Avion régional à hélices franco-italien. Avec l'ATR 72, il dessert les petites lignes du monde entier.", W('ATR 42')),
    (1039, AC, 'Airbus A320', '1987-02-22', None, False, 5, False, "Premier avion de ligne à commandes de vol numériques et mini-manche. En octobre 2025, sa famille devient l'avion de ligne le plus livré de l'histoire, devant le Boeing 737.", W('Airbus A320')),
    (1040, AC, 'Antonov An-225', '1988-12-21', '2022-02-27', False, 3, False, "Plus gros avion du monde, conçu pour porter la navette spatiale soviétique. Détruit près de Kiev pendant l'invasion russe.", W('Antonov An-225')),
    (1041, AC, 'Airbus A340', '1991-10-25', None, False, 1, False, "Quadriréacteur long-courrier d'Airbus, frère de l'A330.", W('Airbus A340')),
    (1042, AC, 'Boeing 777', '1994-06-12', None, False, 3, False, "Le plus grand biréacteur de son époque, premier avion de ligne entièrement conçu sur ordinateur.", W('Boeing 777')),
    (1043, AC, 'Airbus A380', '2005-04-27', None, False, 5, False, "Le plus grand avion de ligne du monde, à deux ponts complets. Premier vol commercial en 2007, production arrêtée en 2021.", W('Airbus A380')),
    (1044, AC, 'Boeing 787 Dreamliner', '2009-12-15', None, False, 3, False, "Premier avion de ligne construit surtout en matériaux composites.", W('Boeing 787')),
    (1045, AC, 'Airbus A350', '2013-06-14', None, False, 3, False, "Long-courrier d'Airbus en composites, en service depuis 2015.", W('Airbus A350')),
    (1046, AC, 'Airbus A220', '2013-09-16', None, False, 1, False, "Né Bombardier CSeries au Canada, il devient un Airbus en 2018.", W('Airbus A220')),
    (1047, AC, 'Tour du monde de Solar Impulse 2', '2015-03-09', '2016-07-26', False, 3, False, "Bertrand Piccard et André Borschberg font le tour de la Terre avec un avion qui ne vole qu'à l'énergie solaire.", W('Solar Impulse')),
    (1048, AC, 'Comac C919', '2017-05-05', None, False, 2, False, "Premier moyen-courrier chinois, conçu pour concurrencer l'A320 et le 737.", W('Comac C919')),
    (1049, AC, 'Embraer E170', '2002-02-19', None, False, 1, False, "Premier de la famille E-Jet, qui fait du Brésilien Embraer le troisième avionneur civil.", W('Embraer E-Jet')),
    (1050, AC, 'Livraison du dernier Boeing 747', '2023-01-31', None, False, 2, False, "Le 1 574e et dernier 747 est livré à Atlas Air : fin de 54 ans de production.", W('Boeing 747')),

    (1101, AM, 'Fokker Eindecker', '1915', None, False, 3, False, "Premier chasseur dont la mitrailleuse tire à travers l'hélice. Il domine le ciel pendant l'été 1915.", W('Fokker Eindecker')),
    (1102, AM, 'Breguet 14', '1916-11-21', None, False, 2, False, "Bombardier et avion de reconnaissance français en métal léger, construit à plus de 8 000 exemplaires.", W('Breguet 14')),
    (1103, AM, 'Sopwith Camel', '1916-12-22', None, False, 2, False, "Chasseur britannique très maniable, le plus victorieux des Alliés en 1918.", W('Sopwith Camel')),
    (1104, AM, 'SPAD S.XIII', '1917-04-04', None, False, 3, False, "Chasseur français de Guynemer et des as américains. Plus de 8 000 exemplaires.", W('SPAD S.XIII')),
    (1105, AM, 'Fokker Dr.I', '1917-07', None, False, 2, False, "Le triplan rouge du « Baron rouge », Manfred von Richthofen.", W('Fokker Dr.I')),
    (1106, AM, 'Gloster Meteor', '1943-03-05', None, False, 2, False, "Seul avion à réaction allié de la Seconde Guerre mondiale, en service à l'été 1944 contre les bombes volantes V1.", W('Gloster Meteor')),
    (1107, AM, 'Messerschmitt Bf 109', '1935-05-29', None, False, 4, False, "Chasseur allemand de la Seconde Guerre mondiale, construit à près de 34 000 exemplaires.", W('Messerschmitt Bf 109')),
    (1108, AM, 'Boeing B-17 Flying Fortress', '1935-07-28', None, False, 3, False, "La « forteresse volante », bombardier lourd américain des raids de jour sur l'Allemagne.", W('Boeing B-17 Flying Fortress')),
    (1109, AM, 'Junkers Ju 87 Stuka', '1935-09-17', None, False, 2, False, "Bombardier en piqué allemand, avec sa sirène qui terrorise les civils en 1939-1940.", W('Junkers Ju 87')),
    (1110, AM, 'Hawker Hurricane', '1935-11-06', None, False, 3, False, "Chasseur britannique qui abat le plus d'avions allemands pendant la bataille d'Angleterre.", W('Hawker Hurricane')),
    (1111, AM, 'Supermarine Spitfire', '1936-03-05', None, False, 5, False, "Le chasseur symbole de la bataille d'Angleterre, avec ses ailes elliptiques.", W('Supermarine Spitfire')),
    (1112, AM, 'Dewoitine D.520', '1938-10-02', None, False, 2, False, "Le meilleur chasseur français de 1940, arrivé trop tard et en trop petit nombre.", W('Dewoitine D.520')),
    (1113, AM, 'Lockheed P-38 Lightning', '1939-01-27', None, False, 2, False, "Chasseur américain à double fuselage. Saint-Exupéry disparaît à bord de sa version photo en 1944.", W('Lockheed P-38 Lightning')),
    (1114, AM, 'Mitsubishi A6M Zero', '1939-04-01', None, False, 3, False, "Chasseur embarqué japonais de l'attaque de Pearl Harbor, très léger et à grand rayon d'action.", W('Mitsubishi A6M Zero')),
    (1115, AM, 'North American P-51 Mustang', '1940-10-26', None, False, 4, False, "Chasseur américain d'escorte capable d'accompagner les bombardiers jusqu'à Berlin.", W('North American P-51 Mustang')),
    (1116, AM, 'Avro Lancaster', '1941-01-09', None, False, 3, False, "Bombardier lourd britannique des raids de nuit, et des bombes rebondissantes contre les barrages.", W('Avro Lancaster')),
    (1117, AM, 'Douglas C-47 Dakota', '1941-12-23', None, False, 3, False, "Version militaire du DC-3. Il largue les parachutistes du Débarquement en Normandie.", W('Douglas C-47 Skytrain')),
    (1118, AM, 'Messerschmitt Me 262', '1942-07-18', None, False, 4, False, "Premier avion de chasse à réaction mis en service, en 1944.", W('Messerschmitt Me 262')),
    (1119, AM, 'Boeing B-29 Superfortress', '1942-09-21', None, False, 4, False, "Bombardier pressurisé. L'Enola Gay et le Bockscar larguent les bombes atomiques sur Hiroshima et Nagasaki.", W('Boeing B-29 Superfortress')),
    (1120, AM, 'Bell X-1 passe le mur du son', '1947-10-14', None, False, 4, False, "Chuck Yeager dépasse pour la première fois la vitesse du son en vol horizontal.", W('Bell X-1')),
    (1121, AM, 'North American F-86 Sabre', '1947-10-01', None, False, 2, False, "Chasseur américain à ailes en flèche, adversaire du MiG-15 en Corée.", W('North American F-86 Sabre')),
    (1122, AM, 'Mikoyan-Gourevitch MiG-15', '1947-12-30', None, False, 3, False, "Chasseur à réaction soviétique qui surprend l'Occident pendant la guerre de Corée.", W('Mikoyan-Gourevitch MiG-15')),
    (1123, AM, 'Dassault Ouragan', '1949-02-28', None, False, 2, False, "Premier avion à réaction de Dassault et premier chasseur à réaction français construit en série.", W('Dassault Ouragan')),
    (1124, AM, 'Boeing B-52 Stratofortress', '1952-04-15', None, False, 4, False, "Bombardier stratégique à huit réacteurs, toujours en service plus de 70 ans après son premier vol.", W('Boeing B-52 Stratofortress')),
    (1125, AM, 'Lockheed C-130 Hercules', '1954-08-23', None, False, 3, False, "Avion de transport militaire le plus répandu, construit sans interruption depuis les années 1950.", W('Lockheed C-130 Hercules')),
    (1126, AM, 'Lockheed U-2', '1955-08-04', None, False, 2, False, "Avion espion à très haute altitude. L'un d'eux est abattu au-dessus de l'URSS en 1960.", W('Lockheed U-2')),
    (1127, AM, 'MiG-21', '1955-06-16', None, False, 3, False, "Chasseur soviétique supersonique le plus produit de l'histoire, utilisé par une soixantaine de pays.", W('Mikoyan-Gourevitch MiG-21')),
    (1128, AM, 'Dassault Mirage III', '1956-11-17', None, False, 4, False, "Chasseur à aile delta, premier avion de combat d'Europe de l'Ouest à dépasser Mach 2 en vol horizontal, en 1958. Célèbre après la guerre des Six Jours.", W('Dassault Mirage III')),
    (1129, AM, 'McDonnell F-4 Phantom II', '1958-05-27', None, False, 3, False, "Chasseur-bombardier américain de la guerre du Viêt Nam, construit à plus de 5 000 exemplaires.", W('McDonnell Douglas F-4 Phantom II')),
    (1130, AM, 'Dassault Mirage IV', '1959-06-17', '2005-06-23', False, 3, False, "Bombardier supersonique porteur de la bombe atomique française de 1964 à 1996, puis avion de reconnaissance.", W('Dassault Mirage IV')),
    (1131, AM, 'Transall C-160', '1963-02-25', None, False, 2, False, "Avion de transport franco-allemand, pilier des opérations françaises en Afrique pendant 60 ans.", W('Transall C-160')),
    (1132, AM, 'Lockheed SR-71 Blackbird', '1964-12-22', None, False, 4, False, "Avion espion le plus rapide jamais mis en service, à plus de Mach 3.", W('Lockheed SR-71 Blackbird')),
    (1133, AM, 'Hawker Siddeley Harrier', '1967-12-28', None, False, 3, False, "Premier avion de combat à décollage et atterrissage vertical mis en service.", W('Hawker Siddeley Harrier')),
    (1134, AM, 'Grumman F-14 Tomcat', '1970-12-21', None, False, 3, False, "Chasseur embarqué à géométrie variable de la marine américaine, rendu célèbre par le film Top Gun.", W('Grumman F-14 Tomcat')),
    (1135, AM, 'McDonnell Douglas F-15 Eagle', '1972-07-27', None, False, 3, False, "Chasseur de supériorité aérienne américain, invaincu en combat aérien.", W('McDonnell Douglas F-15 Eagle')),
    (1136, AM, 'Alpha Jet', '1973-10-26', None, False, 2, False, "Avion d'entraînement franco-allemand, monture de la Patrouille de France depuis 1981.", W('Alpha Jet')),
    (1137, AM, 'General Dynamics F-16', '1974-01-20', None, False, 4, False, "Chasseur léger américain le plus répandu au monde, avec plus de 4 600 exemplaires.", W('General Dynamics F-16 Fighting Falcon')),
    (1138, AM, 'Panavia Tornado', '1974-08-14', None, False, 2, False, "Avion d'attaque à géométrie variable construit par le Royaume-Uni, l'Allemagne et l'Italie.", W('Panavia Tornado')),
    (1139, AM, 'Dassault Super-Étendard', '1974-10-28', '2016-07-12', False, 2, False, "Avion embarqué de la marine française. Avec son missile Exocet, il marque la guerre des Malouines.", W('Dassault Super-Étendard')),
    (1140, AM, 'Soukhoï Su-27', '1977-05-20', None, False, 3, False, "Chasseur soviétique, connu pour la figure du « cobra » montrée au Bourget en 1989.", W('Soukhoï Su-27')),
    (1141, AM, 'Dassault Mirage 2000', '1978-03-10', None, False, 4, False, "Chasseur delta à commandes de vol électriques, épine dorsale de l'armée de l'Air dans les années 1980-2000.", W('Dassault Mirage 2000')),
    (1142, AM, 'Lockheed F-117 Nighthawk', '1981-06-18', None, False, 3, False, "Premier avion furtif opérationnel, resté secret jusqu'en 1988.", W('Lockheed F-117 Nighthawk')),
    (1143, AM, 'Dassault Rafale', '1986-07-04', None, False, 5, False, "Premier vol du démonstrateur à Istres. Le Rafale de série vole en 1991 et entre en service en 2001.", W('Dassault Rafale')),
    (1144, AM, 'Northrop B-2 Spirit', '1989-07-17', None, False, 3, False, "Bombardier furtif en aile volante, l'avion militaire le plus cher jamais construit.", W('Northrop B-2 Spirit')),
    (1145, AM, 'Eurofighter Typhoon', '1994-03-27', None, False, 2, False, "Chasseur construit par le Royaume-Uni, l'Allemagne, l'Italie et l'Espagne après le départ de la France.", W('Eurofighter Typhoon')),
    (1146, AM, 'Lockheed Martin F-22 Raptor', '1997-09-07', None, False, 3, False, "Premier chasseur furtif de supériorité aérienne, capable de voler en supersonique sans postcombustion.", W('Lockheed Martin F-22 Raptor')),
    (1147, AM, 'Lockheed Martin F-35', '2006-12-15', None, False, 4, False, "Chasseur furtif multirôle, le programme d'armement le plus coûteux de l'histoire.", W('Lockheed Martin F-35 Lightning II')),
    (1148, AM, 'Airbus A400M Atlas', '2009-12-11', None, False, 2, False, "Avion de transport militaire européen, successeur du Transall.", W('Airbus A400M Atlas')),
    (1149, AM, 'Chengdu J-20', '2011-01-11', None, False, 2, False, "Premier chasseur furtif chinois, en service depuis 2017.", W('Chengdu J-20')),
    (1150, AM, 'Northrop B-21 Raider', '2023-11-10', None, False, 2, False, "Nouveau bombardier furtif américain, successeur du B-2.", W('Northrop Grumman B-21 Raider')),

    (1201, BC, 'Britannia, premier paquebot de la Cunard', '1840-07-04', None, False, 2, False, "Premier service régulier à vapeur entre Liverpool et l'Amérique du Nord. Le début des grandes compagnies de paquebots.", W('RMS Britannia (1840)')),
    (1202, BC, 'Express côtier norvégien Hurtigruten', '1893-07-02', None, False, 2, False, "Ligne de bateaux le long des côtes norvégiennes, devenue l'une des croisières les plus connues au monde.", W('Hurtigruten')),
    (1203, BC, 'Prinzessin Victoria Luise, premier navire de croisière', '1900-06-29', '1906-12-16', False, 5, False, "Premier navire construit uniquement pour la croisière, pour 200 passagers de première classe. Il s'échoue en Jamaïque en 1906.", W('Prinzessin Victoria Luise')),
    (1204, BC, 'Lusitania', '1907-09-07', '1915-05-07', False, 4, False, "Paquebot de la Cunard torpillé par un sous-marin allemand : près de 1 200 morts, dont des Américains.", W('RMS Lusitania')),
    (1205, BC, 'Mauretania', '1907-11-16', None, False, 2, False, "Frère du Lusitania, il garde le Ruban bleu de la traversée la plus rapide pendant vingt ans.", W('RMS Mauretania (1906)')),
    (1206, BC, 'Olympic', '1911-06-14', None, False, 2, False, "Frère aîné du Titanic, il navigue 24 ans et prend le surnom de « Old Reliable ».", W('RMS Olympic')),
    (1207, BC, 'Naufrage du Titanic', '1912-04-15', None, False, 5, False, "Le plus grand paquebot du monde heurte un iceberg lors de son voyage inaugural : environ 1 500 morts.", W('Titanic')),
    (1208, BC, 'Paquebot France (1912)', '1912-04-20', None, False, 1, False, "Surnommé le « Versailles de l'Atlantique », premier grand paquebot français à quatre cheminées.", W('France (paquebot de 1912)')),
    (1209, BC, 'Île-de-France', '1927-06-22', None, False, 2, False, "Paquebot Art déco de la Transat. Il porte secours aux naufragés de l'Andrea Doria en 1956.", W('Île-de-France (paquebot)')),
    (1210, BC, 'Normandie', '1935-05-29', '1942-02-09', False, 5, False, "Chef-d'œuvre Art déco de Saint-Nazaire, Ruban bleu dès son premier voyage. Il brûle à New York en 1942.", W('Normandie (paquebot)')),
    (1211, BC, 'Queen Mary', '1936-05-27', '1967-12-09', False, 4, False, "Paquebot de la Cunard, rival du Normandie. Il est aujourd'hui hôtel et musée à Long Beach, en Californie.", W('RMS Queen Mary')),
    (1212, BC, 'Queen Elizabeth', '1940-03-03', '1972-01-09', False, 2, False, "Longtemps le plus grand paquebot du monde, d'abord transport de troupes pendant la guerre. Il brûle à Hong Kong.", W('RMS Queen Elizabeth')),
    (1213, BC, 'SS United States', '1952-07-03', '2026-11-11', False, 3, False, "Paquebot américain qui gagne le Ruban bleu dès son premier voyage. Son record de vitesse tient toujours. Coulé au large de la Floride en 2026 pour devenir un récif artificiel.", W('SS United States')),
    (1214, BC, "Naufrage de l'Andrea Doria", '1956-07-25', None, False, 3, False, "Le paquebot italien est éperonné par le Stockholm dans le brouillard au large de New York : 46 morts.", W('Andrea Doria (paquebot)')),
    (1215, BC, 'Paquebot France (1962)', '1962-02-03', '1974-10-25', False, 5, False, "Le plus long paquebot du monde à son lancement, construit à Saint-Nazaire. Il devient le Norway en 1980.", W('France (paquebot de 1962)')),
    (1216, BC, 'Naissance de Princess Cruises', '1965', None, False, 2, False, "Compagnie de croisières de la côte Ouest américaine. Son Pacific Princess devient le bateau de La croisière s'amuse.", W('Princess Cruises')),
    (1217, BC, 'Norwegian Caribbean Line', '1966', None, False, 2, False, "Premières croisières régulières d'une semaine au départ de Miami : la croisière moderne aux Caraïbes commence.", W('Norwegian Cruise Line')),
    (1218, BC, 'Queen Elizabeth 2', '1969-05-02', '2008-11-27', False, 4, False, "Paquebot de la Cunard qui alterne traversées et croisières pendant près de 40 ans. Il est hôtel à Dubaï.", W('Queen Elizabeth 2')),
    (1219, BC, 'Song of Norway, premier navire de Royal Caribbean', '1970-11-07', None, False, 3, False, "Un des premiers grands navires construits pour la croisière aux Caraïbes plutôt que pour la traversée.", W('Royal Caribbean International')),
    (1220, BC, 'Mardi Gras, premier navire de Carnival', '1972-03-11', None, False, 3, False, "Ancien paquebot transformé, il s'échoue devant Miami lors de sa première croisière. Carnival devient la plus grande compagnie du monde.", W('Carnival Cruise Line')),
    (1221, BC, "La croisière s'amuse", '1977-09-24', '1986-05-24', False, 3, False, "Série télévisée tournée sur le Pacific Princess. Elle fait découvrir la croisière au grand public.", W("La croisière s'amuse")),
    (1222, BC, 'Le France devient le Norway', '1980-05', None, False, 2, False, "Racheté par la Norwegian Caribbean Line, le France devient le plus grand navire de croisière du monde.", W('France (paquebot de 1962)')),
    (1223, BC, 'Royal Princess', '1984-11', None, False, 1, False, "Premier navire où toutes les cabines donnent sur la mer. Baptisé par la princesse Diana.", W('Royal Princess (1984)')),
    (1224, BC, "Détournement de l'Achille Lauro", '1985-10-07', None, False, 3, False, "Des membres du Front de libération de la Palestine détournent le navire de croisière italien et tuent un passager américain.", W('Achille Lauro')),
    (1225, BC, 'Wind Star, croisière à voiles', '1986-12', None, False, 1, False, "Premier navire de croisière à voiles moderne, aux voiles commandées par ordinateur.", W('Windstar Cruises')),
    (1226, BC, 'Sovereign of the Seas, premier « méga-navire »', '1988-01', None, False, 3, False, "Avec plus de 2 000 passagers, il double la taille des navires de croisière d'alors.", W('Sovereign of the Seas')),
    (1227, BC, 'Naissance de Ponant', '1988', None, False, 2, False, "Compagnie française de croisières sur de petits navires, des voiliers puis des navires d'expédition polaire.", W('Compagnie du Ponant')),
    (1228, BC, 'Club Med 2', '1992', None, False, 1, False, "Grand voilier de croisière à cinq mâts, construit au Havre.", W('Club Med 2')),
    (1229, BC, 'Carnival Destiny', '1996-11', None, False, 2, False, "Premier navire de croisière à dépasser les 100 000 tonneaux.", W('Carnival Destiny')),
    (1230, BC, 'Disney Magic', '1998-07-30', None, False, 2, False, "Premier navire de croisière de Disney, pensé pour les familles.", W('Disney Magic')),
    (1231, BC, 'Voyager of the Seas', '1999-11-21', None, False, 2, False, "Le plus grand navire du monde à son lancement, avec une patinoire et un mur d'escalade.", W('Voyager of the Seas')),
    (1232, BC, 'Queen Mary 2', '2004-01-12', None, False, 5, False, "Le seul vrai paquebot encore en service, construit à Saint-Nazaire. Il relie Southampton à New York.", W('Queen Mary 2')),
    (1233, BC, 'Freedom of the Seas', '2006-06', None, False, 1, False, "Plus grand navire de croisière du monde à son lancement, avec un simulateur de surf.", W('Freedom of the Seas')),
    (1234, BC, 'Oasis of the Seas', '2009-12-01', None, False, 4, False, "Il dépasse les 225 000 tonneaux et accueille un parc arboré en plein air au milieu du navire.", W('Oasis of the Seas')),
    (1235, BC, 'Allure of the Seas', '2010-12', None, False, 1, False, "Frère jumeau de l'Oasis, quelques centimètres plus long.", W('Allure of the Seas')),
    (1236, BC, 'Naufrage du Costa Concordia', '2012-01-13', None, False, 4, False, "Le navire heurte un rocher devant l'île du Giglio en Toscane et chavire : 32 morts. Le commandant est condamné.", W('Naufrage du Costa Concordia')),
    (1237, BC, 'Harmony of the Seas', '2016-05', None, False, 2, False, "Construit à Saint-Nazaire, il devient le plus grand navire de croisière du monde.", W('Harmony of the Seas')),
    (1238, BC, 'Symphony of the Seas', '2018', None, False, 2, False, "Quatrième de la classe Oasis, sorti des Chantiers de l'Atlantique.", W('Symphony of the Seas')),
    (1239, BC, 'AIDAnova, premier navire au gaz naturel', '2018-12-12', None, False, 3, False, "Premier navire de croisière qui peut naviguer uniquement au gaz naturel liquéfié, moins polluant que le fioul.", W('AIDAnova')),
    (1240, BC, 'Diamond Princess en quarantaine', '2020-02-03', '2020-03-01', False, 3, False, "Bloqué à Yokohama à cause du Covid-19, le navire compte plus de 700 passagers malades.", W('Diamond Princess')),
    (1241, BC, 'Arrêt mondial des croisières', '2020-03-13', '2021-06', False, 3, False, "Avec la pandémie de Covid-19, presque toutes les compagnies arrêtent leurs navires pendant plus d'un an.", W('Pandémie de Covid-19')),
    (1242, BC, 'Le Commandant Charcot', '2021-07-29', None, False, 3, False, "Navire de croisière brise-glace de Ponant, hybride au gaz naturel. Il atteint le pôle Nord géographique en septembre 2021.", W('Le Commandant Charcot')),
    (1243, BC, 'Wonder of the Seas', '2022-03', None, False, 2, False, "Cinquième de la classe Oasis, construit à Saint-Nazaire.", W('Wonder of the Seas')),
    (1244, BC, 'MSC World Europa', '2022-10-24', None, False, 2, False, "Livré à Saint-Nazaire, premier navire de MSC au gaz naturel, avec une pile à combustible d'essai.", W('MSC World Europa')),
    (1245, BC, 'Icon of the Seas', '2024-01-27', None, False, 4, False, "Plus grand navire de croisière du monde à sa sortie, près de 250 000 tonneaux et 5 600 passagers. Construit en Finlande. Dépassé de peu en 2026 par son jumeau Legend of the Seas.", W('Icon of the Seas')),
    (1246, BC, 'Queen Anne', '2024-05-03', None, False, 1, False, "Premier nouveau navire de la Cunard depuis 2010.", W('Queen Anne (navire)')),
    (1247, BC, 'Utopia of the Seas', '2024-07', None, False, 1, False, "Sixième de la classe Oasis, premier de la classe à rouler au gaz naturel.", W('Utopia of the Seas')),
    (1248, BC, 'Celebrity Edge', '2018-12', None, False, 1, False, "Navire de croisière construit à Saint-Nazaire, avec une plateforme suspendue qui monte et descend le long de la coque.", W('Celebrity Edge')),
    (1249, BC, 'Carnival Mardi Gras (2021)', '2021-07-31', None, False, 1, False, "Premier navire de croisière avec des montagnes russes à bord.", W('Mardi Gras (navire de 2020)')),
    (1250, BC, 'Disney Wish', '2022-07-14', None, False, 1, False, "Premier navire de Disney au gaz naturel.", W('Disney Wish')),
]

# Grands journaux, assassinats politiques, dérives sectaires (lots 15 à 17)
from lot_15_17 import LOT_GJ, LOT_AP, LOT_DS, NOUVELLES_FAMILLES  # noqa: E402
FICHES += LOT_GJ + LOT_AP + LOT_DS

# Dessins animés japonais, dessinateurs, bandes dessinées (lots 18 à 20)
from lot_18_20 import LOT_DJ, LOT_DE, LOT_BD, NOUVELLES_FAMILLES_2  # noqa: E402
FICHES += LOT_DJ + LOT_DE + LOT_BD

# Grandes entreprises (lot 21)
from lot_21 import LOT_GE, NOUVELLES_FAMILLES_3  # noqa: E402
FICHES += LOT_GE

# Grandes crises économiques (lot 22)
from lot_22 import LOT_GC, NOUVELLES_FAMILLES_4  # noqa: E402
FICHES += LOT_GC

# Grandes épidémies et crises politiques (lots 23 et 24)
from lot_23_24 import LOT_EP, LOT_CP, NOUVELLES_FAMILLES_5  # noqa: E402
FICHES += LOT_EP + LOT_CP

# Inventions et inventeurs (lot 25, numéros 4001 et suivants)
from lot_inventions import LOT_IN, NOUVELLES_FAMILLES_IN  # noqa: E402
FICHES += LOT_IN

# Meubles iconiques (lot 26, numéros 4101 et suivants)
from lot_meubles import LOT_MB, NOUVELLES_FAMILLES_MB  # noqa: E402
FICHES += LOT_MB

# Objets design (lot 27, numéros 4201 et suivants)
from lot_objets import LOT_OD, NOUVELLES_FAMILLES_OD  # noqa: E402
FICHES += LOT_OD

# Histoire de l'informatique (lot 28, numéros 4301 et suivants)
from lot_informatique import LOT_IF, NOUVELLES_FAMILLES_IF  # noqa: E402
FICHES += LOT_IF

# Belles voitures, deuxième lot (lot 29, numéros 4401 et suivants)
from lot_voitures2 import LOT_BV2  # noqa: E402
FICHES += LOT_BV2

# Ingénieurs (lot 30, numéros 4501 et suivants)
from lot_ingenieurs import LOT_IG  # noqa: E402
FICHES += LOT_IG

# Physiciens (lot 31, numéros 4601 et suivants)
from lot_physiciens import LOT_PH  # noqa: E402
FICHES += LOT_PH

# Grandes religions (lot 32, numéros 4701 et suivants)
from lot_religions import LOT_GR, NOUVELLES_FAMILLES_GR  # noqa: E402
FICHES += LOT_GR

# Montres célèbres (lot 33, numéros 4801 et suivants)
from lot_montres import LOT_MC, NOUVELLES_FAMILLES_MC  # noqa: E402
FICHES += LOT_MC

# James Bond (lot 34, numéros 4901 et suivants)
from lot_bond import LOT_JB, NOUVELLES_FAMILLES_JB  # noqa: E402
FICHES += LOT_JB

# Films français et américains (lots 35 et 36, numéros 5001 et 5101)
from lot_films import LOT_FF, LOT_FA, NOUVELLES_FAMILLES_FI  # noqa: E402
FICHES += LOT_FF + LOT_FA

# Savantes et savants, complément (lot 37, numéros 5201 et suivants)
from lot_savants2 import LOT_SV2  # noqa: E402
FICHES += LOT_SV2

# Courants de mode (lot 38, numéros 5301 et suivants)
from lot_courants_mode import LOT_CM, NOUVELLES_FAMILLES_CM  # noqa: E402
FICHES += LOT_CM
from lot_courants_mode2 import LOT_CM2  # noqa: E402
FICHES += LOT_CM2

# Courants de peinture (lot 39, numéros 5401 et suivants)
from lot_courants_peinture import LOT_CPE, NOUVELLES_FAMILLES_CPE  # noqa: E402
FICHES += LOT_CPE

# Courants d'architecture (lot 40, numéros 5501 et suivants)
from lot_courants_archi import LOT_CAR, NOUVELLES_FAMILLES_CAR  # noqa: E402
FICHES += LOT_CAR

# Photographes (lot 41, numéros 5601 et suivants)
from lot_photographes import LOT_PHO, NOUVELLES_FAMILLES_PHO  # noqa: E402
FICHES += LOT_PHO

# Explorateurs (lot 42, numéros 5701 et suivants)
from lot_explorateurs import LOT_EXP, NOUVELLES_FAMILLES_EXP  # noqa: E402
FICHES += LOT_EXP
from lot_explorateurs2 import LOT_EXP2  # noqa: E402
FICHES += LOT_EXP2

# Aventuriers (lot 43, numéros 5801 et suivants)
from lot_aventuriers import LOT_AVE, NOUVELLES_FAMILLES_AVE  # noqa: E402
FICHES += LOT_AVE

# Procès célèbres (lot 44, numéros 5901 et suivants)
from lot_proces import LOT_PRO, NOUVELLES_FAMILLES_PRO  # noqa: E402
FICHES += LOT_PRO

# Football, cyclisme, tennis (lot 45, numéros 8001, 8101, 8201)
from lot_sports import LOT_FOO, LOT_CYC, LOT_TEN, NOUVELLES_FAMILLES_SPO  # noqa: E402
FICHES += LOT_FOO + LOT_CYC + LOT_TEN

# Sports mécaniques et grands stades (lot 46, numéros 8301 et 8401)
from lot_mecaniques_stades import LOT_SME, LOT_STA, NOUVELLES_FAMILLES_SMS  # noqa: E402
FICHES += LOT_SME + LOT_STA

# Écrivains (lot 47, numéros 8501 et suivants)
from lot_ecrivains import LOT_ECR, NOUVELLES_FAMILLES_ECR  # noqa: E402
FICHES += LOT_ECR

# Philosophes (lot 48, numéros 8601 et suivants)
from lot_philosophes import LOT_PHI, NOUVELLES_FAMILLES_PHI  # noqa: E402
FICHES += LOT_PHI

# Conquête spatiale (lot 49, numéros 8701 et suivants)
from lot_espace import LOT_ESP, NOUVELLES_FAMILLES_ESP  # noqa: E402
FICHES += LOT_ESP

# Droits et libertés (lot 50, numéros 8801 et suivants)
from lot_droits import LOT_DRL, NOUVELLES_FAMILLES_DRL  # noqa: E402
FICHES += LOT_DRL

# Catastrophes naturelles (lot 51, numéros 8901 et suivants)
from lot_catastrophes import LOT_CAN, NOUVELLES_FAMILLES_CAN  # noqa: E402
FICHES += LOT_CAN

# Arts du monde et révolutions (lots 52 et 53, numéros 9601 et 9801)
from lot_monde_revolutions import LOT_AMO, LOT_REV, NOUVELLES_FAMILLES_TRO  # noqa: E402
FICHES += LOT_AMO + LOT_REV

# Grands empires et courants musicaux (lots 54 et 55, numéros 10001 et 10101)
from lot_empires_musique import LOT_EMP, LOT_CMU, NOUVELLES_FAMILLES_EMU  # noqa: E402
FICHES += LOT_EMP + LOT_CMU

# Grands traités et fondation des villes (lots 56 et 57, numéros 10201 et 10301)
from lot_traites_villes import LOT_TRA, LOT_VIL, NOUVELLES_FAMILLES_TVI  # noqa: E402
FICHES += LOT_TRA + LOT_VIL

# Grandes femmes (lot 58, numéros 10401 et suivants)
from lot_femmes import LOT_GFE, NOUVELLES_FAMILLES_GFE  # noqa: E402
FICHES += LOT_GFE

# Chefs-d'œuvre, musées, opéras et ballets (lots 59 à 61, numéros 10501, 10601, 10701)
from lot_oeuvres_musees import LOT_CHE, LOT_MUS, LOT_OPB, NOUVELLES_FAMILLES_COB  # noqa: E402
FICHES += LOT_CHE + LOT_MUS + LOT_OPB

# Chansons, séries, mythes (lots 62 à 64, numéros 10801, 10901, 11001)
from lot_chansons_series_mythes import LOT_CHA, LOT_SER, LOT_MYT, NOUVELLES_FAMILLES_CSM  # noqa: E402
FICHES += LOT_CHA + LOT_SER + LOT_MYT

# Littérature jeunesse et grands livres (lots 65 et 66, numéros 11101 et 11201)
from lot_livres import LOT_JEU, LOT_LIV, NOUVELLES_FAMILLES_LJL  # noqa: E402
FICHES += LOT_JEU + LOT_LIV

# Afrique, Asie, Amérique latine (lots 67 à 69, numéros 11301, 11401, 11501)
from lot_monde import LOT_AFR, LOT_ASI, LOT_ALA, NOUVELLES_FAMILLES_MON  # noqa: E402
FICHES += LOT_AFR + LOT_ASI + LOT_ALA

# France, Moyen-Orient, Océanie, Europe du Nord et de l'Est (lots 70 à 73)
from lot_regions import LOT_HFR, LOT_MOR, LOT_OCE, LOT_ENE, NOUVELLES_FAMILLES_REG  # noqa: E402
FICHES += LOT_HFR + LOT_MOR + LOT_OCE + LOT_ENE
from lot_sculpture_theatre import LOT_SCU, LOT_THE, LOT_RUG, NOUVELLES_FAMILLES_STR  # noqa: E402
FICHES += LOT_SCU + LOT_THE + LOT_RUG
from lot_discours_danse import LOT_DIS, LOT_BAS, LOT_DAN, NOUVELLES_FAMILLES_DBD  # noqa: E402
FICHES += LOT_DIS + LOT_BAS + LOT_DAN
from lot_poetes_pirates import LOT_POE, LOT_RES, LOT_PIR, NOUVELLES_FAMILLES_PRP  # noqa: E402
FICHES += LOT_POE + LOT_RES + LOT_PIR
from lot_mouvements_musicals import LOT_MSO, LOT_CMU, LOT_ATH, NOUVELLES_FAMILLES_MCA  # noqa: E402
FICHES += LOT_MSO + LOT_CMU + LOT_ATH
from lot_jardins_prix import LOT_JAR, LOT_PRX, LOT_NAU, NOUVELLES_FAMILLES_JPN  # noqa: E402
FICHES += LOT_JAR + LOT_PRX + LOT_NAU
from lot_cirque_festivals import LOT_CIR, LOT_HUM, LOT_FES, NOUVELLES_FAMILLES_CHF  # noqa: E402
FICHES += LOT_CIR + LOT_HUM + LOT_FES
from lot_espions_migrations import LOT_ESP, LOT_MIG, NOUVELLES_FAMILLES_EMI  # noqa: E402
FICHES += LOT_ESP + LOT_MIG
from lot_expositions_chateaux import LOT_EXA, LOT_CHA, NOUVELLES_FAMILLES_EXC  # noqa: E402
FICHES += LOT_EXA + LOT_CHA
from lot_cineastes_chefs import LOT_CIN, LOT_CHE, NOUVELLES_FAMILLES_CCG  # noqa: E402
FICHES += LOT_CIN + LOT_CHE
from lot_acteurs_legendes import LOT_ACT, LOT_LEG, NOUVELLES_FAMILLES_ALM  # noqa: E402
FICHES += LOT_ACT + LOT_LEG
from lot_papes_sommets import LOT_PAP, LOT_SOM, LOT_ORC, NOUVELLES_FAMILLES_PSO  # noqa: E402
FICHES += LOT_PAP + LOT_SOM + LOT_ORC
from lot_ecrivains3_favorites import LOT_EC3, LOT_FAV, NOUVELLES_FAMILLES_EFS  # noqa: E402
FICHES += LOT_EC3 + LOT_FAV
from lot_peintres_compositeurs2 import LOT_PE2, LOT_CO2, NOUVELLES_FAMILLES_PC2  # noqa: E402
FICHES += LOT_PE2 + LOT_CO2
from lot_chanteurs2 import LOT_CH2, NOUVELLES_FAMILLES_CH2  # noqa: E402
FICHES += LOT_CH2
from lot_sportifs2 import LOT_SP2, NOUVELLES_FAMILLES_SP2  # noqa: E402
FICHES += LOT_SP2
from lot_politiques2 import LOT_PO2, NOUVELLES_FAMILLES_PO2  # noqa: E402
FICHES += LOT_PO2
from lot_religions2 import LOT_RE2, NOUVELLES_FAMILLES_RE2  # noqa: E402
FICHES += LOT_RE2
from lot_religions3 import LOT_RE3, NOUVELLES_FAMILLES_RE3  # noqa: E402
FICHES += LOT_RE3
from lot_oceanie_europe import LOT_OCE, NOUVELLES_FAMILLES_OCE  # noqa: E402
FICHES += LOT_OCE
from lot_legendes_sports2 import LOT_LMB, NOUVELLES_FAMILLES_LMB  # noqa: E402
FICHES += LOT_LMB
from lot_sports3 import LOT_SP3B, NOUVELLES_FAMILLES_SP3B  # noqa: E402
FICHES += LOT_SP3B
from lot_moyen_orient_sommets import LOT_MOS, NOUVELLES_FAMILLES_MOS  # noqa: E402
FICHES += LOT_MOS
# Bâtisseurs des monuments (numéros 16001 et suivants)
from lot_batisseurs import LOT_BAT  # noqa: E402
FICHES += LOT_BAT
from lot_complements import LOT_CPL  # noqa: E402
FICHES += LOT_CPL
from lot_photographes2 import LOT_PG2  # noqa: E402
FICHES += LOT_PG2

# Rubrique -> famille de l'application
# Guerres et grands événements de guerre (numéros 3001 et suivants)
from lot_guerres import LOT_GU, LOT_EV, NOUVELLES_FAMILLES_GU  # noqa: E402
FICHES += LOT_GU + LOT_EV

# Présidents français et américains (numéros 6001 et suivants)
from lot_presidents import LOT_PR, NOUVELLES_FAMILLES_PR  # noqa: E402
FICHES += LOT_PR

# Savantes et savants (numéros 7001 et suivants)
from lot_savants import LOT_SA, NOUVELLES_FAMILLES_SA  # noqa: E402
FICHES += LOT_SA

# Stylistes (numéros 7101 et suivants)
from lot_stylistes import LOT_ST, NOUVELLES_FAMILLES_ST  # noqa: E402
FICHES += LOT_ST

# Premiers ministres de la Ve République et grandes figures politiques (numéros 6201 et suivants)
from lot_politiques import LOT_PM, LOT_GF, NOUVELLES_FAMILLES_PO  # noqa: E402
FICHES += LOT_PM + LOT_GF

# Rois, reines et empereurs (numéros 6401 et suivants)
from lot_rois import LOT_RE, NOUVELLES_FAMILLES_RE  # noqa: E402
FICHES += LOT_RE

# Écrivains et philosophes, compléments (numéros 9101 et 9201)
from lot_ecrivains_philosophes2 import LOT_EC2, LOT_PH2  # noqa: E402
FICHES += LOT_EC2 + LOT_PH2

# Mathématiques (numéros 9301 et suivants)
from lot_mathematiques import LOT_MA, NOUVELLES_FAMILLES_MA  # noqa: E402
FICHES += LOT_MA

# Astronomie (numéros 9401 et suivants)
from lot_astronomie import LOT_AS, NOUVELLES_FAMILLES_AS  # noqa: E402
FICHES += LOT_AS

# Chimie (numéros 9501 et suivants)
from lot_chimie import LOT_CH, NOUVELLES_FAMILLES_CH  # noqa: E402
FICHES += LOT_CH

# Biologie et évolution (numéros 9701 et suivants)
from lot_biologie import LOT_BI, NOUVELLES_FAMILLES_BI  # noqa: E402
FICHES += LOT_BI

# Médecine (numéros 9901 et suivants)
from lot_medecine import LOT_ME, NOUVELLES_FAMILLES_ME  # noqa: E402
FICHES += LOT_ME

# Sciences de la Terre (numéros 19001 et suivants)
from lot_terre import LOT_TE, NOUVELLES_FAMILLES_TE  # noqa: E402
FICHES += LOT_TE

# Mesure du temps (numéros 19101 et suivants)
from lot_temps import LOT_MT, NOUVELLES_FAMILLES_MT  # noqa: E402
FICHES += LOT_MT

# Chemin de fer (numéros 19201 et suivants)
from lot_rail import LOT_CF, NOUVELLES_FAMILLES_CF  # noqa: E402
FICHES += LOT_CF

# Aviation (numéros 19301 et suivants)
from lot_aviation import LOT_AV, NOUVELLES_FAMILLES_AV  # noqa: E402
FICHES += LOT_AV

# Énergie (numéros 19401 et suivants)
from lot_energie import LOT_EN, NOUVELLES_FAMILLES_EN  # noqa: E402
FICHES += LOT_EN

# Télécommunications (numéros 19501 et suivants)
from lot_telecoms import LOT_TC, NOUVELLES_FAMILLES_TC  # noqa: E402
FICHES += LOT_TC

# Agriculture (numéros 19601 et suivants)
from lot_agriculture import LOT_AG, NOUVELLES_FAMILLES_AG  # noqa: E402
FICHES += LOT_AG

# Métaux et matériaux (numéros 19701 et suivants)
from lot_materiaux import LOT_MM, NOUVELLES_FAMILLES_MM  # noqa: E402
FICHES += LOT_MM

# Monnaie et économie (numéros 19801 et suivants)
from lot_monnaie import LOT_MO, NOUVELLES_FAMILLES_MO  # noqa: E402
FICHES += LOT_MO

# Physique (numéros 19901 et suivants)
from lot_physique import LOT_PY, NOUVELLES_FAMILLES_PY  # noqa: E402
FICHES += LOT_PY

# Alimentation, première rubrique de la famille Vie quotidienne (numéros 20001 et suivants)
from lot_alimentation import LOT_AL, NOUVELLES_FAMILLES_AL  # noqa: E402
FICHES += LOT_AL

# Logement (numéros 20101 et suivants)
from lot_logement import LOT_LO, NOUVELLES_FAMILLES_LO  # noqa: E402
FICHES += LOT_LO

# Hygiène (numéros 20201 et suivants)
from lot_hygiene import LOT_HY, NOUVELLES_FAMILLES_HY  # noqa: E402
FICHES += LOT_HY

# Fêtes et traditions (numéros 20301 et suivants)
from lot_fetes import LOT_FE, NOUVELLES_FAMILLES_FE  # noqa: E402
FICHES += LOT_FE

# Jeux et jouets (numéros 20401 et suivants)
from lot_jeux import LOT_JE, NOUVELLES_FAMILLES_JE  # noqa: E402
FICHES += LOT_JE

# École et enfance (numéros 20501 et suivants)
from lot_ecole import LOT_EE, NOUVELLES_FAMILLES_EE  # noqa: E402
FICHES += LOT_EE

# Travail (numéros 20601 et suivants)
from lot_travail import LOT_TR, NOUVELLES_FAMILLES_TR  # noqa: E402
FICHES += LOT_TR

# Objets du quotidien (numéros 20701 et suivants)
from lot_objets_quotidien import LOT_OQ, NOUVELLES_FAMILLES_OQ  # noqa: E402
FICHES += LOT_OQ

# Animaux domestiques (numéros 20801 et suivants)
from lot_animaux import LOT_AD, NOUVELLES_FAMILLES_AD  # noqa: E402
FICHES += LOT_AD

# Courants de mode, troisième lot (numéros 20901 et suivants)
from lot_mode3 import LOT_CM3  # noqa: E402
FICHES += LOT_CM3
from lot_inventions2 import LOT_IN2  # noqa: E402
FICHES += LOT_IN2
from lot_auto_avia_expo import LOT_AAE  # noqa: E402
FICHES += LOT_AAE
from lot_montres_ingenieurs2 import LOT_MI2  # noqa: E402
FICHES += LOT_MI2
# Créateurs et entreprises qui manquaient pour relier les rubriques vides (numéros 21601 et suivants)
from lot_partenaires import LOT_PAR  # noqa: E402
FICHES += LOT_PAR
from lot_partenaires2 import LOT_PAR2  # noqa: E402
FICHES += LOT_PAR2
from lot_partenaires3 import LOT_PAR3  # noqa: E402
FICHES += LOT_PAR3
from lot_partenaires4 import LOT_PAR4  # noqa: E402
FICHES += LOT_PAR4
from lot_oeuvres import LOT_OEUVRES  # noqa: E402
FICHES += LOT_OEUVRES
from lot_disney_info import LOT_DISNEY_INFO  # noqa: E402
FICHES += LOT_DISNEY_INFO
# Nouvelles rubriques : sculptures et chansons du monde (numéros 22157 et suivants)
from lot_sculptures_chansons import LOT_SCU, NOUVELLES_FAMILLES_SCU  # noqa: E402
FICHES += LOT_SCU
# Jeux d'Olympie (numéros 22400 et suivants)
from lot_olympie import LOT_OLY  # noqa: E402
FICHES += LOT_OLY
# Favorites et salonnières (numéros 22430 et suivants)
from lot_favorites import LOT_FAV  # noqa: E402
FICHES += LOT_FAV
# Humoristes (numéros 22460 et suivants)
from lot_humoristes import LOT_HUM  # noqa: E402
FICHES += LOT_HUM
# Chefs d'orchestre et cirque (numéros 22490 et suivants)
from lot_orchestres_cirque import LOT_OCI  # noqa: E402
FICHES += LOT_OCI
# Œuvres et artistes, lot 1 (numéros 22520 et suivants)
from lot_oeuvres_artistes import LOT_OA1  # noqa: E402
FICHES += LOT_OA1
# Œuvres et artistes, lot 2 : sculpture (numéros 22560 et suivants)
from lot_sculpture2 import LOT_SC2  # noqa: E402
FICHES += LOT_SC2
# Œuvres et artistes, lot 3 : musique (numéros 22590 et suivants)
from lot_musique import LOT_MUS, NOUVELLES_FAMILLES_MUS  # noqa: E402
FICHES += LOT_MUS

FAMILLE_DE = {
    **NOUVELLES_FAMILLES_SCU, **NOUVELLES_FAMILLES_AD, **NOUVELLES_FAMILLES_OQ, **NOUVELLES_FAMILLES_TR, **NOUVELLES_FAMILLES_EE, **NOUVELLES_FAMILLES_JE, **NOUVELLES_FAMILLES_FE, **NOUVELLES_FAMILLES_HY, **NOUVELLES_FAMILLES_LO, **NOUVELLES_FAMILLES_AL, **NOUVELLES_FAMILLES_PY, **NOUVELLES_FAMILLES_MO, **NOUVELLES_FAMILLES_MM, **NOUVELLES_FAMILLES_AG, **NOUVELLES_FAMILLES_TC, **NOUVELLES_FAMILLES_EN, **NOUVELLES_FAMILLES_AV, **NOUVELLES_FAMILLES_CF, **NOUVELLES_FAMILLES_MT, **NOUVELLES_FAMILLES_TE, **NOUVELLES_FAMILLES_ME, **NOUVELLES_FAMILLES_BI, **NOUVELLES_FAMILLES_CH, **NOUVELLES_FAMILLES_AS, **NOUVELLES_FAMILLES_MA, **NOUVELLES_FAMILLES_RE, **NOUVELLES_FAMILLES_PO, **NOUVELLES_FAMILLES_ST, **NOUVELLES_FAMILLES_SA, **NOUVELLES_FAMILLES_PR, **NOUVELLES_FAMILLES_GU, **NOUVELLES_FAMILLES, **NOUVELLES_FAMILLES_2, **NOUVELLES_FAMILLES_3, **NOUVELLES_FAMILLES_4, **NOUVELLES_FAMILLES_5, **NOUVELLES_FAMILLES_IN, **NOUVELLES_FAMILLES_MB, **NOUVELLES_FAMILLES_OD, **NOUVELLES_FAMILLES_IF, **NOUVELLES_FAMILLES_GR, **NOUVELLES_FAMILLES_MC, **NOUVELLES_FAMILLES_JB, **NOUVELLES_FAMILLES_FI, **NOUVELLES_FAMILLES_CM, **NOUVELLES_FAMILLES_CPE, **NOUVELLES_FAMILLES_CAR, **NOUVELLES_FAMILLES_PHO, **NOUVELLES_FAMILLES_EXP, **NOUVELLES_FAMILLES_AVE, **NOUVELLES_FAMILLES_PRO, **NOUVELLES_FAMILLES_SPO, **NOUVELLES_FAMILLES_SMS, **NOUVELLES_FAMILLES_ECR, **NOUVELLES_FAMILLES_PHI, **NOUVELLES_FAMILLES_ESP, **NOUVELLES_FAMILLES_DRL, **NOUVELLES_FAMILLES_CAN, **NOUVELLES_FAMILLES_TRO, **NOUVELLES_FAMILLES_EMU, **NOUVELLES_FAMILLES_TVI, **NOUVELLES_FAMILLES_GFE, **NOUVELLES_FAMILLES_COB, **NOUVELLES_FAMILLES_CSM, **NOUVELLES_FAMILLES_LJL, **NOUVELLES_FAMILLES_MON, **NOUVELLES_FAMILLES_REG, **NOUVELLES_FAMILLES_STR, **NOUVELLES_FAMILLES_DBD, **NOUVELLES_FAMILLES_PRP, **NOUVELLES_FAMILLES_MCA, **NOUVELLES_FAMILLES_JPN, **NOUVELLES_FAMILLES_CHF, **NOUVELLES_FAMILLES_EMI, **NOUVELLES_FAMILLES_EXC, **NOUVELLES_FAMILLES_CCG, **NOUVELLES_FAMILLES_ALM, **NOUVELLES_FAMILLES_PSO, **NOUVELLES_FAMILLES_EFS, **NOUVELLES_FAMILLES_PC2, **NOUVELLES_FAMILLES_CH2, **NOUVELLES_FAMILLES_SP2, **NOUVELLES_FAMILLES_PO2, **NOUVELLES_FAMILLES_RE2, **NOUVELLES_FAMILLES_RE3, **NOUVELLES_FAMILLES_OCE, **NOUVELLES_FAMILLES_LMB, **NOUVELLES_FAMILLES_SP3B, **NOUVELLES_FAMILLES_MOS, **NOUVELLES_FAMILLES_MUS,
    A: 'tec', BV: 'tec', 'Ingénieurs': 'tec', 'Expositions universelles': 'tec',
    AR: 'art', PE: 'art', 'Cathédrales et édifices religieux': 'art', 'Monuments et chantiers': 'art',
    'Chanteuses et chanteurs': 'let', 'Dessins animés': 'let', 'Musiciens et groupes': 'let', 'Compositeurs': 'let',
    'Physiciens': 'sci', 'Savantes et savants': 'sci',
    'Avions civils': 'tec', 'Avions militaires': 'tec', 'Bateaux de croisière': 'tec',
    'Sportives et sportifs': 'spo', 'Jeux Olympiques modernes': 'spo', "Jeux d'Olympie": 'spo',
}

# Fiches d'exemple de la première version remplacées par une fiche du catalogue
REMPLACEES = ['Léonard de Vinci', 'Michel-Ange', 'Raphaël', 'Monet', 'Picasso', 'Beethoven']
