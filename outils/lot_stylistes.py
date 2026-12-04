# Stylistes et grands couturiers (lot de 50). Sources : Wikipédia en français. Numéros 7101 et suivants.
from urllib.parse import quote

ST = 'Stylistes'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_ST = [
    (7101, ST, 'Rose Bertin', '1747-07-02', '1813-09-22', False, 2, True, "Marchande de modes de Marie-Antoinette, surnommée sa « ministre des Modes ».", wp('Rose Bertin')),
    (7102, ST, 'Charles Frederick Worth', '1825-10-13', '1895-03-10', False, 3, True, "Anglais installé à Paris, il invente la haute couture : défilés sur mannequins, collections, griffe cousue.", wp('Charles Frederick Worth')),
    (7103, ST, 'Jeanne Lanvin', '1867-01-01', '1946-07-06', False, 2, True, "Modiste devenue couturière en habillant sa fille ; sa maison est la plus ancienne encore en activité à Paris.", wp('Jeanne Lanvin')),
    (7104, ST, 'Jeanne Paquin', '1869', '1936', False, 1, True, "L'une des premières femmes à diriger une grande maison de couture, avec des succursales à Londres et Buenos Aires.", wp('Jeanne Paquin')),
    (7105, ST, 'Mariano Fortuny', '1871-05-11', '1949-05-02', False, 1, True, "Espagnol installé à Venise, créateur de la robe Delphos en soie plissée.", wp('Mariano Fortuny y Madrazo')),
    (7106, ST, 'Madeleine Vionnet', '1876-06-22', '1975-03-02', False, 2, True, "Reine de la coupe en biais, qui fait tomber le tissu sur le corps.", wp('Madeleine Vionnet')),
    (7107, ST, 'Paul Poiret', '1879-04-20', '1944-04-30', False, 2, True, "Il libère les femmes du corset et fait entrer l'Orient dans la mode.", wp('Paul Poiret')),
    (7108, ST, 'Nina Ricci', '1883-01-14', '1970-11-29', False, 1, True, "Couturière née à Turin ; son parfum L'Air du temps est l'un des plus vendus.", wp('Nina Ricci')),
    (7109, ST, 'Coco Chanel', '1883-08-19', '1971-01-10', False, 3, True, "Elle invente une élégance simple : jersey, petite robe noire, tailleur en tweed, N° 5.", wp('Coco Chanel')),
    (7110, ST, 'Jean Patou', '1887-09-27', '1936-03-08', False, 1, True, "Il habille Suzanne Lenglen et crée la mode sportive des années 1920.", wp('Jean Patou')),
    (7111, ST, 'Elsa Schiaparelli', '1890-09-10', '1973-11-13', False, 2, True, "Couturière italienne proche des surréalistes : rose « shocking » et chapeau-chaussure avec Dalí.", wp('Elsa Schiaparelli')),
    (7112, ST, 'Cristóbal Balenciaga', '1895-01-21', '1972-03-23', False, 3, True, "Couturier basque espagnol, le « maître » selon Dior ; il sculpte les volumes.", wp('Cristóbal Balenciaga')),
    (7113, ST, 'Madame Grès', '1903-11-30', '1993-11-24', False, 1, True, "Couturière des drapés à l'antique, travaillés directement sur le corps.", wp('Madame Grès')),
    (7114, ST, 'Christian Dior', '1905-01-21', '1957-10-24', False, 3, True, "Son « New Look » de 1947, taille fine et jupe ample, relance la couture parisienne après la guerre.", wp('Christian Dior')),
    (7115, ST, 'Claire McCardell', '1905-05-24', '1958-03-22', False, 1, True, "Américaine qui invente le prêt-à-porter décontracté et pratique.", wp('Claire McCardell')),
    (7116, ST, 'Jacques Fath', '1912-09-06', '1954-11-13', False, 1, True, "Couturier vedette de l'après-guerre, l'un des premiers à lancer une ligne de prêt-à-porter.", wp('Jacques Fath')),
    (7117, ST, 'Pierre Balmain', '1914-05-18', '1982-06-29', False, 1, True, "Couturier de l'élégance « jolie madame », il habille les actrices et la reine de Thaïlande.", wp('Pierre Balmain')),
    (7118, ST, 'Emilio Pucci', '1914-11-20', '1992-11-29', False, 1, True, "Aristocrate florentin aux imprimés colorés et tourbillonnants.", wp('Emilio Pucci')),
    (7119, ST, 'Pierre Cardin', '1922-07-02', '2020-12-29', False, 2, True, "Couturier de l'ère spatiale, pionnier du prêt-à-porter et des licences à son nom.", wp('Pierre Cardin')),
    (7120, ST, 'André Courrèges', '1923-03-09', '2016-01-07', False, 2, True, "Lignes géométriques, blanc et minijupe : la mode des années 1960.", wp('André Courrèges')),
    (7121, ST, 'Hubert de Givenchy', '1927-02-20', '2018-03-10', False, 2, True, "Il habille Audrey Hepburn, dont la petite robe noire de Diamants sur canapé.", wp('Hubert de Givenchy')),
    (7122, ST, 'Mary Quant', '1930-02-11', '2023-04-13', False, 2, True, "Styliste londonienne qui popularise la minijupe.", wp('Mary Quant')),
    (7123, ST, 'Sonia Rykiel', '1930-05-25', '2016-08-25', False, 1, True, "La « reine du tricot », aux rayures et coutures à l'envers.", wp('Sonia Rykiel')),
    (7124, ST, 'Karl Lagerfeld', '1933-09-10', '2019-02-19', False, 3, True, "Allemand à Paris, directeur artistique de Chanel pendant 36 ans et de Fendi pendant plus de 50 ans.", wp('Karl Lagerfeld')),
    (7125, ST, 'Paco Rabanne', '1934-02-18', '2023-02-03', False, 1, True, "Robes en plaques de métal et de plastique assemblées à la pince.", wp('Paco Rabanne')),
    (7126, ST, 'Giorgio Armani', '1934-07-11', '2025-09-04', False, 2, True, "Styliste milanais de la veste souple et des tons neutres.", wp('Giorgio Armani')),
    (7127, ST, 'Azzedine Alaïa', '1935', '2017-11-18', True, 1, True, "Couturier tunisien à Paris, sculpteur des silhouettes moulantes, en dehors du calendrier des défilés.", wp('Azzedine Alaïa')),
    (7128, ST, 'Yves Saint Laurent', '1936-08-01', '2008-06-01', False, 3, True, "Il donne aux femmes le smoking, la saharienne et le tailleur-pantalon.", wp('Yves Saint Laurent')),
    (7129, ST, 'Issey Miyake', '1938-04-22', '2022-08-05', False, 2, True, "Styliste japonais des plissés permanents « Pleats Please ».", wp('Issey Miyake')),
    (7130, ST, 'Kenzo Takada', '1939-02-27', '2020-10-04', False, 1, True, "Premier Japonais à faire carrière à Paris, aux imprimés fleuris et joyeux.", wp('Kenzo Takada')),
    (7131, ST, 'Ralph Lauren', '1939-10-14', 'en cours', False, 2, True, "Américain qui bâtit un empire sur le style chic anglais et le polo.", wp('Ralph Lauren')),
    (7132, ST, 'Vivienne Westwood', '1941-04-08', '2022-12-29', False, 2, True, "Créatrice de la mode punk à Londres, puis grande couturière militante.", wp('Vivienne Westwood')),
    (7133, ST, 'Agnès b.', '1941-11-26', 'en cours', False, 1, True, "Créatrice du gilet à boutons-pression, vêtements simples et intemporels.", wp('Agnès b.')),
    (7134, ST, 'Rei Kawakubo', '1942-10-11', 'en cours', False, 2, True, "Fondatrice de Comme des Garçons ; ses vêtements noirs et déstructurés choquent Paris en 1981.", wp('Rei Kawakubo')),
    (7135, ST, 'Calvin Klein', '1942-11-19', 'en cours', False, 2, True, "Styliste américain du minimalisme, des jeans et des sous-vêtements à son nom.", wp('Calvin Klein (styliste)')),
    (7136, ST, 'Yohji Yamamoto', '1943-10-03', 'en cours', False, 1, True, "Styliste japonais du noir et des coupes amples.", wp('Yohji Yamamoto')),
    (7137, ST, 'Gianni Versace', '1946-12-02', '1997-07-15', False, 2, True, "Styliste italien flamboyant, assassiné devant sa villa de Miami.", wp('Gianni Versace')),
    (7138, ST, 'Diane von Fürstenberg', '1946-12-31', 'en cours', False, 1, True, "Créatrice de la robe portefeuille en jersey, en 1974.", wp('Diane von Fürstenberg')),
    (7139, ST, 'Thierry Mugler', '1948-12-21', '2022-01-23', False, 1, True, "Silhouettes spectaculaires et défilés-spectacles ; parfum Angel.", wp('Thierry Mugler')),
    (7140, ST, 'Miuccia Prada', '1949-05-10', 'en cours', False, 2, True, "Elle transforme la maroquinerie familiale en grande maison, avec le sac en nylon noir.", wp('Miuccia Prada')),
    (7141, ST, 'Christian Lacroix', '1951-05-16', 'en cours', False, 1, True, "Couturier arlésien aux couleurs et aux tissus foisonnants.", wp('Christian Lacroix')),
    (7142, ST, 'Jean Paul Gaultier', '1952-04-24', 'en cours', False, 2, True, "L'« enfant terrible » de la mode : marinière, jupes pour hommes, corset conique de Madonna.", wp('Jean Paul Gaultier')),
    (7143, ST, 'Martin Margiela', '1957-04-09', 'en cours', False, 1, True, "Styliste belge qui ne se montre jamais ; coutures apparentes et vêtements recyclés.", wp('Martin Margiela')),
    (7144, ST, 'John Galliano', '1960-11-28', 'en cours', False, 1, True, "Styliste britannique, directeur artistique de Dior de 1996 à 2011.", wp('John Galliano')),
    (7145, ST, 'Tom Ford', '1961-08-27', 'en cours', False, 1, True, "Il relance Gucci dans les années 1990, puis passe au cinéma.", wp('Tom Ford')),
    (7146, ST, 'Hedi Slimane', '1968-07-05', 'en cours', False, 1, True, "Il impose la silhouette masculine très étroite chez Dior Homme.", wp('Hedi Slimane')),
    (7147, ST, 'Alexander McQueen', '1969-03-17', '2010-02-11', False, 2, True, "Styliste londonien aux défilés sombres et théâtraux.", wp('Alexander McQueen')),
    (7148, ST, 'Stella McCartney', '1971-09-13', 'en cours', False, 1, True, "Styliste britannique qui refuse le cuir et la fourrure.", wp('Stella McCartney')),
    (7149, ST, 'Virgil Abloh', '1980-09-30', '2021-11-28', False, 1, True, "Premier styliste noir à diriger la mode homme de Louis Vuitton, venu du streetwear.", wp('Virgil Abloh')),
    (7151, ST, 'Valentino', '1932-05-11', '2026-01-19', False, 2, True, "Valentino Garavani, couturier romain des robes du soir et du « rouge Valentino », habilleur de Jackie Kennedy.", wp('Valentino Garavani')),
    (7150, ST, 'Simon Porte Jacquemus', '1990-01-24', 'en cours', False, 1, True, "Styliste provençal des mini-sacs et des défilés en plein champ.", wp('Jacquemus')),
]

NOUVELLES_FAMILLES_ST = {ST: 'art'}

PAYS_ST = """
7101 FR|7102 GB,FR|7103 FR|7104 FR|7105 ES,IT|7106 FR|7107 FR|7108 IT,FR|7109 FR|7110 FR|7111 IT|7112 ES|7113 FR
7114 FR|7115 US|7116 FR|7117 FR|7118 IT|7119 FR|7120 FR|7121 FR|7122 GB|7123 FR|7124 DE|7125 ES,FR|7126 IT|7127 TN
7128 FR|7129 JP|7130 JP|7131 US|7132 GB|7133 FR|7134 JP|7135 US|7136 JP|7137 IT|7138 BE,US|7139 FR|7140 IT|7141 FR
7142 FR|7143 BE|7144 GB|7145 US|7146 FR|7147 GB|7148 GB|7149 US|7150 FR|7151 IT
"""
