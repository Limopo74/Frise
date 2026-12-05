# Écrivains (8501 et suivants) et philosophes (8601 et suivants) : rubriques 49 et 52 du tableau des 100 catégories.
# Les poètes et les auteurs de théâtre auront leur propre rubrique. Sources : Wikipédia en français.
from urllib.parse import quote

EC = 'Écrivains'
PH = 'Philosophes'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_EC = [
    (8501, EC, 'Ésope', '-620', '-564', True, 2, True, "Fabuliste grec à qui l'on attribue Le Lièvre et la Tortue ; La Fontaine s'en inspire.", wp('Ésope')),
    (8502, EC, 'Murasaki Shikibu', '973', '1014', True, 2, True, "Dame de la cour du Japon, autrice du Dit du Genji, souvent présenté comme le premier roman.", wp('Murasaki Shikibu')),
    (8503, EC, 'Boccace', '1313-06-16', '1375-12-21', False, 2, True, "Auteur florentin du Décaméron : cent nouvelles racontées pendant la peste noire.", wp('Boccace')),
    (8504, EC, 'Christine de Pizan', '1364', '1430', True, 2, True, "Première femme de lettres française à vivre de sa plume ; elle défend les femmes dans La Cité des dames.", wp('Christine de Pizan')),
    (8505, EC, 'François Rabelais', '1494', '1553-04-09', True, 3, True, "Médecin et moine, auteur de Gargantua et Pantagruel, géants rieurs et savants.", wp('François Rabelais')),
    (8506, EC, 'Michel de Montaigne', '1533-02-28', '1592-09-13', False, 3, True, "Dans ses Essais, il s'observe lui-même pour comprendre l'être humain.", wp('Michel de Montaigne')),
    (8507, EC, 'Miguel de Cervantes', '1547-09-29', '1616-04-22', False, 3, True, "Auteur de Don Quichotte, chevalier rêveur qui charge les moulins à vent.", wp('Miguel de Cervantes')),
    (8508, EC, 'Charles Perrault', '1628-01-12', '1703-05-16', False, 2, True, "Il met par écrit Cendrillon, le Petit Chaperon rouge et la Belle au bois dormant.", wp('Charles Perrault')),
    (8509, EC, 'Madame de La Fayette', '1634-03-18', '1693-05-25', False, 2, True, "Autrice de La Princesse de Clèves, l'un des premiers romans psychologiques.", wp('Madame de La Fayette')),
    (8510, EC, 'Voltaire', '1694-11-21', '1778-05-30', False, 3, True, "Écrivain des Lumières, auteur de Candide, ennemi de l'intolérance ; il défend Calas.", wp('Voltaire')),
    (8511, EC, 'Johann Wolfgang von Goethe', '1749-08-28', '1832-03-22', False, 3, True, "Le grand écrivain allemand : Les Souffrances du jeune Werther, Faust.", wp('Johann Wolfgang von Goethe')),
    (8512, EC, 'Chateaubriand', '1768-09-04', '1848-07-04', False, 2, True, "Père du romantisme français, auteur des Mémoires d'outre-tombe.", wp('François-René de Chateaubriand')),
    (8513, EC, 'Jane Austen', '1775-12-16', '1817-07-18', False, 3, True, "Romancière anglaise d'Orgueil et Préjugés, aux portraits pleins d'ironie.", wp('Jane Austen')),
    (8514, EC, 'Stendhal', '1783-01-23', '1842-03-23', False, 2, True, "Auteur du Rouge et le Noir et de La Chartreuse de Parme.", wp('Stendhal')),
    (8515, EC, 'Honoré de Balzac', '1799-05-20', '1850-08-18', False, 3, True, "Dans La Comédie humaine, plus de 90 romans peignent toute la société française.", wp('Honoré de Balzac')),
    (8516, EC, 'Victor Hugo', '1802-02-26', '1885-05-22', False, 5, True, "Poète, romancier des Misérables et de Notre-Dame de Paris, exilé contre Napoléon III.", wp('Victor Hugo')),
    (8517, EC, 'Alexandre Dumas', '1802-07-24', '1870-12-05', False, 3, True, "Auteur des Trois Mousquetaires et du Comte de Monte-Cristo.", wp('Alexandre Dumas')),
    (8518, EC, 'George Sand', '1804-07-01', '1876-06-08', False, 2, True, "Romancière libre et engagée, qui signe d'un nom d'homme ; La Mare au diable.", wp('George Sand')),
    (8519, EC, 'Hans Christian Andersen', '1805-04-02', '1875-08-04', False, 2, True, "Auteur danois de La Petite Sirène et du Vilain Petit Canard.", wp('Hans Christian Andersen')),
    (8520, EC, 'Edgar Allan Poe', '1809-01-19', '1849-10-07', False, 2, True, "Maître américain des histoires d'horreur et inventeur du récit policier.", wp('Edgar Allan Poe')),
    (8521, EC, 'Charles Dickens', '1812-02-07', '1870-06-09', False, 3, True, "Romancier anglais d'Oliver Twist et de David Copperfield, qui dénonce la misère des enfants.", wp('Charles Dickens')),
    (8522, EC, 'Charlotte Brontë', '1816-04-21', '1855-03-31', False, 2, True, "Autrice de Jane Eyre ; ses sœurs Emily et Anne écrivent aussi.", wp('Charlotte Brontë')),
    (8523, EC, 'Fiodor Dostoïevski', '1821-11-11', '1881-02-09', False, 3, True, "Romancier russe de Crime et Châtiment et des Frères Karamazov.", wp('Fiodor Dostoïevski')),
    (8524, EC, 'Gustave Flaubert', '1821-12-12', '1880-05-08', False, 3, True, "Auteur de Madame Bovary, jugé pour outrage aux bonnes mœurs puis acquitté.", wp('Gustave Flaubert')),
    (8525, EC, 'Jules Verne', '1828-02-08', '1905-03-24', False, 3, True, "Ses Voyages extraordinaires imaginent le sous-marin, le voyage vers la Lune, le tour du monde en 80 jours.", wp('Jules Verne')),
    (8526, EC, 'Léon Tolstoï', '1828-09-09', '1910-11-20', False, 3, True, "Romancier russe de Guerre et Paix et d'Anna Karénine.", wp('Léon Tolstoï')),
    (8527, EC, 'Mark Twain', '1835-11-30', '1910-04-21', False, 2, True, "Auteur américain de Tom Sawyer et de Huckleberry Finn.", wp('Mark Twain')),
    (8528, EC, 'Émile Zola', '1840-04-02', '1902-09-29', False, 3, True, "Auteur des Rougon-Macquart, dont Germinal ; il défend Dreyfus avec « J'accuse…! ».", wp('Émile Zola')),
    (8529, EC, 'Guy de Maupassant', '1850-08-05', '1893-07-06', False, 2, True, "Maître de la nouvelle : Boule de suif, Le Horla ; romans Bel-Ami et Une vie.", wp('Guy de Maupassant')),
    (8530, EC, 'Arthur Conan Doyle', '1859-05-22', '1930-07-07', False, 2, True, "Médecin écossais, créateur de Sherlock Holmes.", wp('Arthur Conan Doyle')),
    (8531, EC, 'Marcel Proust', '1871-07-10', '1922-11-18', False, 3, True, "À la recherche du temps perdu : la mémoire réveillée par une madeleine.", wp('Marcel Proust')),
    (8532, EC, 'Colette', '1873-01-28', '1954-08-03', False, 2, True, "Romancière de Claudine et du Blé en herbe, première femme à recevoir des funérailles nationales en France.", wp('Colette')),
    (8533, EC, 'Lu Xun', '1881-09-25', '1936-10-19', False, 2, True, "Père de la littérature chinoise moderne, auteur de La Véridique Histoire d'Ah Q.", wp('Lu Xun')),
    (8534, EC, 'Virginia Woolf', '1882-01-25', '1941-03-28', False, 2, True, "Romancière anglaise de Mrs Dalloway et de l'essai Une chambre à soi.", wp('Virginia Woolf')),
    (8535, EC, 'James Joyce', '1882-02-02', '1941-01-13', False, 2, True, "Irlandais, auteur d'Ulysse, une journée à Dublin racontée de l'intérieur des pensées.", wp('James Joyce')),
    (8536, EC, 'Franz Kafka', '1883-07-03', '1924-06-03', False, 3, True, "Écrivain de Prague : La Métamorphose, Le Procès ; il voulait qu'on brûle ses manuscrits.", wp('Franz Kafka')),
    (8537, EC, 'Agatha Christie', '1890-09-15', '1976-01-12', False, 3, True, "Reine du roman policier, avec Hercule Poirot et Miss Marple.", wp('Agatha Christie')),
    (8538, EC, 'J. R. R. Tolkien', '1892-01-03', '1973-09-02', False, 3, True, "Professeur d'Oxford, auteur du Hobbit et du Seigneur des anneaux.", wp('J. R. R. Tolkien')),
    (8539, EC, 'Ernest Hemingway', '1899-07-21', '1961-07-02', False, 2, True, "Auteur américain du Vieil Homme et la Mer, au style sec ; prix Nobel 1954.", wp('Ernest Hemingway')),
    (8540, EC, 'Marguerite Yourcenar', '1903-06-08', '1987-12-17', False, 2, True, "Autrice des Mémoires d'Hadrien, première femme élue à l'Académie française, en 1980.", wp('Marguerite Yourcenar')),
    (8541, EC, 'George Orwell', '1903-06-25', '1950-01-21', False, 3, True, "Auteur de 1984 et de La Ferme des animaux, contre les régimes totalitaires.", wp('George Orwell')),
    (8542, EC, 'Naguib Mahfouz', '1911-12-11', '2006-08-30', False, 2, True, "Romancier du Caire, premier écrivain de langue arabe prix Nobel, en 1988.", wp('Naguib Mahfouz')),
    (8543, EC, 'Albert Camus', '1913-11-07', '1960-01-04', False, 3, True, "Né en Algérie, auteur de L'Étranger et de La Peste ; prix Nobel 1957, mort dans un accident de voiture.", wp('Albert Camus')),
    (8544, EC, 'Marguerite Duras', '1914-04-04', '1996-03-03', False, 2, True, "Autrice de L'Amant, prix Goncourt 1984, et cinéaste.", wp('Marguerite Duras')),
    (8545, EC, 'Gabriel García Márquez', '1927-03-06', '2014-04-17', False, 3, True, "Colombien, auteur de Cent ans de solitude ; prix Nobel 1982.", wp('Gabriel García Márquez')),
    (8546, EC, 'Chinua Achebe', '1930-11-16', '2013-03-21', False, 2, True, "Nigérian, auteur du Monde s'effondre, sur l'arrivée des colons.", wp('Chinua Achebe')),
    (8547, EC, 'Toni Morrison', '1931-02-18', '2019-08-05', False, 2, True, "Romancière américaine de Beloved ; première femme noire prix Nobel de littérature, en 1993.", wp('Toni Morrison')),
    (8548, EC, 'Annie Ernaux', '1940-09-01', 'en cours', False, 2, True, "Elle raconte sa vie et son milieu d'origine ; prix Nobel 2022.", wp('Annie Ernaux')),
    (8549, EC, 'Haruki Murakami', '1949-01-12', 'en cours', False, 2, True, "Romancier japonais de Kafka sur le rivage et 1Q84, lu dans le monde entier.", wp('Haruki Murakami')),
    (8550, EC, 'J. K. Rowling', '1965-07-31', 'en cours', False, 2, True, "Autrice britannique de Harry Potter.", wp('J. K. Rowling')),
]

LOT_PH = [
    (8601, PH, 'Héraclite', '-544', '-480', True, 2, True, "« On ne se baigne jamais deux fois dans le même fleuve » : tout change sans cesse.", wp("Héraclite d'Éphèse")),
    (8602, PH, 'Démocrite', '-460', '-370', True, 2, True, "Il imagine que tout est fait d'atomes, petits grains invisibles.", wp('Démocrite')),
    (8603, PH, 'Socrate', '-470', '-399', True, 4, True, "Il n'écrit rien et interroge les Athéniens dans la rue ; condamné à boire la ciguë.", wp('Socrate')),
    (8604, PH, 'Platon', '-428', '-348', True, 4, True, "Élève de Socrate, fondateur de l'Académie à Athènes ; le mythe de la caverne.", wp('Platon')),
    (8605, PH, 'Diogène', '-413', '-323', True, 1, True, "Philosophe cynique qui vit dans une jarre et demande à Alexandre de s'ôter de son soleil.", wp('Diogène de Sinope')),
    (8606, PH, 'Mencius', '-372', '-289', True, 1, True, "Disciple chinois de Confucius : l'homme naît bon.", wp('Mencius')),
    (8607, PH, 'Zénon de Kition', '-334', '-262', True, 1, True, "Fondateur du stoïcisme, qui enseigne sous un portique d'Athènes.", wp('Zénon de Kition')),
    (8608, PH, 'Épicure', '-341', '-270', False, 2, True, "Le bonheur vient des plaisirs simples et de l'absence de peur.", wp('Épicure')),
    (8609, PH, 'Sénèque', '-4', '65', True, 2, True, "Philosophe stoïcien, précepteur de Néron, qui lui ordonne de se suicider.", wp('Sénèque')),
    (8610, PH, 'Marc Aurèle', '121-04-26', '180-03-17', False, 2, True, "Empereur romain philosophe ; il écrit ses Pensées pour lui-même pendant ses campagnes.", wp('Marc Aurèle')),
    (8611, PH, 'Averroès', '1126-04-14', '1198-12-10', False, 2, True, "Philosophe et médecin de Cordoue, grand commentateur d'Aristote.", wp('Averroès')),
    (8612, PH, 'Maïmonide', '1138', '1204-12-13', True, 2, True, "Philosophe et médecin juif né à Cordoue, réfugié au Caire.", wp('Maïmonide')),
    (8613, PH, "Thomas d'Aquin", '1225', '1274-03-07', True, 2, True, "Moine dominicain qui accorde la foi chrétienne et la raison d'Aristote.", wp("Thomas d'Aquin")),
    (8614, PH, 'Érasme', '1466', '1536-07-12', True, 2, True, "Humaniste hollandais de l'Éloge de la folie, voyageur de toute l'Europe.", wp('Érasme')),
    (8615, PH, 'Thomas More', '1478-02-07', '1535-07-06', False, 2, True, "Auteur d'Utopie, île à la société idéale ; décapité pour s'être opposé à Henri VIII.", wp('Thomas More')),
    (8616, PH, 'Francis Bacon', '1561-01-22', '1626-04-09', False, 1, True, "Philosophe anglais : la connaissance doit partir de l'expérience.", wp('Francis Bacon (philosophe)')),
    (8617, PH, 'Thomas Hobbes', '1588-04-05', '1679-12-04', False, 2, True, "Dans le Léviathan, il justifie un État fort pour sortir de la guerre de tous contre tous.", wp('Thomas Hobbes')),
    (8618, PH, 'John Locke', '1632-08-29', '1704-10-28', False, 2, True, "Penseur anglais de la tolérance et des droits naturels, inspirateur des révolutions.", wp('John Locke')),
    (8619, PH, 'Baruch Spinoza', '1632-11-24', '1677-02-21', False, 2, True, "Philosophe d'Amsterdam, exclu de sa communauté ; il polit des lentilles pour vivre.", wp('Baruch Spinoza')),
    (8620, PH, 'Montesquieu', '1689-01-18', '1755-02-10', False, 3, True, "Dans De l'esprit des lois, il défend la séparation des pouvoirs.", wp('Montesquieu')),
    (8621, PH, 'David Hume', '1711-05-07', '1776-08-25', False, 2, True, "Philosophe écossais sceptique : nos idées viennent de l'habitude.", wp('David Hume')),
    (8622, PH, 'Jean-Jacques Rousseau', '1712-06-28', '1778-07-02', False, 4, True, "Genevois, auteur du Contrat social et d'Émile ; l'homme naît bon, la société le corrompt.", wp('Jean-Jacques Rousseau')),
    (8623, PH, 'Denis Diderot', '1713-10-05', '1784-07-31', False, 3, True, "Il dirige l'Encyclopédie pendant plus de vingt ans, malgré la censure.", wp('Denis Diderot')),
    (8624, PH, 'Adam Smith', '1723-06', '1790-07-17', False, 2, True, "Philosophe écossais, père de l'économie : La Richesse des nations.", wp('Adam Smith')),
    (8625, PH, 'Emmanuel Kant', '1724-04-22', '1804-02-12', False, 3, True, "Philosophe allemand des limites de la raison ; « Ose savoir », devise des Lumières.", wp('Emmanuel Kant')),
    (8626, PH, 'Condorcet', '1743-09-17', '1794-03-29', False, 1, True, "Mathématicien et philosophe des Lumières, défenseur de l'école pour tous et des droits des femmes ; mort en prison sous la Terreur.", wp('Nicolas de Condorcet')),
    (8627, PH, 'Mary Wollstonecraft', '1759-04-27', '1797-09-10', False, 2, True, "Autrice anglaise de la Défense des droits de la femme, pionnière du féminisme.", wp('Mary Wollstonecraft')),
    (8628, PH, 'Georg Wilhelm Friedrich Hegel', '1770-08-27', '1831-11-14', False, 2, True, "Philosophe allemand de l'histoire comme progrès de l'esprit.", wp('Georg Wilhelm Friedrich Hegel')),
    (8629, PH, 'Arthur Schopenhauer', '1788-02-22', '1860-09-21', False, 1, True, "Philosophe pessimiste allemand, influencé par la pensée indienne.", wp('Arthur Schopenhauer')),
    (8630, PH, 'Auguste Comte', '1798-01-19', '1857-09-05', False, 1, True, "Fondateur du positivisme et du mot « sociologie ».", wp('Auguste Comte')),
    (8631, PH, 'Alexis de Tocqueville', '1805-07-29', '1859-04-16', False, 2, True, "Auteur de De la démocratie en Amérique, après un voyage aux États-Unis.", wp('Alexis de Tocqueville')),
    (8632, PH, 'John Stuart Mill', '1806-05-20', '1873-05-07', False, 1, True, "Philosophe anglais de la liberté, député favorable au vote des femmes.", wp('John Stuart Mill')),
    (8633, PH, 'Søren Kierkegaard', '1813-05-05', '1855-11-11', False, 1, True, "Danois, précurseur de l'existentialisme : l'angoisse et le choix.", wp('Søren Kierkegaard')),
    (8634, PH, 'Karl Marx', '1818-05-05', '1883-03-14', False, 4, True, "Philosophe allemand du Manifeste communiste et du Capital ; il analyse la lutte des classes.", wp('Karl Marx')),
    (8635, PH, 'Friedrich Nietzsche', '1844-10-15', '1900-08-25', False, 3, True, "« Dieu est mort » : il appelle à créer de nouvelles valeurs. Ainsi parlait Zarathoustra.", wp('Friedrich Nietzsche')),
    (8636, PH, 'Henri Bergson', '1859-10-18', '1941-01-04', False, 2, True, "Philosophe de la durée et de l'intuition ; prix Nobel de littérature 1927.", wp('Henri Bergson')),
    (8637, PH, 'Bertrand Russell', '1872-05-18', '1970-02-02', False, 2, True, "Logicien et philosophe anglais, pacifiste ; prix Nobel de littérature 1950.", wp('Bertrand Russell')),
    (8638, PH, 'Ludwig Wittgenstein', '1889-04-26', '1951-04-29', False, 2, True, "Philosophe autrichien du langage : « Ce dont on ne peut parler, il faut le taire. »", wp('Ludwig Wittgenstein')),
    (8639, PH, 'Martin Heidegger', '1889-09-26', '1976-05-26', False, 2, True, "Philosophe allemand d'Être et Temps, compromis avec le nazisme.", wp('Martin Heidegger')),
    (8640, PH, 'Jean-Paul Sartre', '1905-06-21', '1980-04-15', False, 3, True, "Figure de l'existentialisme : « L'existence précède l'essence ». Il refuse le prix Nobel en 1964.", wp('Jean-Paul Sartre')),
    (8641, PH, 'Hannah Arendt', '1906-10-14', '1975-12-04', False, 3, True, "Philosophe allemande réfugiée aux États-Unis ; elle étudie le totalitarisme et la « banalité du mal ».", wp('Hannah Arendt')),
    (8642, PH, 'Simone de Beauvoir', '1908-01-09', '1986-04-14', False, 3, True, "« On ne naît pas femme : on le devient » ; Le Deuxième Sexe, livre fondateur du féminisme.", wp('Simone de Beauvoir')),
    (8643, PH, 'Claude Lévi-Strauss', '1908-11-28', '2009-10-30', False, 2, True, "Anthropologue, auteur de Tristes Tropiques, mort à presque 101 ans.", wp('Claude Lévi-Strauss')),
    (8644, PH, 'Simone Weil', '1909-02-03', '1943-08-24', False, 1, True, "Philosophe qui partage la vie des ouvriers d'usine ; La Pesanteur et la Grâce.", wp('Simone Weil')),
    (8645, PH, 'Paul Ricœur', '1913-02-27', '2005-05-20', False, 1, True, "Philosophe de l'interprétation, de la mémoire et du récit.", wp('Paul Ricœur')),
    (8646, PH, 'Edgar Morin', '1921-07-08', 'en cours', False, 1, True, "Sociologue et philosophe de la « pensée complexe ».", wp('Edgar Morin')),
    (8647, PH, 'Gilles Deleuze', '1925-01-18', '1995-11-04', False, 1, True, "Philosophe de la différence ; L'Anti-Œdipe avec Félix Guattari.", wp('Gilles Deleuze')),
    (8648, PH, 'Michel Foucault', '1926-10-15', '1984-06-25', False, 2, True, "Il étudie la folie, la prison et le pouvoir : Surveiller et punir.", wp('Michel Foucault')),
    (8649, PH, 'Jürgen Habermas', '1929-06-18', 'en cours', False, 1, True, "Philosophe allemand de la discussion démocratique et de l'espace public.", wp('Jürgen Habermas')),
    (8650, PH, 'Jacques Derrida', '1930-07-15', '2004-10-09', False, 2, True, "Né en Algérie, philosophe de la « déconstruction ».", wp('Jacques Derrida')),
]

NOUVELLES_FAMILLES_ECPH = {EC: 'let', PH: 'let'}

PAYS_ECPH = """
8501 GR|8502 JP|8503 IT|8504 IT,FR|8505 FR|8506 FR|8507 ES|8508 FR|8509 FR|8510 FR|8511 DE|8512 FR|8513 GB|8514 FR
8515 FR|8516 FR|8517 FR|8518 FR|8519 DK|8520 US|8521 GB|8522 GB|8523 RU|8524 FR|8525 FR|8526 RU|8527 US|8528 FR
8529 FR|8530 GB|8531 FR|8532 FR|8533 CN|8534 GB|8535 IE|8536 CZ|8537 GB|8538 GB|8539 US|8540 FR|8541 GB|8542 EG
8543 FR|8544 FR|8545 CO|8546 NG|8547 US|8548 FR|8549 JP|8550 GB
8601 GR|8602 GR|8603 GR|8604 GR|8605 GR|8606 CN|8607 GR|8608 GR|8609 IT|8610 IT|8611 ES|8612 ES,EG|8613 IT|8614 NL
8615 GB|8616 GB|8617 GB|8618 GB|8619 NL|8620 FR|8621 GB|8622 CH,FR|8623 FR|8624 GB|8625 DE|8626 FR|8627 GB|8628 DE
8629 DE|8630 FR|8631 FR|8632 GB|8633 DK|8634 DE|8635 DE|8636 FR|8637 GB|8638 AT|8639 DE|8640 FR|8641 DE,US|8642 FR
8643 FR|8644 FR|8645 FR|8646 FR|8647 FR|8648 FR|8649 DE|8650 FR
"""
