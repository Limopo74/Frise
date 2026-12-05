# Automobile, Aviation et Expositions universelles : 50 repères de plus (famille Techniques).
# Les avions eux-mêmes sont dans Avions civils et Avions militaires ; les voitures de collection dans Belles voitures.
# Sources : Wikipédia en français. Numéros 21401 et suivants.
from urllib.parse import quote

A = 'Automobile'
AV = 'Aviation'
EX = 'Expositions universelles'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_AAE = [
    # Automobile
    (21401, A, 'Premier Salon de l\'automobile à Paris', '1898-06-15', None, False, 2, False, "L'Automobile Club de France expose aux Tuileries des voitures qui ont dû faire l'aller-retour Paris–Versailles pour être admises. L'ancêtre du Mondial de l'Auto.", wp("Mondial de l'automobile de Paris")),
    (21402, A, 'La Milan–Varese, autoroute à péage', '1924-09-21', None, False, 2, False, "Le roi d'Italie inaugure le premier tronçon de l'autoroute des Lacs, souvent présentée comme la première autoroute du monde ; l'AVUS de Berlin, ouverte en 1921, lui dispute le titre.", wp('Autoroute des Lacs A8')),
    (21403, A, 'La Jeep Willys', '1941', None, False, 2, False, "Petit tout-terrain de l'armée américaine, fabriqué à plus de 600 000 exemplaires pendant la guerre.", wp('Willys MB')),
    (21404, A, 'La Renault 4CV', '1946-10-03', None, False, 2, False, "Présentée au Salon de Paris : la première voiture française produite à plus d'un million d'exemplaires.", wp('Renault 4CV')),
    (21405, A, 'Le Land Rover', '1948-04-30', None, False, 1, False, "Présenté au salon d'Amsterdam : un tout-terrain anglais en aluminium, pensé pour les fermes.", wp('Land Rover Series')),
    (21406, A, 'La Trabant', '1957-11-07', None, False, 1, False, "Petite voiture d'Allemagne de l'Est à carrosserie en plastique. Elle traverse la frontière en 1989, à la chute du Mur.", wp('Trabant')),
    (21407, A, 'La Renault 4', '1961-10', None, False, 2, False, "La « 4L » est présentée au Salon de Paris ; plus de 8 millions d'exemplaires jusqu'en 1992.", wp('Renault 4')),
    (21408, A, '« Unsafe at Any Speed » de Ralph Nader', '1965-11', None, False, 1, False, "Le livre accuse les constructeurs de négliger la sécurité. Les États-Unis créent l'année suivante leurs premières normes de sécurité automobile.", wp('Unsafe at Any Speed')),
    (21409, A, 'La Lada', '1970', None, False, 1, False, "Première voiture de l'usine soviétique de Togliatti, dérivée de la Fiat 124.", wp('VAZ-2101')),
    (21410, A, 'Le boulevard périphérique de Paris est achevé', '1973-04-25', None, False, 2, False, "Le dernier tronçon est inauguré : 35 km autour de Paris, à la place des anciennes fortifications.", wp('Boulevard périphérique de Paris')),
    (21411, A, "L'ABS", '1978', None, False, 2, False, "Le freinage qui empêche les roues de se bloquer, mis au point avec Bosch, est proposé en option sur la Mercedes Classe S.", wp("Système d'antiblocage des roues")),
    (21412, A, "L'airbag", '1981', None, False, 2, False, "Mercedes propose un coussin gonflable pour le conducteur sur sa Classe S.", wp('Coussin gonflable de sécurité')),
    (21413, A, 'La Renault Espace', '1984', None, False, 2, False, "Conçue avec Matra : le premier grand monospace européen.", wp('Renault Espace')),
    (21414, A, 'Contrôle technique obligatoire', '1992-01-01', None, False, 1, False, "En France, les voitures de plus de 5 ans doivent passer un contrôle tous les deux ans.", wp('Contrôle technique en France')),
    (21415, A, 'Premier radar automatique en France', '2003-10-27', None, False, 2, False, "À La Ville-du-Bois, dans l'Essonne : les excès de vitesse sont verbalisés sans policier.", wp('Contrôle automatisé de la vitesse en France')),
    (21416, A, 'La Nissan Leaf', '2010-12', None, False, 1, False, "Une des premières voitures électriques fabriquées en grande série.", wp('Nissan Leaf')),
    (21417, A, 'Le scandale du diesel Volkswagen', '2015-09-18', None, False, 2, False, "L'agence américaine de l'environnement révèle un logiciel qui truque les tests de pollution de millions de voitures.", wp('Affaire Volkswagen')),
    (21418, A, '80 km/h sur les routes', '2018-07-01', None, False, 1, False, "La vitesse passe de 90 à 80 km/h sur les routes sans séparateur. Dès 2019, les départements peuvent revenir à 90.", wp('Limitation de vitesse à 80 km/h en France')),

    # Aviation
    (21419, AV, 'Jorge Chávez franchit les Alpes', '1910-09-23', None, False, 2, False, "Le pilote péruvien passe le Simplon en avion, mais s'écrase à l'arrivée à Domodossola et meurt quatre jours plus tard.", wp('Jorge Chávez aviateur')),
    (21420, AV, 'Premier courrier officiel par avion', '1911-02-18', None, False, 1, False, "En Inde, le Français Henri Pequet transporte des milliers de lettres sur une dizaine de kilomètres, près d'Allahabad.", wp('Henri Pequet')),
    (21421, AV, 'Adrienne Bolland franchit les Andes', '1921-04-01', None, False, 2, False, "Elle relie l'Argentine au Chili par-dessus la cordillère, une première pour une femme.", wp('Adrienne Bolland')),
    (21422, AV, 'Premier ravitaillement en vol', '1923-06-27', None, False, 1, False, "Au-dessus de la Californie, un avion de l'armée américaine en ravitaille un autre par un tuyau.", wp('Ravitaillement en vol')),
    (21423, AV, 'Première hôtesse de l\'air', '1930-05-15', None, False, 1, False, "L'infirmière Ellen Church accueille les passagers d'un vol entre San Francisco et Cheyenne.", wp('Ellen Church')),
    (21424, AV, "Mermoz traverse l'Atlantique Sud", '1930-05-12', None, False, 2, False, "En hydravion, de Saint-Louis du Sénégal à Natal au Brésil, avec le courrier de l'Aéropostale.", wp('Jean Mermoz')),
    (21425, AV, "Amelia Earhart traverse l'Atlantique seule", '1932-05-20', None, False, 2, False, "Partie de Terre-Neuve, elle se pose dans un champ d'Irlande du Nord : la première femme à le faire en solitaire.", wp('Amelia Earhart')),
    (21426, AV, 'Wiley Post fait le tour du monde seul', '1933-07-15', None, False, 1, False, "Le premier tour du monde en avion en solitaire, bouclé en moins de huit jours.", wp('Wiley Post')),
    (21427, AV, 'Disparition de Saint-Exupéry', '1944-07-31', None, False, 2, False, "Parti en reconnaissance, il ne revient pas. Les restes de son avion sont retrouvés au large de Marseille et identifiés en 2004.", wp('Antoine de Saint-Exupéry')),
    (21428, AV, 'Assaut du vol Air France à Marignane', '1994-12-26', None, False, 2, False, "Le GIGN libère les passagers d'un avion détourné à Alger par le GIA ; les quatre pirates de l'air sont tués.", wp("Prise d'otages du vol Air France 8969")),
    (21429, AV, 'Premier vol easyJet', '1995-11-10', None, False, 1, False, "Entre Londres-Luton et Glasgow : les compagnies à bas prix gagnent l'Europe.", wp('EasyJet')),
    (21430, AV, "Ciel ouvert dans l'Union européenne", '1997-04-01', None, False, 1, False, "Une compagnie européenne peut désormais voler à l'intérieur de n'importe quel pays de l'Union.", wp('Ciel unique européen')),
    (21431, AV, "L'amerrissage sur l'Hudson", '2009-01-15', None, False, 2, False, "Après une collision avec des oiseaux, le commandant Sullenberger pose son Airbus sur le fleuve à New York : les 155 personnes à bord survivent.", wp("Vol US Airways 1549")),
    (21432, AV, 'Le vol MH17 abattu', '2014-07-17', None, False, 2, False, "Un Boeing de Malaysia Airlines s'écrase dans l'est de l'Ukraine : 298 morts. L'enquête internationale conclut à un missile Buk venu de Russie.", wp('Vol Malaysia Airlines 17')),
    (21433, AV, 'Le crash de la Germanwings', '2015-03-24', None, False, 2, False, "Le copilote précipite volontairement l'avion dans les Alpes-de-Haute-Provence : 150 morts.", wp('Vol Germanwings 9525')),

    # Expositions universelles
    (21434, EX, 'Exposition internationale de Melbourne 1880', '1880-10-01', None, False, 1, False, "La première exposition universelle en Australie ; son palais, le Royal Exhibition Building, est classé par l'UNESCO.", wp('Royal Exhibition Building')),
    (21435, EX, 'Exposition de La Nouvelle-Orléans 1884', '1884-12', None, False, 1, False, "Exposition du centenaire du coton, dans une ville qui vit du port et des plantations.", wp('World Cotton Centennial')),
    (21436, EX, 'Exposition universelle d\'Anvers 1885', '1885-05-02', None, False, 1, False, "La première grande exposition de Belgique, ouverte par Léopold II, avec une section sur le Congo.", wp("Exposition universelle d'Anvers de 1885")),
    (21437, EX, 'Exposition internationale d\'Anvers 1894', '1894-05-05', None, False, 1, False, "Sur le même site qu'en 1885 ; trois millions de visites.", wp("Exposition internationale d'Anvers de 1894")),
    (21438, EX, 'Exposition du millénaire de Budapest 1896', '1896-05', None, False, 1, False, "La Hongrie fête les mille ans de l'arrivée des Magyars ; le métro de Budapest ouvre pour l'occasion.", wp('Exposition du millénaire Budapest 1896')),
    (21439, EX, 'Exposition universelle de Bruxelles 1910', '1910-04-23', None, False, 1, False, "Treize millions de visites ; un incendie y détruit plusieurs pavillons, dont celui du Royaume-Uni.", wp('Exposition universelle de 1910')),
    (21440, EX, 'Exposition universelle de Gand 1913', '1913-04', None, False, 1, False, "La dernière grande exposition avant la guerre ; la gare de Gand-Saint-Pierre est construite pour elle.", wp('Exposition universelle de 1913')),
    (21441, EX, 'Exposition des arts décoratifs, Paris 1925', '1925-04-28', None, False, 3, False, "Elle donne son nom au style Art déco. Le pavillon de l'Esprit nouveau de Le Corbusier y fait scandale.", wp('Exposition internationale des arts décoratifs et industriels modernes')),
    (21442, EX, 'Exposition ibéro-américaine de Séville 1929', '1929-05-09', None, False, 1, False, "L'Espagne y reçoit ses anciennes colonies d'Amérique ; il en reste la place d'Espagne de Séville.", wp('Exposition ibéro-américaine de 1929')),
    (21443, EX, 'Exposition internationale de Barcelone 1929', '1929-05', None, False, 2, False, "Sur la colline de Montjuïc. Le pavillon allemand de Mies van der Rohe devient un modèle de l'architecture moderne.", wp('Exposition internationale de 1929')),
    (21444, EX, 'Exposition coloniale de Paris 1931', '1931-05-06', None, False, 2, False, "Au bois de Vincennes, la France montre son empire, avec des « villages » où sont exposés des habitants des colonies. Le palais de la Porte Dorée en reste.", wp('Exposition coloniale internationale de 1931')),
    (21445, EX, 'Exposition universelle de Bruxelles 1935', '1935-04', None, False, 1, False, "Au Heysel, où est construit pour elle le Grand Palais des expositions.", wp('Exposition universelle de 1935')),
    (21446, EX, 'Exposition de Knoxville 1982', '1982-05-01', None, False, 1, False, "Sur le thème de l'énergie ; sa tour en boule dorée, la Sunsphere, domine toujours la ville.", wp('Exposition internationale de 1982')),
    (21447, EX, 'Expo 88 de Brisbane', '1988-04-30', None, False, 1, False, "Ouverte par la reine Élisabeth II ; elle transforme les quais de Brisbane en parc.", wp('Expo 88')),
    (21448, EX, 'Expo 93 de Daejeon', '1993-08-07', None, False, 1, False, "Plus de cent pays en Corée du Sud ; le site devient un parc scientifique.", wp('Expo 1993')),
    (21449, EX, 'Expo 2012 de Yeosu', '2012-05-12', None, False, 1, False, "En Corée du Sud, sur le thème des océans et des côtes.", wp('Exposition internationale de 2012')),
    (21450, EX, "Expo 2017 d'Astana", '2017-06-10', None, False, 1, False, "Au Kazakhstan, sur l'énergie du futur ; le pavillon du Kazakhstan est une sphère de verre de 80 mètres.", wp('Exposition internationale de 2017')),
]
