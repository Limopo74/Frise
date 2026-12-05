# Fêtes et traditions (rubrique 83 du tableau des 100 catégories, famille Vie quotidienne) : origines des fêtes et coutumes.
# La Fête de la musique et Woodstock sont dans Courants musicaux, la Fête de la Fédération dans Histoire de France.
# Sources : Wikipédia en français. Numéros 20301 et suivants.
from urllib.parse import quote

FE = 'Fêtes et traditions'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_FE = [
    (20301, FE, "La fête d'Opet", '-1500', None, True, 1, False, "À Thèbes, la statue d'Amon descend le Nil en procession de Karnak à Louxor, pendant la crue.", wp('Fête d\'Opet')),
    (20302, FE, 'Norouz', '-500', None, True, 2, False, "Le nouvel an perse, au printemps, fêté depuis l'Antiquité de l'Iran à l'Asie centrale.", wp('Norouz')),
    (20303, FE, 'Les Saturnales', '-217', None, False, 2, False, "En décembre, les Romains festoient, échangent des cadeaux et les esclaves sont servis par leurs maîtres.", wp('Saturnales')),
    (20304, FE, 'Hanoukka', '-164', None, False, 2, False, "Fête des lumières qui rappelle la reconsécration du Temple de Jérusalem.", wp('Hanoucca')),
    (20305, FE, "L'année commence le 1er janvier à Rome", '-153', None, False, 1, False, "Les consuls prennent désormais leurs fonctions le 1er janvier, qui devient le début de l'année.", wp('Jour de l\'an')),
    (20306, FE, 'La date de Pâques', '325', None, False, 2, False, "Le concile de Nicée fixe Pâques au dimanche après la première pleine lune du printemps.", wp('Calcul de la date de Pâques')),
    (20307, FE, 'Noël le 25 décembre', '336', None, False, 3, False, "Première mention à Rome d'une fête de la naissance de Jésus à cette date.", wp('Noël')),
    (20308, FE, 'Premier Aïd el-Fitr', '624', None, False, 2, False, "À Médine, Mahomet fête la fin du jeûne du ramadan.", wp('Aïd el-Fitr')),
    (20309, FE, 'Le hanami', '812', None, True, 1, False, "À la cour impériale japonaise, on admire les cerisiers en fleurs en pique-niquant dessous.", wp('Hanami')),
    (20310, FE, 'La Toussaint le 1er novembre', '835', None, False, 2, False, "La fête de tous les saints est fixée à cette date dans l'Empire carolingien.", wp('Toussaint')),
    (20311, FE, 'La Fête-Dieu', '1264', None, False, 1, False, "Née à Liège, elle est étendue à toute l'Église : processions et reposoirs fleuris.", wp('Fête-Dieu')),
    (20312, FE, 'Le carnaval de Nice', '1294', None, False, 1, False, "Première mention d'un carnaval à Nice ; les corsos fleuris viendront au XIXe siècle.", wp('Carnaval de Nice')),
    (20313, FE, 'Le carnaval de Venise', '1296', None, False, 2, False, "Le Sénat déclare jour férié la veille du carême ; masques et costumes envahissent la ville.", wp('Carnaval de Venise')),
    (20314, FE, 'La Saint-Valentin des amoureux', '1382', None, True, 2, False, "Un poème de Chaucer relie pour la première fois la Saint-Valentin aux couples d'oiseaux et aux amoureux.", wp('Saint-Valentin')),
    (20315, FE, 'Le sapin de Noël', '1521', None, False, 2, False, "Un registre de Sélestat, en Alsace, mentionne des arbres coupés pour Noël.", wp('Sapin de Noël')),
    (20316, FE, 'Le muguet du 1er mai', '1561', None, False, 1, False, "Selon la tradition, Charles IX offre du muguet porte-bonheur aux dames de la cour.", wp('Muguet')),
    (20317, FE, 'La nuit de Guy Fawkes', '1605-11-05', None, False, 1, False, "Les Anglais fêtent par des feux l'échec d'un complot contre le Parlement.", wp('Guy Fawkes Night')),
    (20318, FE, 'Le premier Thanksgiving', '1621', None, False, 2, False, "Les colons de Plymouth et les Wampanoags partagent un repas de récolte.", wp('Thanksgiving')),
    (20319, FE, 'Défilé de la Saint-Patrick à New York', '1762-03-17', None, False, 1, False, "Des soldats irlandais défilent ; la fête irlandaise devient mondiale.", wp('Saint-Patrick')),
    (20320, FE, "L'Oktoberfest", '1810-10-12', None, False, 2, False, "À Munich, une course de chevaux pour le mariage du prince devient la plus grande fête de la bière.", wp('Oktoberfest')),
    (20321, FE, 'Le Père Noël en traîneau', '1823-12-23', None, False, 2, False, "Le poème « Une visite de saint Nicolas » lui donne son traîneau et ses rennes.", wp('Père Noël')),
    (20322, FE, 'La robe de mariée blanche', '1840-02-10', None, False, 2, False, "La reine Victoria se marie en blanc ; la mode s'impose peu à peu.", wp('Robe de mariée')),
    (20323, FE, 'Première carte de Noël', '1843', None, False, 1, False, "Henry Cole fait imprimer à Londres une carte de vœux illustrée.", wp('Carte de Noël')),
    (20324, FE, "La feria d'avril de Séville", '1847', None, False, 1, False, "Une foire aux bestiaux devient une semaine de fête, de flamenco et de casetas.", wp("Feria d'avril")),
    (20325, FE, 'La fête des Lumières de Lyon', '1852-12-08', None, False, 2, False, "Les Lyonnais posent des lampions à leurs fenêtres pour la statue de la Vierge de Fourvière.", wp('Fête des Lumières')),
    (20326, FE, 'Mardi gras à La Nouvelle-Orléans', '1857', None, False, 1, False, "Le premier grand défilé de chars nocturne, par le Krewe of Comus.", wp('Mardi gras de La Nouvelle-Orléans')),
    (20327, FE, 'Les œufs de Pâques en chocolat', '1873', None, False, 1, False, "La chocolaterie anglaise Fry's fabrique les premiers œufs en chocolat.", wp('Œuf de Pâques')),
    (20328, FE, 'Le 14 Juillet, fête nationale', '1880-07-06', None, False, 3, False, "Une loi fait du 14 juillet la fête nationale de la République.", wp('Fête nationale française')),
    (20329, FE, 'Le 1er Mai', '1889-07-20', None, False, 2, False, "À Paris, l'Internationale socialiste fait du 1er mai une journée de lutte ouvrière dans le monde.", wp('Fête du Travail')),
    (20330, FE, 'Happy Birthday', '1893', None, False, 1, False, "Deux institutrices du Kentucky écrivent la mélodie, d'abord pour « Good Morning to All ».", wp('Happy Birthday to You')),
    (20331, FE, 'La boule de Times Square', '1907-12-31', None, False, 1, False, "Une boule lumineuse descend à minuit à New York pour fêter le nouvel an.", wp('Times Square Ball')),
    (20332, FE, "Le calendrier de l'Avent", '1908', None, False, 1, False, "Gerhard Lang en imprime un à Munich ; on y ajoutera des chocolats.", wp("Calendrier de l'Avent")),
    (20333, FE, 'La fête des pères', '1910-06-19', None, False, 1, False, "Première fête des pères, à Spokane, aux États-Unis.", wp('Fête des pères')),
    (20334, FE, 'Journée internationale des femmes', '1910-08', None, False, 2, False, "À Copenhague, Clara Zetkin propose une journée internationale des femmes ; le 8 mars s'imposera.", wp('Journée internationale des droits des femmes')),
    (20335, FE, 'La fête du Printemps chinoise', '1914', None, False, 1, False, "Le nouvel an lunaire prend ce nom quand la Chine adopte le calendrier occidental.", wp('Nouvel An chinois')),
    (20336, FE, 'Le Père Noël en rouge de Coca-Cola', '1931', None, False, 1, False, "Les publicités de Haddon Sundblom imposent l'image d'un Père Noël rond et jovial.", wp('Père Noël')),
    (20337, FE, 'Défilé des écoles de samba à Rio', '1932', None, False, 2, False, "Premier concours des écoles de samba, cœur du carnaval de Rio.", wp('Carnaval de Rio de Janeiro')),
    (20338, FE, 'Les fêtes de Bayonne', '1932', None, False, 1, False, "Créées sur le modèle de Pampelune ; on s'habille en blanc et rouge.", wp('Fêtes de Bayonne')),
    (20339, FE, 'Le retour de l\'Inti Raymi', '1944', None, False, 1, False, "À Cuzco, on recrée la grande fête inca du Soleil au solstice d'hiver austral.", wp('Inti Raymi')),
    (20340, FE, 'La Tomatina', '1945-08', None, False, 1, False, "À Buñol, en Espagne, une bagarre de jeunes avec des tomates devient une bataille géante chaque été.", wp('Tomatina')),
    (20341, FE, 'La fête des mères en France', '1950-05-24', None, False, 2, False, "Une loi en fait une fête officielle, le dernier dimanche de mai.", wp('Fête des mères')),
    (20342, FE, 'Le Black Friday', '1961', None, False, 1, False, "À Philadelphie, le nom désigne la ruée dans les magasins le lendemain de Thanksgiving.", wp('Black Friday')),
    (20343, FE, 'Le carnaval de Notting Hill', '1966', None, False, 1, False, "La communauté caribéenne de Londres crée l'un des plus grands carnavals d'Europe.", wp('Carnaval de Notting Hill')),
    (20344, FE, 'Kwanzaa', '1966-12-26', None, False, 1, False, "Fête afro-américaine créée par Maulana Karenga pour célébrer les racines africaines.", wp('Kwanzaa')),
    (20345, FE, 'Première marche des fiertés', '1970-06-28', None, False, 2, False, "À New York, un an après les émeutes de Stonewall.", wp('Marche des fiertés')),
    (20346, FE, 'Burning Man', '1986-06-22', None, False, 1, False, "Sur une plage de San Francisco, on brûle un homme de bois ; la fête partira dans le désert du Nevada.", wp('Burning Man')),
    (20347, FE, 'Halloween arrive en France', '1997', None, True, 1, False, "Portée par les commerçants, la fête américaine connaît quelques années de grande mode.", wp('Halloween')),
    (20348, FE, 'La fête des voisins', '1999', None, False, 1, False, "Créée dans le 17e arrondissement de Paris, elle se fête aujourd'hui dans des dizaines de pays.", wp('Fête des voisins')),
    (20349, FE, 'Le jour des Morts mexicain', '2003-11-07', None, False, 2, False, "L'Unesco distingue cette fête où l'on accueille les défunts avec autels, fleurs et têtes de mort en sucre.", wp('Jour des morts')),
    (20350, FE, 'Juneteenth, fête fédérale', '2021-06-17', None, False, 1, False, "Les États-Unis font un jour férié du 19 juin, fin de l'esclavage au Texas en 1865.", wp('Juneteenth')),
]

NOUVELLES_FAMILLES_FE = {FE: 'quo'}

PAYS_FE = """
20301 EG|20302 IR|20303 IT|20304 IL|20305 IT|20306 TR|20307 IT|20308 SA|20309 JP|20310 FR|20311 BE|20312 FR|20313 IT
20314 GB|20315 FR|20316 FR|20317 GB|20318 US|20319 US|20320 DE|20321 US|20322 GB|20323 GB|20324 ES|20325 FR|20326 US
20327 GB|20328 FR|20329 FR|20330 US|20331 US|20332 DE|20333 US|20334 DK|20335 CN|20336 US|20337 BR|20338 FR|20339 PE
20340 ES|20341 FR|20342 US|20343 GB|20344 US|20345 US|20346 US|20347 FR|20348 FR|20349 MX|20350 US
"""
