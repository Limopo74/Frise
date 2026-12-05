# Écrivains (9101) et philosophes (9201) absents des lots 8501 et 8601 : compléments.
# Les poètes et les auteurs de théâtre auront leur propre rubrique. Sources : Wikipédia en français.
from urllib.parse import quote

EC = 'Écrivains'
PH = 'Philosophes'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_EC2 = [
    (9101, EC, 'Ésope', '-620', '-564', True, 2, True, "Fabuliste grec à qui l'on attribue Le Lièvre et la Tortue ; La Fontaine s'en inspire.", wp('Ésope')),
    (9103, EC, 'Boccace', '1313-06-16', '1375-12-21', False, 2, True, "Auteur florentin du Décaméron : cent nouvelles racontées pendant la peste noire.", wp('Boccace')),
    (9107, EC, 'Miguel de Cervantes', '1547-09-29', '1616-04-22', False, 3, True, "Auteur de Don Quichotte, chevalier rêveur qui charge les moulins à vent.", wp('Miguel de Cervantes')),
    (9108, EC, 'Charles Perrault', '1628-01-12', '1703-05-16', False, 2, True, "Il met par écrit Cendrillon, le Petit Chaperon rouge et la Belle au bois dormant.", wp('Charles Perrault')),
    (9112, EC, 'Chateaubriand', '1768-09-04', '1848-07-04', False, 2, True, "Père du romantisme français, auteur des Mémoires d'outre-tombe.", wp('François-René de Chateaubriand')),
    (9119, EC, 'Hans Christian Andersen', '1805-04-02', '1875-08-04', False, 2, True, "Auteur danois de La Petite Sirène et du Vilain Petit Canard.", wp('Hans Christian Andersen')),
    (9122, EC, 'Charlotte Brontë', '1816-04-21', '1855-03-31', False, 2, True, "Autrice de Jane Eyre ; ses sœurs Emily et Anne écrivent aussi.", wp('Charlotte Brontë')),
    (9130, EC, 'Arthur Conan Doyle', '1859-05-22', '1930-07-07', False, 2, True, "Médecin écossais, créateur de Sherlock Holmes.", wp('Arthur Conan Doyle')),
    (9135, EC, 'James Joyce', '1882-02-02', '1941-01-13', False, 2, True, "Irlandais, auteur d'Ulysse, une journée à Dublin racontée de l'intérieur des pensées.", wp('James Joyce')),
    (9138, EC, 'J. R. R. Tolkien', '1892-01-03', '1973-09-02', False, 3, True, "Professeur d'Oxford, auteur du Hobbit et du Seigneur des anneaux.", wp('J. R. R. Tolkien')),
    (9142, EC, 'Naguib Mahfouz', '1911-12-11', '2006-08-30', False, 2, True, "Romancier du Caire, premier écrivain de langue arabe prix Nobel, en 1988.", wp('Naguib Mahfouz')),
]

LOT_PH2 = [
    (9202, PH, 'Démocrite', '-460', '-370', True, 2, True, "Il imagine que tout est fait d'atomes, petits grains invisibles.", wp('Démocrite')),
    (9206, PH, 'Mencius', '-372', '-289', True, 1, True, "Disciple chinois de Confucius : l'homme naît bon.", wp('Mencius')),
    (9207, PH, 'Zénon de Kition', '-334', '-262', True, 1, True, "Fondateur du stoïcisme, qui enseigne sous un portique d'Athènes.", wp('Zénon de Kition')),
    (9215, PH, 'Thomas More', '1478-02-07', '1535-07-06', False, 2, True, "Auteur d'Utopie, île à la société idéale ; décapité pour s'être opposé à Henri VIII.", wp('Thomas More')),
    (9216, PH, 'Francis Bacon', '1561-01-22', '1626-04-09', False, 1, True, "Philosophe anglais : la connaissance doit partir de l'expérience.", wp('Francis Bacon (philosophe)')),
    (9224, PH, 'Adam Smith', '1723-06', '1790-07-17', False, 2, True, "Philosophe écossais, père de l'économie : La Richesse des nations.", wp('Adam Smith')),
    (9227, PH, 'Mary Wollstonecraft', '1759-04-27', '1797-09-10', False, 2, True, "Autrice anglaise de la Défense des droits de la femme, pionnière du féminisme.", wp('Mary Wollstonecraft')),
    (9237, PH, 'Bertrand Russell', '1872-05-18', '1970-02-02', False, 2, True, "Logicien et philosophe anglais, pacifiste ; prix Nobel de littérature 1950.", wp('Bertrand Russell')),
    (9245, PH, 'Paul Ricœur', '1913-02-27', '2005-05-20', False, 1, True, "Philosophe de l'interprétation, de la mémoire et du récit.", wp('Paul Ricœur')),
    (9246, PH, 'Edgar Morin', '1921-07-08', 'en cours', False, 1, True, "Sociologue et philosophe de la « pensée complexe ».", wp('Edgar Morin')),
    (9247, PH, 'Gilles Deleuze', '1925-01-18', '1995-11-04', False, 1, True, "Philosophe de la différence ; L'Anti-Œdipe avec Félix Guattari.", wp('Gilles Deleuze')),
    (9249, PH, 'Jürgen Habermas', '1929-06-18', 'en cours', False, 1, True, "Philosophe allemand de la discussion démocratique et de l'espace public.", wp('Jürgen Habermas')),
]


PAYS_ECPH2 = """
9101 GR|9103 IT|9107 ES|9108 FR|9112 FR|9119 DK|9122 GB|9130 GB|9135 IE|9138 GB|9142 EG|9202 GR|9206 CN|9207 GR|9215 GB|9216 GB|9224 GB|9227 GB|9237 GB|9245 FR|9246 FR|9247 FR|9249 DE
"""
