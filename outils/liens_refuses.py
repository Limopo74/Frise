# Liens proposés par la recherche des noms (outils/candidats_liens.py) et refusés après relecture.
# (personne, fiche, raison) : ils ne sont plus proposés.
REFUSES = [
    (1309, 19, "Morris Mini-Minor : la marque, pas le dessinateur Morris"),
    (1309, 20415, "Morris Michtom, inventeur de l'ours en peluche, pas le dessinateur"),
    (6474, 413, "Henri III d'Angleterre, pas le roi de France"),
    (6427, 691, "Henri II d'Angleterre (Thomas Becket), pas le roi de France"),
    (6431, 14604, "L'empereur germanique Henri IV à Canossa, pas le roi de France"),
    (4611, 707, "Sadi Carnot président, pas le physicien"),
    (4729, 725, "Martin Luther King, pas Martin Luther"),
    (4729, 8821, "Martin Luther King, pas Martin Luther"),
    (6320, 733, "Indira Gandhi, pas Gandhi"),
    (1297, 8105, "Eugène Christophe, coureur, pas le dessinateur Christophe"),
    (6440, 4133, "Fauteuil de style Louis XVI, pas le roi"),
    (6445, 1203, "Navire Victoria Luise, pas la reine Victoria"),
    (6445, 19726, "Colonie australienne de Victoria, pas la reine"),
    (8616, 5434, "Cabaret Voltaire de Zurich, pas Voltaire"),
    (224, 11117, "Le Petit Prince, pas le chanteur Prince"),
    (6406, 20029, "Auguste Escoffier, pas l'empereur Auguste"),
    (141, 5422, "Les préraphaélites se réclament des peintres d'avant Raphaël : pas de lien réel"),
    (8532, 16138, "Trophée nommé d'après le roman de Jules Verne : pas de lien avec sa vie"),
    (462, 16237, "L'agresseur se disait admirateur de Graf : un lien laisserait entendre un rôle qu'elle n'a pas eu"),
    # Noms courts (lot 3) :
    (4526, 16, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # André Citroën → Citroën 2 CV
    (4526, 17, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # André Citroën → Citroën DS
    (4040, 32, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Nikola Tesla → Tesla Model Y, n° 1 mondial
    (6116, 54, "Homonyme ou nom cité sans rapport avec la personne"),  # Abraham Lincoln → Lincoln Continental
    (4524, 64, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Ferdinand Porsche → Porsche 911
    (4516, 381, "Parle de la tour Eiffel, pas de l'ingénieur"),  # Gustave Eiffel → Viaduc de Millau
    (579, 610, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Walt Disney → La Petite Sirène (Disney)
    (579, 612, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Walt Disney → La Belle et la Bête (Disney)
    (579, 613, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Walt Disney → Ouverture de Disneyland Paris
    (579, 614, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Walt Disney → Aladdin (Disney)
    (579, 626, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Walt Disney → Zootopie
    (111, 1002, "Homonyme ou nom cité sans rapport avec la personne"),  # Frank Lloyd Wright → Premier vol des frères Wright
    (4533, 1143, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Marcel Dassault → Dassault Rafale
    (579, 1230, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Walt Disney → Disney Magic
    (579, 1250, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Walt Disney → Disney Wish
    (8523, 1368, "Homonyme ou nom cité sans rapport avec la personne"),  # Victor Hugo → Corto Maltese
    (4730, 1381, "Homonyme ou nom cité sans rapport avec la personne"),  # Jean Calvin → Calvin et Hobbes
    (8612, 1381, "Homonyme ou nom cité sans rapport avec la personne"),  # Thomas Hobbes → Calvin et Hobbes
    (5718, 1396, "Homonyme ou nom cité sans rapport avec la personne"),  # Henry Hudson → Compagnie de la baie d'Hudson
    (4040, 1440, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Nikola Tesla → Tesla
    (6438, 1470, "Homonyme ou nom cité sans rapport avec la personne"),  # Marie-Thérèse d'Autriche → Faillite de la Creditanstalt
    (4036, 1529, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → Découverte du VIH
    (14806, 1552, "Homonyme ou nom cité sans rapport avec la personne"),  # Nadia Boulanger → Crise boulangiste
    (101, 4010, "Homonyme ou nom cité sans rapport avec la personne"),  # Ange-Jacques Gabriel → Le thermomètre à mercure
    (7306, 4104, "Homonyme ou nom cité sans rapport avec la personne"),  # Gustave Le Gray → Table E1027 d'Eileen Gray
    (4541, 4217, "Homonyme ou nom cité sans rapport avec la personne"),  # Wernher von Braun → Électrophone Braun SK 4
    (4541, 4230, "Homonyme ou nom cité sans rapport avec la personne"),  # Wernher von Braun → Calculatrice Braun ET 66
    (14407, 4230, "Homonyme ou nom cité sans rapport avec la personne"),  # Marlene Dietrich → Calculatrice Braun ET 66
    (4524, 4407, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Ferdinand Porsche → Porsche 356
    (12703, 4411, "Homonyme ou nom cité sans rapport avec la personne"),  # Berty Albrecht → BMW 507
    (4526, 4425, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # André Citroën → Citroën SM
    (4525, 4430, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Louis Renault → Renault 5 Turbo
    (4524, 4435, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Ferdinand Porsche → Porsche 959
    (4524, 4445, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Ferdinand Porsche → Porsche Carrera GT
    (4528, 4446, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Ettore Bugatti → Bugatti Veyron
    (4040, 4447, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Nikola Tesla → Tesla Roadster
    (4528, 4449, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Ettore Bugatti → Bugatti Chiron
    (4709, 4717, "Homonyme ou nom cité sans rapport avec la personne"),  # Ashoka diffuse le bouddhisme → Le bouddhisme arrive au Japon
    (14413, 4822, "Homonyme ou nom cité sans rapport avec la personne"),  # Lino Ventura → Hamilton Ventura, première montre électrique
    (7147, 4830, "Homonyme ou nom cité sans rapport avec la personne"),  # Alexander McQueen → Heuer Monaco
    (4516, 4916, "Parle de la tour Eiffel, pas de l'ingénieur"),  # Gustave Eiffel → Dangereusement vôtre
    (5214, 4917, "Homonyme ou nom cité sans rapport avec la personne"),  # John Dalton → Tuer n'est pas jouer
    (5214, 4918, "Homonyme ou nom cité sans rapport avec la personne"),  # John Dalton → Permis de tuer
    (5219, 5003, "Homonyme ou nom cité sans rapport avec la personne"),  # Niels Henrik Abel → Napoléon
    (200, 5012, "Homonyme ou nom cité sans rapport avec la personne"),  # Nina Simone → Les Diaboliques
    (15223, 5025, "Homonyme ou nom cité sans rapport avec la personne"),  # John Cage → La Cage aux folles
    (15413, 5108, "Homonyme ou nom cité sans rapport avec la personne"),  # Jim Clark → Autant en emporte le vent
    (14215, 5110, "Homonyme ou nom cité sans rapport avec la personne"),  # Ingmar Bergman → Casablanca
    (14422, 5112, "Homonyme ou nom cité sans rapport avec la personne"),  # Grace Kelly → Chantons sous la pluie
    (5732, 5119, "Homonyme ou nom cité sans rapport avec la personne"),  # Henry Morton Stanley → 2001, l'Odyssée de l'espace
    (5739, 5127, "Homonyme ou nom cité sans rapport avec la personne"),  # Robert Falcon Scott → Blade Runner
    (126, 5130, "Homonyme ou nom cité sans rapport avec la personne"),  # Norman Foster → Le Silence des agneaux
    (5605, 5133, "Homonyme ou nom cité sans rapport avec la personne"),  # Julia Margaret Cameron → Titanic
    (5605, 5137, "Homonyme ou nom cité sans rapport avec la personne"),  # Julia Margaret Cameron → Avatar
    (15215, 5305, "Homonyme ou nom cité sans rapport avec la personne"),  # Richard Strauss → Le jean breveté
    (4730, 5327, "Homonyme ou nom cité sans rapport avec la personne"),  # Jean Calvin → Le minimalisme des années 1990
    (7312, 5327, "Homonyme ou nom cité sans rapport avec la personne"),  # August Sander → Le minimalisme des années 1990
    (8618, 5420, "Homonyme ou nom cité sans rapport avec la personne"),  # Jean-Jacques Rousseau → L'école de Barbizon
    (15125, 5432, "Homonyme ou nom cité sans rapport avec la personne"),  # Sonia Delaunay → La naissance de l'abstraction
    (6019, 5526, "Homonyme ou nom cité sans rapport avec la personne"),  # Georges Pompidou → L'architecture high-tech
    (14312, 5929, "Homonyme ou nom cité sans rapport avec la personne"),  # Horatio Nelson → Procès de Rivonia
    (7128, 8112, "Homonyme ou nom cité sans rapport avec la personne"),  # Yves Saint Laurent → Le Tour à huit secondes
    (9629, 10114, "Homonyme ou nom cité sans rapport avec la personne"),  # Chéri Samba → La bossa nova
    (6496, 10313, "Homonyme ou nom cité sans rapport avec la personne"),  # Charles III le Simple → Première mention de Moscou
    (4510, 11105, "Homonyme ou nom cité sans rapport avec la personne"),  # Marc Seguin → La Chèvre de monsieur Seguin
    (21331, 11124, "Homonyme ou nom cité sans rapport avec la personne"),  # James Hargreaves → Monsieur Madame
    (8624, 11220, "Homonyme ou nom cité sans rapport avec la personne"),  # Auguste Comte → Le Comte de Monte-Cristo
    (8512, 11229, "Homonyme ou nom cité sans rapport avec la personne"),  # William Shakespeare → Ulysse de Joyce
    (21342, 12313, "Homonyme ou nom cité sans rapport avec la personne"),  # Emile Berliner → « Ich bin ein Berliner »
    (579, 13014, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Walt Disney → Le Roi lion (comédie musicale)
    (5732, 13311, "Homonyme ou nom cité sans rapport avec la personne"),  # Henry Morton Stanley → Premier Ballon d'or
    (5721, 13502, "Homonyme ou nom cité sans rapport avec la personne"),  # Cavelier de La Salle → Inauguration du Cirque Napoléon
    (238, 13701, "Homonyme ou nom cité sans rapport avec la personne"),  # Django Reinhardt → Premier festival de Salzbourg
    (5219, 13807, "Homonyme ou nom cité sans rapport avec la personne"),  # Niels Henrik Abel → Échange de Glienicke
    (14202, 13912, "Homonyme ou nom cité sans rapport avec la personne"),  # Louis Lumière → Les boat people
    (15215, 14808, "Homonyme ou nom cité sans rapport avec la personne"),  # Richard Strauss → Premier concert du Nouvel An à Vienne
    (7428, 16124, "Homonyme ou nom cité sans rapport avec la personne"),  # Isabella Bird → La Dream Team
    (7039, 16214, "Homonyme ou nom cité sans rapport avec la personne"),  # Robert Koch → Le 400 m de Marita Koch
    (444, 16228, "Homonyme ou nom cité sans rapport avec la personne"),  # Eddy Merckx → La triple couronne de Pogačar
    (4036, 9340, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → Première médaille Fields
    (15724, 9420, "Homonyme ou nom cité sans rapport avec la personne"),  # Guru Gobind Singh → Jantar Mantar de Jaipur
    (6127, 9439, "Homonyme ou nom cité sans rapport avec la personne"),  # Woodrow Wilson → Le fond diffus cosmologique
    (4036, 9444, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → Première exoplanète
    (137, 9534, "Homonyme ou nom cité sans rapport avec la personne"),  # Jérôme Bosch → Synthèse de l'ammoniac
    (4036, 9544, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → Les fullerènes
    (4036, 9548, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → Le graphène
    (16016, 9721, "Homonyme ou nom cité sans rapport avec la personne"),  # Louis II de Bavière → Découverte de l'archéoptéryx
    (581, 9732, "Homonyme ou nom cité sans rapport avec la personne"),  # Tex Avery → L'ADN porte l'hérédité
    (4036, 9733, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → Barbara McClintock et les gènes sauteurs
    (4036, 9737, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → L'opéron de Jacob et Monod
    (15321, 9740, "Homonyme ou nom cité sans rapport avec la personne"),  # Leonard Cohen → Premier ADN recombinant
    (4036, 9747, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → Cellules souches de Yamanaka
    (4036, 9748, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → Génome de Néandertal
    (15618, 9749, "Homonyme ou nom cité sans rapport avec la personne"),  # Sœur Emmanuelle → Les ciseaux génétiques CRISPR
    (4036, 9943, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → Découverte du virus de l'hépatite C
    (13605, 19039, "Homonyme ou nom cité sans rapport avec la personne"),  # Lenny Bruce → Carte des fonds de l'Atlantique
    (4516, 19136, "Parle de la tour Eiffel, pas de l'ingénieur"),  # Gustave Eiffel → Le signal horaire de la tour Eiffel
    (5723, 19212, "Homonyme ou nom cité sans rapport avec la personne"),  # James Cook → Le premier voyage organisé
    (6016, 19326, "Homonyme ou nom cité sans rapport avec la personne"),  # Vincent Auriol → Une femme passe le mur du son
    (12803, 19413, "Homonyme ou nom cité sans rapport avec la personne"),  # Francis Drake → Le puits de Drake
    (4516, 19525, "Parle de la tour Eiffel, pas de l'ingénieur"),  # Gustave Eiffel → Radio Tour Eiffel
    (7428, 19531, "Homonyme ou nom cité sans rapport avec la personne"),  # Isabella Bird → Early Bird
    (4036, 19532, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → La fibre optique
    (4036, 19845, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → La Grameen Bank
    (4036, 19926, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → Les rayons X
    (21522, 19939, "Homonyme ou nom cité sans rapport avec la personne"),  # Mary Anderson → L'antimatière
    (4036, 19940, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → La radioactivité artificielle
    (128, 20039, "Homonyme ou nom cité sans rapport avec la personne"),  # Tadao Ando → Les nouilles instantanées
    (433, 20425, "Homonyme ou nom cité sans rapport avec la personne"),  # Babe Ruth → La poupée Barbie
    (108, 20730, "Homonyme ou nom cité sans rapport avec la personne"),  # Louis Sullivan → Le sachet de thé
    (6118, 20733, "Homonyme ou nom cité sans rapport avec la personne"),  # Ulysses S. Grant → Les lunettes de soleil
    (4036, 21323, "Prix Nobel cité, pas Alfred Nobel"),  # Alfred Nobel → La LED bleue
    (4525, 21404, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Louis Renault → La Renault 4CV
    (21349, 21405, "Homonyme ou nom cité sans rapport avec la personne"),  # Edwin Land → Le Land Rover
    (4525, 21407, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Louis Renault → La Renault 4
    (137, 21411, "Homonyme ou nom cité sans rapport avec la personne"),  # Jérôme Bosch → L'ABS
    (4525, 21413, "Marque ou studio qui porte son nom, sans lui (après sa mort ou par d'autres)"),  # Louis Renault → La Renault Espace
    (15601, 21425, "Homonyme ou nom cité sans rapport avec la personne"),  # Patrick d'Irlande → Amelia Earhart traverse l'Atlantique seule
    (5718, 21431, "Homonyme ou nom cité sans rapport avec la personne"),  # Henry Hudson → L'amerrissage sur l'Hudson
    (5619, 21508, "Homonyme ou nom cité sans rapport avec la personne"),  # Dorothea Lange → Lange 1
    # Lot 8
    (1224, 15528, "Responsabilité non établie : détournement mené par le FLP d'Abou Abbas"),  # Achille Lauro → Arafat
    (410, 4601, "Légende non établie : l'expérience de Galilée à la tour n'est pas prouvée"),  # Tour de Pise → Galilée
    (4208, 20726, "La Moka ne fait pas d'expresso : simple parenté de café"),  # Moka → machine à expresso
    (225, 223, "Même année de naissance seulement"),  # Madonna → Michael Jackson
    (9545, 9542, "Deux catastrophes chimiques sans rapport entre elles"),  # Bhopal → Seveso
    (6346, 6333, "Comparaison, pas un lien"),  # Xi Jinping → Mao
    (20418, 1468, "Coïncidence de date"),  # Monopoly → Grande Dépression
    (333, 9801, "Fiche carrefour, lien trop vague"),  # Stonehenge → révolution néolithique
    # Lot 9
    (20303, 20307, "Origine de Noël dans les Saturnales discutée par les historiens"),  # Saturnales → Noël
    (20841, 8703, "Même thème seulement : deux programmes spatiaux différents"),  # Félicette → Laïka
    (20429, 3023, "Fiche carrefour déjà chargée"),  # Fischer-Spassky → Guerre froide
    (20037, 3021, "Fiche carrefour déjà chargée"),  # Tickets de rationnement → Seconde Guerre mondiale
    # Lot 10
    (4826, 4445, "Même nom pris à la Carrera Panamericana, sans autre lien"),  # Heuer Carrera → Porsche Carrera GT
    (8920, 10320, "Lien trop vague : la fondation de la ville n'explique pas la catastrophe"),  # Katrina → Fondation de La Nouvelle-Orléans
    (19737, 4311, "Lien indirect : le premier transistor est en germanium"),  # Le silicium monocristallin → Le transistor
    (19721, 19736, "Même ville, Sheffield, sans autre lien"),  # Acier de Huntsman → Acier inoxydable
    (14508, 7447, "Photo prise par Shipton et Ward, pas par Hillary"),  # Empreintes du yéti → Edmund Hillary
    (16117, 3023, "Fiche carrefour déjà chargée"),  # Roswell → Guerre froide
    (20830, 3018, "Fiche carrefour déjà chargée"),  # Chiens guides → Première Guerre mondiale
    (8904, 9806, "Hypothèse discutée : le Laki et la Révolution française"),  # Laki → Révolution française
    (4435, 4524, "Ferdinand Porsche mort en 1951, sans rôle dans la 959"),  # Porsche 959 → Ferdinand Porsche
    (15005, 5909, "Implication de Mme de Montespan non établie"),  # Montespan → Affaire des poisons
    (14114, 10316, "Lien trop vague : un hôtel de 1893 et la fondation de la ville"),  # Château Frontenac → Fondation de Québec
]
