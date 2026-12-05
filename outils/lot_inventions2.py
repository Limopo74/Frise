# Inventions et inventeurs (lot 2) : 25 inventions et 25 inventeurs absents du catalogue.
# Rubriques déjà existantes (famille Techniques). Sources : Wikipédia en français. Numéros 21301 et suivants.
from urllib.parse import quote

IN = 'Inventions'
IV = 'Inventeurs'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français (titre d'article incertain)."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


def wa(titre):
    """Lien vers un article de Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/wiki/' + quote(titre.replace(' ', '_'))


LOT_IN2 = [
    # Inventions
    (21301, IN, 'La navette volante', '1733-05-26', None, False, 2, False, "John Kay la brevète : le tisserand lance la navette d'un coup sec et tisse deux fois plus vite. Les tisserands, eux, cassent ses machines.", wa('Navette volante')),
    (21302, IN, 'La spinning jenny', '1764', None, True, 2, False, "Une roue fait tourner huit fuseaux à la fois : la première machine à filer à plusieurs fils, vers 1764-1765.", wa('Spinning jenny')),
    (21303, IN, 'Le Pyroscaphe', '1783-07-15', None, False, 2, False, "Le bateau à vapeur de Jouffroy d'Abbans remonte la Saône à Lyon pendant un quart d'heure, devant la foule.", wa('Pyroscaphe')),
    (21304, IN, "L'égreneuse à coton", '1794-03-14', None, False, 2, False, "Brevet d'Eli Whitney : la machine sépare les graines de la fibre. Le coton devient rentable, et l'esclavage s'étend dans le Sud américain.", wp('Égreneuse à coton')),
    (21305, IN, 'La lampe de sûreté de Davy', '1815', None, False, 1, False, "Une toile métallique entoure la flamme : le grisou ne s'enflamme plus au contact de la lampe des mineurs.", wp('Lampe de sûreté Davy')),
    (21306, IN, 'La draisienne', '1817-06-12', None, False, 2, False, "Karl Drais roule de Mannheim vers Schwetzingen sur une machine à deux roues sans pédales, poussée avec les pieds.", wa('Draisienne')),
    (21307, IN, 'Le revolver Colt', '1836-02-25', None, False, 1, False, "Samuel Colt brevète aux États-Unis un barillet qui tourne : plusieurs coups sans recharger.", wp('Colt Paterson revolver')),
    (21308, IN, "L'accumulateur au plomb", '1859', None, False, 2, False, "Gaston Planté crée la première pile qu'on peut recharger. Le même principe démarre encore les voitures.", wa('Accumulateur au plomb')),
    (21309, IN, 'Le moteur de Lenoir', '1860-01-24', None, False, 2, False, "Étienne Lenoir brevète un moteur à gaz allumé par une étincelle : le premier moteur à explosion vendu en nombre.", wp('Étienne Lenoir moteur')),
    (21310, IN, 'La machine à écrire', '1868-06-23', None, False, 2, False, "Brevet de Sholes et Glidden. Vendue par Remington à partir de 1874, elle impose le clavier QWERTY.", wa('Machine à écrire')),
    (21311, IN, 'Le fil de fer barbelé', '1874-11-24', None, False, 1, False, "Brevet de Joseph Glidden : il clôt les prairies de l'Ouest américain, puis les tranchées de 1914.", wa('Fil de fer barbelé')),
    (21312, IN, 'Le gramophone', '1887-11-08', None, False, 2, False, "Emile Berliner grave le son sur un disque plat, plus facile à copier que le cylindre d'Edison.", wa('Gramophone')),
    (21313, IN, 'Le pneu de Dunlop', '1888-12-07', None, False, 2, False, "Brevet de John Boyd Dunlop pour un pneu gonflé d'air, fait pour le tricycle de son fils. Robert Thomson avait eu l'idée dès les années 1840.", wp('Pneumatique Dunlop')),
    (21314, IN, "L'appareil Kodak", '1888', None, False, 2, False, "George Eastman vend un appareil chargé de cent vues : « Appuyez sur le bouton, nous faisons le reste ».", wa('Kodak')),
    (21315, IN, 'Le cinématographe', '1895-12-28', None, False, 3, False, "Première séance publique payante des frères Lumière, au Salon indien du Grand Café à Paris.", wa('Cinématographe')),
    (21316, IN, 'La cellophane', '1908', None, False, 1, False, "Jacques Brandenberger cherche une nappe qui ne tache pas et obtient un film transparent. Fabriqué en série à partir de 1912.", wa('Cellophane')),
    (21317, IN, 'La télévision de Baird', '1926-01-26', None, False, 3, False, "John Logie Baird montre à Londres des images animées transmises à distance, devant des membres de la Royal Institution.", wa('Télévision mécanique')),
    (21318, IN, 'Le radar', '1935-02-26', None, False, 2, False, "Près de Daventry, Watson-Watt repère un bombardier grâce aux ondes radio qu'il renvoie. Le radar défendra l'Angleterre en 1940.", wa('Radar')),
    (21319, IN, 'La photocopie', '1938-10-22', None, False, 2, False, "Chester Carlson obtient sa première copie à sec, « 10-22-38 Astoria ». La photocopieuse Xerox naîtra vingt ans plus tard.", wa('Xérographie')),
    (21320, IN, 'Le scaphandre autonome', '1943', None, False, 2, False, "Cousteau et l'ingénieur Émile Gagnan mettent au point le détendeur : on respire sous l'eau sans tuyau relié à la surface.", wa('Scaphandre autonome')),
    (21321, IN, 'Le Polaroid', '1947-02-21', None, False, 2, False, "Edwin Land montre une photo développée en une minute. L'appareil est vendu à partir de 1948.", wp('Photographie instantanée Polaroid')),
    (21322, IN, "L'appareil photo numérique", '1975-12', None, False, 2, False, "Steven Sasson, chez Kodak, prend une photo de 100 × 100 points. Kodak range le prototype par peur pour ses pellicules.", wa('Appareil photographique numérique')),
    (21323, IN, 'La LED bleue', '1993', None, False, 2, False, "Shuji Nakamura la rend assez lumineuse pour faire de la lumière blanche. Nobel en 2014, avec Akasaki et Amano.", wa('Diode électroluminescente')),
    (21324, IN, 'Le code QR', '1994', None, False, 2, False, "Créé chez Denso Wave pour suivre les pièces automobiles ; l'entreprise laisse chacun l'utiliser librement.", wa('Code QR')),
    (21325, IN, 'Le parcmètre', '1935-07-16', None, False, 1, False, "Les premiers parcmètres sont installés à Oklahoma City.", wa('Parcmètre')),

    # Inventeurs
    (21326, IV, "Héron d'Alexandrie", '10', '70', True, 2, True, "Ingénieur grec d'Égypte : éolipyle tourné par la vapeur, automates de théâtre, portes de temple qui s'ouvrent seules.", wa("Héron d'Alexandrie")),
    (21327, IV, 'Cai Lun', '62', '121', True, 2, True, "Eunuque de la cour des Han, à qui la tradition attribue le papier, présenté à l'empereur en 105. Né vers 50-62.", wa('Cai Lun')),
    (21328, IV, 'Bi Sheng', '990', '1051', True, 2, True, "Artisan chinois : vers 1040, il imprime avec des caractères mobiles en argile cuite. On ne le connaît que par un texte de Shen Kuo.", wa('Bi Sheng')),
    (21329, IV, 'Al-Jazari', '1136', '1206', True, 2, True, "Ingénieur de Mésopotamie : son livre décrit horloges à eau, pompes et automates, avec des dessins précis.", wa('Al-Jazari')),
    (21330, IV, 'John Kay', '1704-06-17', '1779', False, 1, True, "Tisserand anglais, inventeur de la navette volante. Ruiné par les procès, il finit sa vie en France ; sa mort, vers 1779, n'est pas datée.", wp('John Kay navette volante')),
    (21331, IV, 'James Hargreaves', '1720', '1778-04-22', True, 1, True, "Tisserand du Lancashire, inventeur de la spinning jenny. Né vers 1720.", wa('James Hargreaves')),
    (21332, IV, 'Richard Arkwright', '1732-12-23', '1792-08-03', False, 2, True, "Barbier devenu industriel : sa machine à filer mue par l'eau fait naître les usines textiles.", wa('Richard Arkwright')),
    (21333, IV, "Claude de Jouffroy d'Abbans", '1751-09-30', '1832-07-18', False, 1, True, "Marquis franc-comtois, il fait naviguer le Pyroscaphe en 1783. Privé de brevet, il meurt oublié.", wp("Jouffroy d'Abbans")),
    (21334, IV, 'Eli Whitney', '1765-12-08', '1825-01-08', False, 1, True, "Inventeur américain de l'égreneuse à coton ; il défend aussi les pièces interchangeables pour fabriquer des fusils.", wa('Eli Whitney')),
    (21335, IV, 'Philippe Lebon', '1767-05-29', '1804-12-02', False, 1, True, "Ingénieur français : sa thermolampe de 1799 éclaire au gaz de bois. Sa mort à 37 ans reste mal connue ; on a parlé d'assassinat.", wa('Philippe Lebon')),
    (21336, IV, 'Karl Drais', '1785-04-29', '1851-12-10', False, 2, True, "Forestier badois, inventeur de la draisienne, ancêtre du vélo. Il meurt pauvre à Karlsruhe.", wa('Karl Drais')),
    (21337, IV, 'Samuel Morse', '1791-04-27', '1872-04-02', False, 2, True, "Peintre américain devenu inventeur : télégraphe électrique et alphabet de points et de traits.", wa('Samuel Morse')),
    (21338, IV, 'Elisha Otis', '1811-08-03', '1861-04-08', False, 2, True, "Inventeur américain du frein de sécurité d'ascenseur : la cabine ne tombe plus si le câble casse.", wa('Elisha Otis')),
    (21339, IV, 'Samuel Colt', '1814-07-19', '1862-01-10', False, 1, True, "Industriel américain, inventeur du revolver à barillet et des grandes usines d'armes.", wa('Samuel Colt')),
    (21340, IV, 'Josephine Cochrane', '1839-03-08', '1913-08-03', False, 2, True, "Américaine, inventrice du lave-vaisselle breveté en 1886. Son entreprise deviendra KitchenAid.", wa('Josephine Cochrane')),
    (21341, IV, 'John Boyd Dunlop', '1840-02-05', '1921-10-23', False, 2, True, "Vétérinaire écossais installé à Belfast, inventeur du pneu gonflable pour vélo.", wa('John Boyd Dunlop')),
    (21342, IV, 'Emile Berliner', '1851-05-20', '1929-08-03', False, 1, True, "Allemand installé aux États-Unis : microphone pour le téléphone, puis gramophone et disque plat.", wa('Emile Berliner')),
    (21343, IV, 'George Eastman', '1854-07-12', '1932-03-14', False, 2, True, "Fondateur de Kodak : pellicule en rouleau et appareil simple qui mettent la photo à la portée de tous.", wa('George Eastman')),
    (21344, IV, 'Guglielmo Marconi', '1874-04-25', '1937-07-20', False, 3, True, "Italien, pionnier de la radio : il envoie un signal à travers l'Atlantique en 1901. Prix Nobel de physique en 1909.", wa('Guglielmo Marconi')),
    (21345, IV, 'Willis Carrier', '1876-11-26', '1950-10-07', False, 1, True, "Ingénieur américain, inventeur de la climatisation moderne, d'abord pour une imprimerie.", wa('Willis Carrier')),
    (21346, IV, 'John Logie Baird', '1888-08-13', '1946-06-14', False, 2, True, "Écossais, il fait en 1926 la première démonstration publique de télévision, puis transmet des images de Londres à New York en 1928.", wa('John Logie Baird')),
    (21347, IV, 'László Bíró', '1899-09-29', '1985-10-24', False, 2, True, "Journaliste hongrois, inventeur du stylo à bille ; réfugié en Argentine, il y meurt.", wa('László Bíró')),
    (21348, IV, 'Chester Carlson', '1906-02-08', '1968-09-19', False, 1, True, "Physicien et juriste américain, inventeur de la photocopie. Il donne l'essentiel de sa fortune.", wa('Chester Carlson')),
    (21349, IV, 'Edwin Land', '1909-05-07', '1991-03-01', False, 2, True, "Fondateur de Polaroid, inventeur de la photo instantanée et des filtres polarisants.", wp('Edwin Land')),
    (21350, IV, 'Shuji Nakamura', '1954-05-22', 'en cours', False, 1, True, "Ingénieur japonais, inventeur de la LED bleue brillante chez Nichia. Prix Nobel de physique 2014.", wa('Shuji Nakamura')),
]
