# Deux nouvelles rubriques : Chefs-d'œuvre de la sculpture (art) et Grandes chansons du monde (let).
# Œuvres de sculpteurs, chanteurs et groupes restés sans lien. Sources : recherche Wikipédia en français.
# Numéros 22157 et suivants. Liens : lot 21.
from urllib.parse import quote

SCU = "Chefs-d'œuvre de la sculpture"
CMO = 'Grandes chansons du monde'
NOUVELLES_FAMILLES_SCU = {SCU: 'art', CMO: 'let'}


def rech(terme):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(terme)


LOT_SCU = [
    (22157, "Chefs-d'œuvre de la sculpture", "L'Aphrodite de Cnide", '-360', None, True, 2, False, 'Praxitèle sculpte la première grande statue de déesse entièrement nue ; on ne la connaît que par des copies romaines. Date approximative.', rech("L'Aphrodite de Cnide")),
    (22158, "Chefs-d'œuvre de la sculpture", 'Le retable de Veit Stoss', '1489', None, False, 1, False, 'Immense retable de bois peint de la basilique Notre-Dame de Cracovie, sculpté pendant douze ans.', rech('Le retable de Veit Stoss')),
    (22159, "Chefs-d'œuvre de la sculpture", 'La fontaine des Innocents', '1549', None, False, 1, False, 'Fontaine Renaissance de Paris, aux nymphes sculptées par Jean Goujon.', rech('La fontaine des Innocents')),
    (22160, "Chefs-d'œuvre de la sculpture", 'La Pietà de Michel-Ange', '1499', None, True, 3, False, 'La Vierge tenant le Christ mort, à Saint-Pierre de Rome ; seule œuvre signée de Michel-Ange. Date approximative.', rech('La Pietà de Michel-Ange')),
    (22161, "Chefs-d'œuvre de la sculpture", 'Le David de Michel-Ange', '1504-09-08', None, False, 3, False, 'Statue de marbre de plus de cinq mètres, installée devant le Palazzo Vecchio de Florence.', rech('Le David de Michel-Ange')),
    (22162, "Chefs-d'œuvre de la sculpture", "L'Extase de sainte Thérèse", '1652', None, False, 2, False, 'Groupe de marbre du Bernin dans une chapelle romaine, mis en scène comme un théâtre.', rech("L'Extase de sainte Thérèse")),
    (22163, "Chefs-d'œuvre de la sculpture", 'Le Penseur', '1880', None, False, 3, False, "Conçu par Rodin pour surmonter la Porte de l'Enfer, puis agrandi et fondu en bronze en 1904.", rech('Le Penseur')),
    (22164, "Chefs-d'œuvre de la sculpture", 'La Valse de Camille Claudel', '1893', None, True, 1, False, "Un couple de danseurs emporté par le mouvement. Date approximative, l'œuvre ayant plusieurs versions.", rech('La Valse de Camille Claudel')),
    (22165, "Chefs-d'œuvre de la sculpture", 'Les Bourgeois de Calais', '1895-06-03', None, False, 2, False, 'Six notables prêts à se sacrifier pendant la guerre de Cent Ans, inaugurés à Calais.', rech('Les Bourgeois de Calais')),
    (22166, "Chefs-d'œuvre de la sculpture", 'La Méditerranée de Maillol', '1905', None, False, 1, False, "Femme assise, pensive, exposée en plâtre au Salon d'automne.", rech('La Méditerranée de Maillol')),
    (22167, "Chefs-d'œuvre de la sculpture", 'La Colonne sans fin', '1938', None, False, 2, False, 'Colonne de modules en fonte de près de trente mètres, à Târgu Jiu, en Roumanie.', rech('La Colonne sans fin')),
    (22168, "Chefs-d'œuvre de la sculpture", 'The Harp', '1939', None, False, 1, False, "Grande sculpture d'Augusta Savage pour l'Exposition universelle de New York, détruite après l'exposition.", rech('The Harp')),
    (22169, "Chefs-d'œuvre de la sculpture", "L'Orage de Germaine Richier", '1948', None, False, 1, False, 'Grand homme de bronze à la peau ravinée.', rech("L'Orage de Germaine Richier")),
    (22170, "Chefs-d'œuvre de la sculpture", "La Figure couchée de l'Unesco", '1958', None, False, 1, False, "Grande figure de travertin d'Henry Moore devant le siège de l'Unesco à Paris.", rech("La Figure couchée de l'Unesco")),
    (22171, "Chefs-d'œuvre de la sculpture", "L'Homme qui marche", '1960', None, False, 2, False, "Bronze de Giacometti ; en 2010, l'une des sculptures les plus chères jamais vendues.", rech("L'Homme qui marche")),
    (22172, "Chefs-d'œuvre de la sculpture", 'Single Form', '1964', None, False, 1, False, 'Grand bronze de Barbara Hepworth devant le siège des Nations unies à New York, en mémoire de Dag Hammarskjöld.', rech('Single Form')),
    (22173, "Chefs-d'œuvre de la sculpture", 'Flamingo', '1974-10-25', None, False, 1, False, "Stabile rouge de seize mètres d'Alexander Calder, sur une place de Chicago.", rech('Flamingo')),
    (22174, "Chefs-d'œuvre de la sculpture", 'Maman', '1999', None, False, 2, False, 'Araignée géante de bronze de Louise Bourgeois, exposée à la Tate Modern à son ouverture.', rech('Maman')),
    (22175, "Chefs-d'œuvre de la sculpture", 'Ousmane Sow sur le pont des Arts', '1999-03-20', None, False, 1, False, 'Plus de soixante sculptures géantes exposées en plein air à Paris, vues par des millions de passants.', rech('Ousmane Sow sur le pont des Arts')),
    (22176, "Chefs-d'œuvre de la sculpture", 'La Vénus de Milo', '-150', None, True, 3, False, "Statue grecque découverte en 1820 sur l'île de Milo, au Louvre. Date approximative.", rech('La Vénus de Milo')),
    (22177, "Chefs-d'œuvre de la sculpture", 'La Victoire de Samothrace', '-190', None, True, 3, False, "Déesse ailée posée sur une proue de navire, retrouvée en 1863, en haut de l'escalier Daru du Louvre. Date approximative.", rech('La Victoire de Samothrace')),
    (22178, "Chefs-d'œuvre de la sculpture", 'Le Discobole', '-450', None, True, 2, False, 'Athlète lançant le disque, sculpté en bronze par Myron ; connu par des copies romaines. Date approximative.', rech('Le Discobole')),
    (22179, "Chefs-d'œuvre de la sculpture", 'Le groupe du Laocoon', '-40', None, True, 2, False, 'Un prêtre troyen et ses fils étouffés par des serpents ; retrouvé à Rome en 1506 sous les yeux de Michel-Ange. Date approximative.', rech('Le groupe du Laocoon')),
    (22180, "Chefs-d'œuvre de la sculpture", 'Le buste de Néfertiti', '-1345', None, True, 2, False, "Buste peint retrouvé en 1912 dans l'atelier du sculpteur Thoutmôsis, à Amarna. Date approximative.", rech('Le buste de Néfertiti')),
    (22181, "Chefs-d'œuvre de la sculpture", 'La statue équestre de Marc Aurèle', '175', None, True, 2, False, 'Seul grand bronze équestre romain conservé, longtemps cru représenter Constantin. Date approximative.', rech('La statue équestre de Marc Aurèle')),
    (22183, 'Grandes chansons du monde', 'Downhearted Blues', '1923', None, False, 1, False, "Premier disque de Bessie Smith, vendu à des centaines de milliers d'exemplaires.", rech('Downhearted Blues')),
    (22184, 'Grandes chansons du monde', 'Mona Lisa', '1950', None, False, 1, False, 'Chanson de Nat King Cole, Oscar de la meilleure chanson.', rech('Mona Lisa')),
    (22185, 'Grandes chansons du monde', 'Barco Negro', '1955', None, False, 1, False, 'Fado chanté par Amália Rodrigues dans le film Les Amants du Tage.', rech('Barco Negro')),
    (22186, 'Grandes chansons du monde', 'Aye Mere Watan Ke Logo', '1963-01-27', None, False, 1, False, "Chant pour les soldats morts dans la guerre contre la Chine ; Nehru pleure en l'écoutant.", rech('Aye Mere Watan Ke Logo')),
    (22187, 'Grandes chansons du monde', 'Folsom Prison Blues', '1955-12-15', None, False, 1, False, 'Johnny Cash chante un prisonnier ; il la reprend en concert dans la prison de Folsom en 1968.', rech('Folsom Prison Blues')),
    (22188, 'Grandes chansons du monde', 'A Change Is Gonna Come', '1964', None, False, 2, False, 'Chanson de Sam Cooke devenue un hymne du mouvement des droits civiques.', rech('A Change Is Gonna Come')),
    (22189, 'Grandes chansons du monde', 'Pata Pata', '1967', None, False, 1, False, 'Grand succès mondial de Miriam Makeba.', rech('Pata Pata')),
    (22190, 'Grandes chansons du monde', 'Te recuerdo Amanda', '1969', None, False, 1, False, "Chanson d'amour ouvrière de Víctor Jara.", rech('Te recuerdo Amanda')),
    (22191, 'Grandes chansons du monde', "Say It Loud – I'm Black and I'm Proud", '1968-08', None, False, 1, False, 'James Brown fait chanter la fierté noire à des enfants.', rech("Say It Loud – I'm Black and I'm Proud")),
    (22192, 'Grandes chansons du monde', 'Gracias a la vida', '1966', None, False, 1, False, 'Chanson de la Chilienne Violeta Parra, que Mercedes Sosa fait connaître dans le monde.', rech('Gracias a la vida')),
    (22193, 'Grandes chansons du monde', 'Peggy Sue', '1957', None, False, 1, False, 'Rock de Buddy Holly, rythmé par une batterie roulante.', rech('Peggy Sue')),
    (22194, 'Grandes chansons du monde', "What's Going On", '1971-01-20', None, False, 2, False, 'Marvin Gaye chante contre la guerre du Viêt Nam et la violence.', rech("What's Going On")),
    (22195, 'Grandes chansons du monde', "(Sittin' On) The Dock of the Bay", '1968-01-08', None, False, 1, False, "Sortie un mois après la mort d'Otis Redding, elle devient son plus grand succès.", rech("(Sittin' On) The Dock of the Bay")),
    (22196, 'Grandes chansons du monde', 'Hallelujah', '1984', None, False, 2, False, 'Chanson de Leonard Cohen, passée presque inaperçue avant les reprises de John Cale et de Jeff Buckley.', rech('Hallelujah')),
    (22197, 'Grandes chansons du monde', 'Like a Virgin', '1984', None, False, 1, False, 'Madonna la chante en robe de mariée aux premiers MTV Video Music Awards.', rech('Like a Virgin')),
    (22198, 'Grandes chansons du monde', 'Sodade', '1992', None, False, 1, False, "Morna capverdienne sur l'exil, qui fait connaître Cesária Évora en Europe.", rech('Sodade')),
    (22199, 'Grandes chansons du monde', 'All I Want for Christmas Is You', '1994-10-28', None, False, 1, False, 'Chanson de Noël de Mariah Carey, revenue chaque hiver en tête des ventes.', rech('All I Want for Christmas Is You')),
    (22200, 'Grandes chansons du monde', 'Back to Black', '2006-10-27', None, False, 2, False, "Album d'Amy Winehouse, cinq Grammy Awards.", rech('Back to Black')),
    (22201, 'Grandes chansons du monde', 'Highway to Hell', '1979-07-27', None, False, 1, False, "Dernier album d'AC/DC avec le chanteur Bon Scott.", rech('Highway to Hell')),
]


PAYS_SCU = """
22157 GR|22158 PL|22159 FR|22160 IT|22161 IT|22162 IT|22163 FR|22164 FR|22165 FR|22166 FR|22167 RO|22168 US|22169 FR|22170 FR|22171 CH,FR|22172 US|22173 US|22174 FR,US|22175 FR|22176 GR|22177 GR|22178 GR|22179 IT|22180 EG|22181 IT|22183 US|22184 US|22185 PT|22186 IN|22187 US|22188 US|22189 ZA|22190 CL|22191 US|22192 CL|22193 US|22194 US|22195 US|22196 CA|22197 US|22198 CV|22199 US|22200 GB|22201 AU
"""
