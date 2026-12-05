# Guerres et leurs grands événements : liens directs vers les articles de Wikipédia en français
from urllib.parse import quote

GU = 'Guerres'
EV = 'Batailles et grands événements de guerre'


def wp(titre):
    """Lien direct vers l'article de Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/wiki/' + quote(titre.replace(' ', '_'))


LOT_GU = [
    (3001, GU, 'Guerres médiques', '-499', '-479', False, 3, False, "Les cités grecques, Athènes et Sparte en tête, repoussent deux invasions de l'Empire perse.", wp('Guerres médiques')),
    (3002, GU, 'Guerre du Péloponnèse', '-431', '-404', False, 3, False, "Athènes contre Sparte et leurs alliés : vingt-sept ans de guerre, racontés par Thucydide. Sparte l'emporte.", wp('Guerre du Péloponnèse')),
    (3003, GU, "Conquêtes d'Alexandre le Grand", '-334', '-323', False, 4, False, "Parti de Macédoine, Alexandre soumet l'Empire perse et pousse jusqu'à l'Indus. Il meurt à Babylone à 32 ans.", wp("Conquêtes d'Alexandre le Grand")),
    (3004, GU, 'Guerres puniques', '-264', '-146', False, 4, False, "Trois guerres entre Rome et Carthage pour la Méditerranée. Carthage est rasée en 146 av. J.-C.", wp('Guerres puniques')),
    (3005, GU, 'Guerre des Gaules', '-58', '-51', False, 4, False, "Jules César conquiert la Gaule. Il en tire un récit, la Guerre des Gaules, et un immense prestige à Rome.", wp('Guerre des Gaules')),
    (3006, GU, 'Croisades', '1096', '1291', False, 4, False, "Expéditions militaires de chrétiens d'Europe vers la Terre sainte. Elles s'achèvent avec la chute d'Acre en 1291.", wp('Croisades')),
    (3007, GU, 'Guerre de Cent Ans', '1337', '1453', False, 5, False, "Les rois d'Angleterre disputent la couronne de France. En réalité 116 ans, entrecoupés de longues trêves.", wp('Guerre de Cent Ans')),
    (3008, GU, 'Guerre des Deux-Roses', '1455', '1485', False, 2, False, "Les maisons d'York et de Lancastre se disputent le trône anglais. Les Tudor l'emportent à Bosworth.", wp('Guerre des Deux-Roses')),
    (3009, GU, 'Guerres de Religion en France', '1562', '1598', False, 4, False, "Huit guerres entre catholiques et protestants. L'édit de Nantes d'Henri IV y met fin.", wp('Guerres de Religion (France)')),
    (3010, GU, 'Guerre de Trente Ans', '1618', '1648', False, 4, False, "Partie de Bohême, elle ravage le Saint-Empire et entraîne une grande partie de l'Europe. Les traités de Westphalie la terminent.", wp('Guerre de Trente Ans')),
    (3011, GU, "Guerre de Succession d'Espagne", '1701', '1714', False, 2, False, "L'Europe s'oppose à ce qu'un petit-fils de Louis XIV règne sur l'Espagne. Il garde le trône mais renonce à celui de France.", wp("Guerre de Succession d'Espagne")),
    (3012, GU, 'Guerre de Sept Ans', '1756', '1763', False, 3, False, "Guerre sur plusieurs continents. La France y perd le Canada et presque toutes ses positions en Inde au profit du Royaume-Uni.", wp('Guerre de Sept Ans')),
    (3013, GU, "Guerre d'indépendance des États-Unis", '1775', '1783', False, 4, False, "Les treize colonies se soulèvent contre le Royaume-Uni, avec l'aide de la France. Le traité de Paris reconnaît leur indépendance.", wp("Guerre d'indépendance des États-Unis")),
    (3014, GU, 'Guerres napoléoniennes', '1803', '1815', False, 5, False, "Napoléon domine presque toute l'Europe avant d'être vaincu par les coalitions. Fin à Waterloo.", wp('Guerres napoléoniennes')),
    (3015, GU, 'Guerre de Crimée', '1853-10', '1856-03-30', False, 2, False, "La France, le Royaume-Uni et l'Empire ottoman contre la Russie. Siège de Sébastopol ; Florence Nightingale soigne les blessés.", wp('Guerre de Crimée')),
    (3016, GU, 'Guerre de Sécession', '1861-04-12', '1865-04-09', False, 5, False, "Les États du Nord contre ceux du Sud, qui veulent garder l'esclavage. Entre 620 000 et 750 000 soldats morts. Le Nord l'emporte.", wp('Guerre de Sécession')),
    (3017, GU, 'Guerre franco-allemande de 1870', '1870-07-19', '1871-05-10', False, 4, False, "La France est battue par la Prusse et ses alliés. Elle perd l'Alsace et une partie de la Lorraine ; l'Empire allemand est proclamé.", wp('Guerre franco-allemande de 1870')),
    (3018, GU, 'Première Guerre mondiale', '1914-07-28', '1918-11-11', False, 5, False, "La « Grande Guerre » : guerre des tranchées en France, environ 10 millions de soldats tués. Fin avec l'armistice du 11 novembre.", wp('Première Guerre mondiale')),
    (3019, GU, 'Guerre civile russe', '1917-11', '1922-10', False, 3, False, "Les bolcheviks (Rouges) battent leurs adversaires (Blancs). L'URSS naît à la fin de 1922.", wp('Guerre civile russe')),
    (3020, GU, "Guerre d'Espagne", '1936-07-17', '1939-04-01', False, 4, False, "Les républicains contre les nationalistes du général Franco, aidés par Hitler et Mussolini. Franco gagne et dirige l'Espagne jusqu'en 1975.", wp("Guerre d'Espagne")),
    (3021, GU, 'Seconde Guerre mondiale', '1939-09-01', '1945-09-02', False, 5, False, "La guerre la plus meurtrière de l'histoire : plus de 60 millions de morts, dont six millions de Juifs exterminés dans la Shoah.", wp('Seconde Guerre mondiale')),
    (3022, GU, "Guerre d'Indochine", '1946-12-19', '1954-07-21', False, 3, False, "Le Viêt-minh d'Hô Chi Minh contre la France. Après Diên Biên Phu, les accords de Genève coupent le Viêt Nam en deux.", wp("Guerre d'Indochine")),
    (3023, GU, 'Guerre froide', '1947', '1991-12-26', False, 4, False, "Affrontement des États-Unis et de l'URSS sans guerre directe entre eux : course aux armes nucléaires, guerres par alliés interposés. Fin avec la disparition de l'URSS.", wp('Guerre froide')),
    (3024, GU, 'Guerre de Corée', '1950-06-25', '1953-07-27', False, 3, False, "La Corée du Nord envahit le Sud. L'ONU et les États-Unis d'un côté, la Chine de l'autre. Un armistice, sans traité de paix, fige la frontière.", wp('Guerre de Corée')),
    (3025, GU, "Guerre d'Algérie", '1954-11-01', '1962-03-19', False, 4, False, "Les indépendantistes du FLN contre la France. Le cessez-le-feu suit les accords d'Évian ; l'Algérie est indépendante le 5 juillet 1962.", wp("Guerre d'Algérie")),
    (3026, GU, 'Guerre du Viêt Nam', '1955-11-01', '1975-04-30', False, 4, False, "Le Nord communiste contre le Sud, soutenu par les États-Unis, qui envoient jusqu'à plus de 500 000 soldats. Fin avec la chute de Saïgon.", wp('Guerre du Viêt Nam')),
    (3027, GU, 'Guerre des Six Jours', '1967-06-05', '1967-06-10', False, 3, False, "Israël bat l'Égypte, la Jordanie et la Syrie et prend le Sinaï, Gaza, la Cisjordanie, Jérusalem-Est et le Golan.", wp('Guerre des Six Jours')),
    (3028, GU, 'Guerre du Kippour', '1973-10-06', '1973-10-25', False, 2, False, "L'Égypte et la Syrie attaquent Israël le jour du Kippour. Le pétrole devient une arme : premier choc pétrolier.", wp('Guerre du Kippour')),
    (3029, GU, 'Guerre Iran-Irak', '1980-09-22', '1988-08-20', False, 2, False, "L'Irak de Saddam Hussein attaque l'Iran. Huit ans de guerre de tranchées et d'armes chimiques, sans vainqueur.", wp('Guerre Iran-Irak')),
    (3030, GU, 'Guerre des Malouines', '1982-04-02', '1982-06-14', False, 2, False, "L'Argentine envahit ces îles britanniques de l'Atlantique Sud. Le Royaume-Uni les reprend en dix semaines.", wp('Guerre des Malouines')),
    (3031, GU, 'Guerre du Golfe', '1990-08-02', '1991-02-28', False, 3, False, "L'Irak envahit le Koweït. Une coalition menée par les États-Unis le libère en quelques semaines de bombardements et 100 heures de combats au sol.", wp('Guerre du Golfe')),
    (3032, GU, 'Guerres de Yougoslavie', '1991', '2001', False, 3, False, "La Yougoslavie éclate en guerres en Slovénie, en Croatie, en Bosnie, au Kosovo et en Macédoine. Les pires violences en Europe depuis 1945.", wp('Guerres de Yougoslavie')),
    (3033, GU, "Guerre d'Afghanistan (2001-2021)", '2001-10-07', '2021-08-30', False, 3, False, "Après le 11 Septembre, les États-Unis et leurs alliés chassent les talibans. Vingt ans plus tard, ils partent et les talibans reprennent le pouvoir.", wp("Guerre d'Afghanistan (2001-2021)")),
    (3034, GU, "Guerre d'Irak", '2003-03-20', '2011-12-18', False, 3, False, "Les États-Unis renversent Saddam Hussein sans mandat de l'ONU, au nom d'armes de destruction massive jamais trouvées.", wp("Guerre d'Irak")),
    (3035, GU, 'Guerre civile syrienne', '2011-03-15', '2024-12-08', False, 3, False, "Née de la répression des manifestations contre Bachar el-Assad. Des centaines de milliers de morts ; fin avec la chute du régime en 2024.", wp('Guerre civile syrienne')),
    (3036, GU, "Invasion de l'Ukraine par la Russie", '2022-02-24', 'en cours', False, 4, False, "La Russie attaque l'Ukraine, après avoir annexé la Crimée en 2014. Plus grande guerre en Europe depuis 1945, toujours en cours fin 2026.", wp("Invasion de l'Ukraine par la Russie")),
    (3037, GU, 'Guerre Israël-Hamas', '2023-10-07', '2025-10-10', False, 3, False, "Après l'attaque du Hamas, Israël mène deux ans de guerre dans la bande de Gaza, ravagée. Un cessez-le-feu fragile entre en vigueur en octobre 2025.", wp('Guerre Israël-Hamas')),
    (3038, GU, 'Guerre des douze jours', '2025-06-13', '2025-06-24', False, 2, False, "Israël bombarde les sites nucléaires et militaires de l'Iran, qui riposte par des missiles ; les États-Unis frappent aussi. Cessez-le-feu annoncé par Donald Trump.", wp('Guerre des douze jours')),
    (3039, GU, "Guerre d'Iran de 2026", '2026-02-28', 'en cours', False, 3, False, "Les États-Unis et Israël frappent l'Iran ; le guide suprême Ali Khamenei est tué. L'Iran bloque le détroit d'Ormuz, provoquant un choc pétrolier. Toujours en cours fin 2026.", wp("Guerre d'Iran de 2026")),
    # Guerres ajoutées pour rattacher des batailles qui n'en avaient pas (5 décembre 2026)
    (3040, GU, "Guerre entre l'Égypte et les Hittites", '-1290', '-1259', True, 2, False, "L'Égypte de Séthi Ier puis de Ramsès II dispute la Syrie à l'empire hittite. Après la bataille de Qadesh, les deux rois signent la paix vers -1259.", 'u:https://fr.wikipedia.org/w/index.php?search=Trait%C3%A9%20de%20Qadesh'),
    (3041, GU, 'Invasion omeyyade en Gaule', '719', '759', False, 2, False, "Venues d'Espagne, les armées omeyyades prennent Narbonne en 719 et lancent des raids jusqu'à la Loire. Les Francs reprennent Narbonne en 759.", 'u:https://fr.wikipedia.org/w/index.php?search=Invasion%20omeyyade%20en%20France'),
    (3042, GU, "Conquête normande de l'Angleterre", '1066', '1071', False, 3, False, "Guillaume, duc de Normandie, gagne à Hastings puis soumet le pays révolte après révolte, jusqu'à l'île d'Ely en 1071.", 'u:https://fr.wikipedia.org/w/index.php?search=Conqu%C3%AAte%20normande%20de%20l%27Angleterre'),
    (3043, GU, 'Guerre franco-anglaise de 1202-1214', '1202', '1214', False, 2, False, 'Philippe Auguste confisque les fiefs français de Jean sans Terre et prend la Normandie. Jean et ses alliés sont battus à Bouvines en 1214.', 'u:https://fr.wikipedia.org/w/index.php?search=Bataille%20de%20Bouvines'),
    (3044, GU, 'Guerre de Chypre', '1570', '1573', False, 2, False, "Les Ottomans prennent Chypre à Venise. Malgré la victoire chrétienne de Lépante, Venise cède l'île à la paix de 1573.", 'u:https://fr.wikipedia.org/w/index.php?search=Guerre%20de%20Chypre%201570'),
    (3045, GU, 'Guerre anglo-espagnole (1585-1604)', '1585', '1604', False, 2, False, "Conflit jamais déclaré entre l'Angleterre d'Élisabeth Ire et l'Espagne de Philippe II. L'échec de l'Armada en 1588 en est l'épisode le plus célèbre ; la paix est signée à Londres en 1604.", 'u:https://fr.wikipedia.org/w/index.php?search=Guerre%20anglo-espagnole%201585-1604'),
    (3046, GU, 'Grande guerre turque', '1683', '1699', False, 2, False, "Après l'échec du siège de Vienne, la Sainte Ligue repousse les Ottomans. Au traité de Karlowitz, ils perdent la Hongrie : leur premier grand recul en Europe.", 'u:https://fr.wikipedia.org/w/index.php?search=Grande%20guerre%20turque'),
    (3047, GU, 'Guerres de la Révolution française', '1792', '1802', False, 3, False, "La France révolutionnaire affronte les monarchies d'Europe, de Valmy à la paix d'Amiens en 1802. Les guerres napoléoniennes prennent la suite.", 'u:https://fr.wikipedia.org/w/index.php?search=Guerres%20de%20la%20R%C3%A9volution%20fran%C3%A7aise'),
]

LOT_EV = [
    (3051, EV, 'Bataille de Qadesh', '-1274', None, True, 2, False, "L'Égypte de Ramsès II contre les Hittites, en Syrie. Plus ancienne bataille connue en détail ; quinze ans plus tard, ils signent le plus ancien traité de paix conservé.", wp('Bataille de Qadesh')),
    (3052, EV, 'Bataille de Marathon', '-490', None, False, 3, False, "Les Athéniens battent les Perses. La légende d'un messager courant jusqu'à Athènes a donné son nom au marathon.", wp('Bataille de Marathon')),
    (3053, EV, 'Bataille des Thermopyles', '-480', None, False, 3, False, "Le roi Léonidas et ses Spartiates retardent l'immense armée perse dans un défilé, jusqu'à la mort.", wp('Bataille des Thermopyles')),
    (3054, EV, 'Bataille de Salamine', '-480', None, False, 3, False, "La flotte grecque de Thémistocle détruit la flotte perse dans un détroit près d'Athènes.", wp('Bataille de Salamine')),
    (3055, EV, 'Bataille de Gaugamèles', '-331-10-01', None, False, 2, False, "Alexandre le Grand écrase l'armée de Darius III : l'Empire perse est à lui.", wp('Bataille de Gaugamèles')),
    (3056, EV, 'Bataille de Cannes', '-216-08-02', None, False, 3, False, "Hannibal encercle et anéantit une armée romaine bien plus nombreuse. Modèle étudié dans les écoles militaires.", wp('Bataille de Cannes')),
    (3057, EV, "Siège d'Alésia", '-52', None, False, 4, False, "César assiège Vercingétorix, qui se rend. La Gaule devient romaine.", wp("Siège d'Alésia")),
    (3058, EV, 'Bataille de Poitiers (732)', '732-10', None, False, 3, False, "Charles Martel arrête une armée arabe venue d'Espagne, entre Tours et Poitiers.", wp('Bataille de Poitiers (732)')),
    (3059, EV, 'Bataille de Hastings', '1066-10-14', None, False, 4, False, "Guillaume le Conquérant, duc de Normandie, bat le roi Harold et devient roi d'Angleterre. Racontée par la tapisserie de Bayeux.", wp('Bataille de Hastings')),
    (3060, EV, 'Prise de Jérusalem par les croisés', '1099-07-15', None, False, 3, False, "La première croisade prend la ville et massacre une grande partie de ses habitants.", wp('Siège de Jérusalem (1099)')),
    (3061, EV, 'Bataille de Bouvines', '1214-07-27', None, False, 3, False, "Philippe Auguste bat l'empereur germanique et ses alliés anglais et flamands. Le roi de France sort renforcé.", wp('Bataille de Bouvines')),
    (3062, EV, "Bataille d'Azincourt", '1415-10-25', None, False, 3, False, "Les archers anglais d'Henri V déciment la chevalerie française, pourtant plus nombreuse.", wp("Bataille d'Azincourt")),
    (3063, EV, "Jeanne d'Arc délivre Orléans", '1429-05-08', None, False, 4, False, "Les Anglais lèvent le siège d'Orléans. Le tournant de la guerre de Cent Ans ; Charles VII est sacré à Reims en juillet.", wp("Siège d'Orléans")),
    (3064, EV, 'Prise de Constantinople', '1453-05-29', None, False, 4, False, "Le sultan Mehmed II prend la ville : fin de l'Empire byzantin. Constantinople devient la capitale ottomane.", wp('Chute de Constantinople')),
    (3065, EV, 'Bataille de Lépante', '1571-10-07', None, False, 2, False, "Les flottes chrétiennes battent la flotte ottomane au large de la Grèce. Cervantès y perd l'usage de la main gauche.", wp('Bataille de Lépante')),
    (3066, EV, 'Massacre de la Saint-Barthélemy', '1572-08-24', None, False, 4, False, "Des milliers de protestants sont tués à Paris puis en province, quelques jours après les noces d'Henri de Navarre.", wp('Massacre de la Saint-Barthélemy')),
    (3067, EV, "Défaite de l'Invincible Armada", '1588-08-08', None, False, 3, False, "La grande flotte de Philippe II d'Espagne, envoyée contre l'Angleterre, est battue à Gravelines puis dispersée par les tempêtes.", wp('Invincible Armada')),
    (3068, EV, 'Traités de Westphalie', '1648-10-24', None, False, 3, False, "Fin de la guerre de Trente Ans. Ils fondent l'idée d'États souverains égaux entre eux.", wp('Traités de Westphalie')),
    (3069, EV, 'Bataille de Vienne', '1683-09-12', None, False, 2, False, "Le roi de Pologne Jean III Sobieski brise le siège ottoman de Vienne.", wp('Bataille de Vienne (1683)')),
    (3070, EV, 'Siège de Yorktown', '1781-10-19', None, False, 3, False, "Les Américains de Washington et les Français de Rochambeau obtiennent la reddition anglaise : l'indépendance est acquise.", wp('Siège de Yorktown (1781)')),
    (3071, EV, 'Bataille de Valmy', '1792-09-20', None, False, 3, False, "L'armée de la Révolution arrête les Prussiens. Le lendemain, la République est proclamée.", wp('Bataille de Valmy')),
    (3072, EV, 'Bataille de Trafalgar', '1805-10-21', None, False, 3, False, "La flotte de Nelson détruit la flotte franco-espagnole. Nelson y est tué ; le Royaume-Uni domine les mers pour un siècle.", wp('Bataille de Trafalgar')),
    (3073, EV, "Bataille d'Austerlitz", '1805-12-02', None, False, 4, False, "La « bataille des Trois Empereurs » : Napoléon bat les Autrichiens et les Russes en Moravie.", wp("Bataille d'Austerlitz")),
    (3074, EV, 'Passage de la Bérézina', '1812-11-26', '1812-11-29', False, 3, False, "Pendant la retraite de Russie, la Grande Armée franchit la rivière sous le feu russe, au prix de lourdes pertes.", wp('Bataille de la Bérézina')),
    (3075, EV, 'Bataille de Waterloo', '1815-06-18', None, False, 5, False, "Napoléon est battu par les Britanniques de Wellington et les Prussiens de Blücher, en Belgique. Il abdique quatre jours plus tard.", wp('Bataille de Waterloo')),
    (3076, EV, 'Bataille de Gettysburg', '1863-07-01', '1863-07-03', False, 3, False, "La plus meurtrière de la guerre de Sécession. Lincoln y prononce en novembre un discours resté célèbre.", wp('Bataille de Gettysburg')),
    (3077, EV, 'Bataille de Sedan', '1870-09-01', None, False, 3, False, "Napoléon III est fait prisonnier. Trois jours plus tard, la République est proclamée à Paris.", wp('Bataille de Sedan')),
    (3079, EV, 'Première bataille de la Marne', '1914-09-05', '1914-09-12', False, 4, False, "Les Français et les Britanniques arrêtent les Allemands près de Paris. Les taxis de la Marne transportent des renforts.", wp('Première bataille de la Marne')),
    (3080, EV, 'Bataille de Verdun', '1916-02-21', '1916-12-18', False, 5, False, "Dix mois de combats dans la Meuse, plus de 300 000 morts français et allemands. Symbole de la Grande Guerre en France.", wp('Bataille de Verdun')),
    (3081, EV, 'Bataille de la Somme', '1916-07-01', '1916-11-18', False, 3, False, "Offensive franco-britannique : le premier jour, près de 20 000 soldats britanniques sont tués. Premiers chars d'assaut.", wp('Bataille de la Somme')),
    (3082, EV, 'Armistice du 11 novembre 1918', '1918-11-11', None, False, 5, False, "Signé dans un wagon à Rethondes, en forêt de Compiègne. Les combats s'arrêtent à 11 heures.", wp('Armistice de 1918')),
    (3083, EV, 'Traité de Versailles', '1919-06-28', None, False, 4, False, "Paix imposée à l'Allemagne dans la galerie des Glaces : pertes de territoires et lourdes réparations.", wp('Traité de Versailles')),
    (3084, EV, 'Bombardement de Guernica', '1937-04-26', None, False, 3, False, "L'aviation allemande et italienne détruit la ville basque. Picasso en fait son plus célèbre tableau.", wp('Bombardement de Guernica')),
    (3085, EV, 'Invasion de la Pologne', '1939-09-01', '1939-10-06', False, 4, False, "L'Allemagne attaque la Pologne, puis l'URSS l'envahit à l'est. La France et le Royaume-Uni déclarent la guerre à l'Allemagne.", wp('Campagne de Pologne (1939)')),
    (3086, EV, 'Évacuation de Dunkerque', '1940-05-26', '1940-06-04', False, 3, False, "Plus de 300 000 soldats alliés, encerclés, sont ramenés en Angleterre par des navires de toutes tailles.", wp('Bataille de Dunkerque')),
    (3087, EV, 'Appel du 18 Juin', '1940-06-18', None, False, 4, False, "À la radio de Londres, le général de Gaulle appelle à continuer le combat : naissance de la France libre.", wp('Appel du 18 Juin')),
    (3088, EV, "Bataille d'Angleterre", '1940-07-10', '1940-10-31', False, 4, False, "La Royal Air Force tient tête à la Luftwaffe : Hitler renonce à envahir le Royaume-Uni.", wp("Bataille d'Angleterre")),
    (3089, EV, 'Opération Barbarossa', '1941-06-22', None, False, 4, False, "L'Allemagne envahit l'URSS avec plus de trois millions de soldats.", wp('Opération Barbarossa')),
    (3090, EV, 'Siège de Leningrad', '1941-09-08', '1944-01-27', False, 3, False, "Près de 900 jours d'encerclement ; environ un million de civils meurent, surtout de faim.", wp('Siège de Léningrad')),
    (3091, EV, 'Attaque de Pearl Harbor', '1941-12-07', None, False, 4, False, "L'aviation japonaise frappe la flotte américaine à Hawaï. Les États-Unis entrent en guerre.", wp('Attaque de Pearl Harbor')),
    (3092, EV, 'Bataille de Midway', '1942-06-04', '1942-06-07', False, 3, False, "La marine américaine coule quatre porte-avions japonais : le tournant de la guerre du Pacifique.", wp('Bataille de Midway')),
    (3093, EV, 'Bataille de Stalingrad', '1942-07-17', '1943-02-02', False, 5, False, "L'armée allemande est encerclée et capitule. Le grand tournant de la guerre en Europe.", wp('Bataille de Stalingrad')),
    (3094, EV, "Seconde bataille d'El Alamein", '1942-10-23', '1942-11-11', False, 3, False, "Les Britanniques de Montgomery battent l'Afrikakorps de Rommel en Égypte.", wp("Seconde bataille d'El Alamein")),
    (3095, EV, 'Débarquement de Normandie', '1944-06-06', None, False, 5, False, "Le « Jour J » : plus de 150 000 soldats alliés débarquent sur cinq plages. L'ouverture du front de l'Ouest.", wp('Débarquement de Normandie')),
    (3096, EV, 'Libération de Paris', '1944-08-19', '1944-08-25', False, 4, False, "Insurrection des Parisiens puis arrivée de la 2e DB du général Leclerc. Le général allemand von Choltitz se rend.", wp('Libération de Paris')),
    (3097, EV, "Libération d'Auschwitz", '1945-01-27', None, False, 4, False, "L'Armée rouge découvre le plus grand camp d'extermination nazi, où environ 1,1 million de personnes ont été tuées.", wp("Libération d'Auschwitz")),
    (3098, EV, 'Capitulation de l\'Allemagne', '1945-05-08', None, False, 5, False, "Signée à Reims le 7 mai, puis à Berlin le 8 : fin de la guerre en Europe.", wp('Capitulation du Troisième Reich')),
    (3099, EV, 'Bombardements atomiques de Hiroshima et Nagasaki', '1945-08-06', '1945-08-09', False, 5, False, "Seules bombes atomiques jamais utilisées en guerre. Plus de 100 000 morts dès les premiers jours.", wp('Bombardements atomiques de Hiroshima et Nagasaki')),
    (3100, EV, 'Capitulation du Japon', '1945-09-02', None, False, 4, False, "Signée sur le cuirassé américain Missouri, en baie de Tokyo : fin de la Seconde Guerre mondiale.", wp('Capitulation du Japon')),
    (3102, EV, 'Bataille de Diên Biên Phu', '1954-03-13', '1954-05-07', False, 3, False, "Le camp retranché français tombe aux mains du Viêt-minh : fin de l'Indochine française.", wp('Bataille de Diên Biên Phu')),
    (3104, EV, "Accords d'Évian", '1962-03-18', None, False, 3, False, "Ils mettent fin à la guerre d'Algérie ; cessez-le-feu le lendemain.", wp("Accords d'Évian")),
    (3105, EV, 'Offensive du Têt', '1968-01-30', None, False, 3, False, "Attaque surprise du Nord sur tout le Sud-Viêt Nam. Militairement repoussée, elle retourne l'opinion américaine contre la guerre.", wp('Offensive du Têt')),
    (3106, EV, 'Chute de Saïgon', '1975-04-30', None, False, 3, False, "Les chars nord-vietnamiens entrent dans la capitale du Sud ; dernières évacuations en hélicoptère depuis l'ambassade américaine.", wp('Chute de Saïgon')),
    (3108, EV, 'Siège de Sarajevo', '1992-04-05', '1996-02-29', False, 3, False, "La capitale bosnienne est encerclée et bombardée près de quatre ans ; plus de 11 000 morts.", wp('Siège de Sarajevo')),
    (3109, EV, 'Massacre de Srebrenica', '1995-07-11', None, False, 4, False, "Les forces serbes de Bosnie tuent plus de 8 000 hommes et garçons musulmans. La justice internationale le qualifie de génocide.", wp('Massacre de Srebrenica')),
    (3110, EV, 'Attentats du 11 septembre 2001', '2001-09-11', None, False, 5, False, "Al-Qaïda détourne quatre avions : près de 3 000 morts à New York, Washington et en Pennsylvanie. Point de départ de la guerre d'Afghanistan.", wp('Attentats du 11 septembre 2001')),
    (3111, EV, 'Siège de Marioupol', '2022-02-24', '2022-05-20', False, 2, False, "La ville ukrainienne est encerclée et détruite ; ses derniers défenseurs, retranchés dans l'aciérie Azovstal, se rendent.", wp('Siège de Marioupol')),
    (3112, EV, 'Attaque du Hamas contre Israël', '2023-10-07', None, False, 3, False, "Environ 1 200 personnes tuées et plus de 250 otages enlevés. Point de départ de la guerre à Gaza.", wp("Attaque du Hamas contre Israël en 2023")),
    (3113, EV, "Mémorandum d'entente États-Unis-Iran", '2026-06-17', None, False, 1, False, "Accord en quatorze points, négocié avec l'aide du Pakistan, pour arrêter les combats et rouvrir le détroit d'Ormuz. Il ne tient que quelques semaines.", wp("Guerre d'Iran de 2026")),
]

NOUVELLES_FAMILLES_GU = {GU: 'con', EV: 'con'}

PAYS_GU = """
3001 GR,IR|3002 GR|3003 GR|3004 IT,TN|3005 FR,IT|3007 FR,GB|3008 GB|3009 FR|3010 DE|3011 ES,FR|3013 US,GB|3014 FR
3015 RU,FR,GB,TR|3016 US|3017 FR,DE|3019 RU|3020 ES|3022 FR,VN|3023 US,RU|3024 KR,KP|3025 DZ,FR|3026 VN,US|3027 IL,EG,SY
3028 IL,EG,SY|3029 IR,IQ|3030 AR,GB|3031 IQ,KW|3032 RS,HR,BA|3033 AF,US|3034 IQ,US|3035 SY|3036 UA,RU|3037 IL
3051 SY,EG|3052 GR|3053 GR|3054 GR|3055 IQ|3056 IT|3057 FR|3058 FR|3059 GB|3060 IL|3061 FR|3062 FR|3063 FR|3064 TR
3065 GR|3066 FR|3067 ES,GB|3068 DE|3069 AT|3070 US|3071 FR|3072 ES|3073 CZ|3074 BY|3075 BE|3076 US|3077 FR
3079 FR|3080 FR|3081 FR|3082 FR|3083 FR|3084 ES|3085 PL|3086 FR|3087 FR,GB|3088 GB|3089 RU|3090 RU|3091 US|3092 US
3093 RU|3094 EG|3095 FR|3096 FR|3097 PL|3098 DE|3099 JP|3100 JP|3102 VN|3104 FR,DZ|3105 VN|3106 VN
3040 EG,TR|3041 FR,ES|3042 GB,FR|3043 FR,GB|3044 IT,TR|3045 GB,ES|3046 AT,TR,PL|3047 FR
3108 BA|3109 BA|3110 US|3111 UA|3112 IL|3038 IL,IR|3039 IR,US,IL|3113 IR,US
"""

PAYS_NOUVEAUX = {'TN': 'Tunisie', 'IQ': 'Irak', 'KW': 'Koweït', 'KP': 'Corée du Nord', 'HR': 'Croatie', 'CU': 'Cuba'}
