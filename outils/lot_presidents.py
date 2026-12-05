# Présidents de la République française et présidents des États-Unis (numéros 6001 et suivants)
# Une barre par vie (naissance à mort) ; le mandat est dans PERIODES_PRESIDENTS.
from urllib.parse import quote

PF = 'Présidents français'
PA = 'Présidents américains'


def wp(titre):
    return 'u:https://fr.wikipedia.org/wiki/' + quote(titre.replace(' ', '_'))


# (n°, nom, naissance, mort, importance, texte, article, début du mandat, fin du mandat)
_FR = [
    (6001, 'Louis-Napoléon Bonaparte', '1808-04-20', '1873-01-09', 4, "Premier président élu au suffrage universel masculin. Par un coup d'État, il devient l'empereur Napoléon III.", 'Napoléon III', '1848-12-20', '1852-12-02'),
    (6002, 'Adolphe Thiers', '1797-04-15', '1877-09-03', 3, "Premier président de la IIIe République ; il fait écraser la Commune de Paris.", 'Adolphe Thiers', '1871-08-31', '1873-05-24'),
    (6003, 'Patrice de Mac Mahon', '1808-06-13', '1893-10-17', 2, "Maréchal monarchiste ; il démissionne après la victoire des républicains.", 'Patrice de Mac Mahon', '1873-05-24', '1879-01-30'),
    (6004, 'Jules Grévy', '1807-08-15', '1891-09-09', 2, "Premier président vraiment républicain ; il démissionne à cause du scandale des décorations vendues par son gendre.", 'Jules Grévy', '1879-01-30', '1887-12-02'),
    (6005, 'Sadi Carnot (président)', '1837-08-11', '1894-06-25', 2, "Président pendant l'affaire Boulanger et le scandale de Panama, assassiné à Lyon par un anarchiste.", 'Sadi Carnot (homme d\'État)', '1887-12-03', '1894-06-25'),
    (6006, 'Jean Casimir-Perier', '1847-11-08', '1907-03-11', 1, "Plus court mandat de la IIIe République : il démissionne au bout de six mois.", 'Jean Casimir-Perier', '1894-06-27', '1895-01-16'),
    (6007, 'Félix Faure', '1841-01-30', '1899-02-16', 2, "Président pendant l'affaire Dreyfus et l'alliance franco-russe ; mort à l'Élysée.", 'Félix Faure', '1895-01-17', '1899-02-16'),
    (6008, 'Émile Loubet', '1838-12-30', '1929-12-20', 2, "Il gracie Dreyfus ; sous son mandat, l'Entente cordiale et la séparation des Églises et de l'État.", 'Émile Loubet', '1899-02-18', '1906-02-18'),
    (6009, 'Armand Fallières', '1841-11-06', '1931-06-22', 1, "Président de la Belle Époque, opposé à la peine de mort.", 'Armand Fallières', '1906-02-18', '1913-02-18'),
    (6010, 'Raymond Poincaré', '1860-08-20', '1934-10-15', 3, "Président pendant la Première Guerre mondiale ; il appelle Clemenceau au gouvernement en 1917.", 'Raymond Poincaré', '1913-02-18', '1920-02-18'),
    (6011, 'Paul Deschanel', '1855-02-13', '1922-04-28', 1, "Il démissionne après huit mois, malade ; connu pour sa chute d'un train de nuit.", 'Paul Deschanel', '1920-02-18', '1920-09-21'),
    (6012, 'Alexandre Millerand', '1859-02-10', '1943-04-07', 1, "Ancien socialiste ; il démissionne face à la victoire du Cartel des gauches.", 'Alexandre Millerand', '1920-09-23', '1924-06-11'),
    (6013, 'Gaston Doumergue', '1863-08-01', '1937-11-18', 1, "Premier président protestant ; il termine son mandat de sept ans.", 'Gaston Doumergue', '1924-06-13', '1931-06-13'),
    (6014, 'Paul Doumer', '1857-03-22', '1932-05-07', 1, "Assassiné moins d'un an après son élection par un émigré russe.", 'Paul Doumer', '1931-06-13', '1932-05-07'),
    (6015, 'Albert Lebrun', '1871-08-29', '1950-03-06', 1, "Dernier président de la IIIe République, écartée en juillet 1940 par le régime de Vichy.", 'Albert Lebrun', '1932-05-10', '1940-07-11'),
    (6016, 'Vincent Auriol', '1884-08-27', '1966-01-01', 2, "Premier président de la IVe République, dans la France de la reconstruction.", 'Vincent Auriol', '1947-01-16', '1954-01-16'),
    (6017, 'René Coty', '1882-03-20', '1962-11-22', 2, "Il appelle le général de Gaulle au pouvoir en 1958 ; dernier président de la IVe République.", 'René Coty', '1954-01-16', '1959-01-08'),
    (6018, 'Charles de Gaulle', '1890-11-22', '1970-11-09', 5, "Chef de la France libre, fondateur de la Ve République. Il démissionne après l'échec d'un référendum en 1969.", 'Charles de Gaulle', '1959-01-08', '1969-04-28'),
    (6019, 'Georges Pompidou', '1911-07-05', '1974-04-02', 3, "Premier ministre du général de Gaulle de 1962 à 1968, puis président : modernisation du pays, autoroutes, nucléaire civil. Mort pendant son mandat.", 'Georges Pompidou', '1969-06-20', '1974-04-02'),
    (6020, "Valéry Giscard d'Estaing", '1926-02-02', '2020-12-02', 3, "Majorité à 18 ans, loi Veil sur l'IVG, divorce par consentement mutuel.", "Valéry Giscard d'Estaing", '1974-05-27', '1981-05-21'),
    (6021, 'François Mitterrand', '1916-10-26', '1996-01-08', 4, "Premier président de gauche de la Ve République : abolition de la peine de mort, traité de Maastricht. Deux septennats.", 'François Mitterrand', '1981-05-21', '1995-05-17'),
    (6022, 'Jacques Chirac', '1932-11-29', '2019-09-26', 4, "Deux fois Premier ministre (1974-1976 et 1986-1988), puis président : fin du service militaire obligatoire, quinquennat, refus de la guerre d'Irak en 2003.", 'Jacques Chirac', '1995-05-17', '2007-05-16'),
    (6023, 'Nicolas Sarkozy', '1955-01-28', 'en cours', 3, "Président pendant la crise financière de 2008 ; condamné par la justice après son mandat.", 'Nicolas Sarkozy', '2007-05-16', '2012-05-15'),
    (6024, 'François Hollande', '1954-08-12', 'en cours', 3, "Mariage pour tous, accord de Paris sur le climat ; président pendant les attentats de 2015.", 'François Hollande', '2012-05-15', '2017-05-14'),
    (6025, 'Emmanuel Macron', '1977-12-21', 'en cours', 4, "Plus jeune président de la République, élu à 39 ans, réélu en 2022. Son second mandat s'achève dans la nuit du 13 au 14 mai 2027.", 'Emmanuel Macron', '2017-05-14', 'en cours'),
]

_US = [
    (6101, 'George Washington', '1732-02-22', '1799-12-14', 5, "Chef de l'armée de l'indépendance, premier président. Il refuse un troisième mandat.", 'George Washington', '1789-04-30', '1797-03-04'),
    (6102, 'John Adams', '1735-10-30', '1826-07-04', 2, "Premier président à habiter la Maison-Blanche ; mort le même jour que Jefferson.", 'John Adams', '1797-03-04', '1801-03-04'),
    (6103, 'Thomas Jefferson', '1743-04-13', '1826-07-04', 4, "Rédacteur de la Déclaration d'indépendance ; il achète la Louisiane à la France en 1803.", 'Thomas Jefferson', '1801-03-04', '1809-03-04'),
    (6104, 'James Madison', '1751-03-16', '1836-06-28', 2, "« Père de la Constitution » ; président pendant la guerre de 1812 contre le Royaume-Uni.", 'James Madison', '1809-03-04', '1817-03-04'),
    (6105, 'James Monroe', '1758-04-28', '1831-07-04', 2, "Doctrine Monroe : l'Europe ne doit plus intervenir sur le continent américain.", 'James Monroe', '1817-03-04', '1825-03-04'),
    (6106, 'John Quincy Adams', '1767-07-11', '1848-02-23', 1, "Fils de John Adams, élu par la Chambre des représentants.", 'John Quincy Adams', '1825-03-04', '1829-03-04'),
    (6107, 'Andrew Jackson', '1767-03-15', '1845-06-08', 3, "Général populaire ; il fait déporter des peuples amérindiens vers l'ouest (la « piste des Larmes »).", 'Andrew Jackson', '1829-03-04', '1837-03-04'),
    (6108, 'Martin Van Buren', '1782-12-05', '1862-07-24', 1, "Premier président né citoyen américain ; mandat marqué par la crise de 1837.", 'Martin Van Buren', '1837-03-04', '1841-03-04'),
    (6109, 'William Henry Harrison', '1773-02-09', '1841-04-04', 1, "Mort un mois après son investiture : le plus court mandat de l'histoire américaine.", 'William Henry Harrison', '1841-03-04', '1841-04-04'),
    (6110, 'John Tyler', '1790-03-29', '1862-01-18', 1, "Premier vice-président à devenir président à la mort du titulaire ; annexion du Texas.", 'John Tyler', '1841-04-04', '1845-03-04'),
    (6111, 'James K. Polk', '1795-11-02', '1849-06-15', 2, "Guerre contre le Mexique : les États-Unis gagnent la Californie et le Sud-Ouest.", 'James K. Polk', '1845-03-04', '1849-03-04'),
    (6112, 'Zachary Taylor', '1784-11-24', '1850-07-09', 1, "Général de la guerre du Mexique, mort au bout de seize mois de mandat.", 'Zachary Taylor', '1849-03-04', '1850-07-09'),
    (6113, 'Millard Fillmore', '1800-01-07', '1874-03-08', 1, "Il signe le compromis de 1850 entre États esclavagistes et abolitionnistes.", 'Millard Fillmore', '1850-07-09', '1853-03-04'),
    (6114, 'Franklin Pierce', '1804-11-23', '1869-10-08', 1, "Son mandat aggrave les tensions sur l'esclavage, avec la loi Kansas-Nebraska.", 'Franklin Pierce', '1853-03-04', '1857-03-04'),
    (6115, 'James Buchanan', '1791-04-23', '1868-06-01', 1, "Il laisse le pays se diviser : sept États du Sud font sécession avant la fin de son mandat.", 'James Buchanan', '1857-03-04', '1861-03-04'),
    (6116, 'Abraham Lincoln', '1809-02-12', '1865-04-15', 5, "Il mène le Nord pendant la guerre de Sécession et abolit l'esclavage. Assassiné juste après la victoire.", 'Abraham Lincoln', '1861-03-04', '1865-04-15'),
    (6117, 'Andrew Johnson', '1808-12-29', '1875-07-31', 1, "Successeur de Lincoln, premier président mis en accusation par le Congrès, acquitté d'une voix.", 'Andrew Johnson', '1865-04-15', '1869-03-04'),
    (6118, 'Ulysses S. Grant', '1822-04-27', '1885-07-23', 3, "Général vainqueur de la guerre de Sécession ; mandats marqués par la Reconstruction et des scandales.", 'Ulysses S. Grant', '1869-03-04', '1877-03-04'),
    (6119, 'Rutherford B. Hayes', '1822-10-04', '1893-01-17', 1, "Élu de justesse ; il met fin à la Reconstruction en retirant l'armée du Sud.", 'Rutherford B. Hayes', '1877-03-04', '1881-03-04'),
    (6120, 'James A. Garfield', '1831-11-19', '1881-09-19', 1, "Blessé par balle quatre mois après son investiture, il meurt en septembre.", 'James A. Garfield', '1881-03-04', '1881-09-19'),
    (6121, 'Chester A. Arthur', '1829-10-05', '1886-11-18', 1, "Il réforme le recrutement des fonctionnaires, jusque-là distribués aux partisans.", 'Chester A. Arthur', '1881-09-19', '1885-03-04'),
    (6122, 'Grover Cleveland', '1837-03-18', '1908-06-24', 2, "Seul président, avec Donald Trump, à avoir fait deux mandats non consécutifs : 1885-1889 et 1893-1897.", 'Grover Cleveland', '1885-03-04', '1889-03-04'),
    (6123, 'Benjamin Harrison', '1833-08-20', '1901-03-13', 1, "Petit-fils de William Henry Harrison ; six États entrent dans l'Union pendant son mandat.", 'Benjamin Harrison', '1889-03-04', '1893-03-04'),
    (6124, 'William McKinley', '1843-01-29', '1901-09-14', 2, "Guerre contre l'Espagne en 1898 : les États-Unis prennent Porto Rico et les Philippines. Assassiné à Buffalo.", 'William McKinley', '1897-03-04', '1901-09-14'),
    (6125, 'Theodore Roosevelt', '1858-10-27', '1919-01-06', 4, "Grands parcs nationaux, canal de Panama ; prix Nobel de la paix en 1906.", 'Theodore Roosevelt', '1901-09-14', '1909-03-04'),
    (6126, 'William Howard Taft', '1857-09-15', '1930-03-08', 1, "Seul président à devenir ensuite président de la Cour suprême.", 'William Howard Taft', '1909-03-04', '1913-03-04'),
    (6127, 'Woodrow Wilson', '1856-12-28', '1924-02-03', 4, "Il engage les États-Unis dans la Première Guerre mondiale et inspire la Société des Nations ; prix Nobel de la paix.", 'Woodrow Wilson', '1913-03-04', '1921-03-04'),
    (6128, 'Warren G. Harding', '1865-11-02', '1923-08-02', 1, "Mandat marqué par des scandales de corruption ; mort en fonctions.", 'Warren G. Harding', '1921-03-04', '1923-08-02'),
    (6129, 'Calvin Coolidge', '1872-07-04', '1933-01-05', 1, "Président des années de prospérité, juste avant le krach de 1929.", 'Calvin Coolidge', '1923-08-02', '1929-03-04'),
    (6130, 'Herbert Hoover', '1874-08-10', '1964-10-20', 2, "Élu en pleine prospérité, il affronte le krach de 1929 et la Grande Dépression.", 'Herbert Hoover', '1929-03-04', '1933-03-04'),
    (6131, 'Franklin D. Roosevelt', '1882-01-30', '1945-04-12', 5, "Le New Deal contre la crise, puis la Seconde Guerre mondiale. Seul président élu quatre fois.", 'Franklin Delano Roosevelt', '1933-03-04', '1945-04-12'),
    (6132, 'Harry S. Truman', '1884-05-08', '1972-12-26', 4, "Il fait lancer les bombes atomiques sur le Japon, lance le plan Marshall et l'OTAN.", 'Harry S. Truman', '1945-04-12', '1953-01-20'),
    (6133, 'Dwight D. Eisenhower', '1890-10-14', '1969-03-28', 3, "Commandant du Débarquement en Normandie, puis président en pleine guerre froide.", 'Dwight D. Eisenhower', '1953-01-20', '1961-01-20'),
    (6134, 'John F. Kennedy', '1917-05-29', '1963-11-22', 5, "Plus jeune président élu ; crise des missiles de Cuba. Assassiné à Dallas.", 'John Fitzgerald Kennedy', '1961-01-20', '1963-11-22'),
    (6135, 'Lyndon B. Johnson', '1908-08-27', '1973-01-22', 3, "Lois sur les droits civiques de 1964 et 1965 ; il engage massivement le pays au Viêt Nam.", 'Lyndon B. Johnson', '1963-11-22', '1969-01-20'),
    (6136, 'Richard Nixon', '1913-01-09', '1994-04-22', 4, "Voyage en Chine, fin de la guerre du Viêt Nam ; seul président à démissionner, après le Watergate.", 'Richard Nixon', '1969-01-20', '1974-08-09'),
    (6137, 'Gerald Ford', '1913-07-14', '2006-12-26', 2, "Seul président jamais élu ni président ni vice-président ; il gracie Nixon.", 'Gerald Ford', '1974-08-09', '1977-01-20'),
    (6138, 'Jimmy Carter', '1924-10-01', '2024-12-29', 3, "Accords de Camp David entre Israël et l'Égypte ; prix Nobel de la paix en 2002. Mort à 100 ans.", 'Jimmy Carter', '1977-01-20', '1981-01-20'),
    (6139, 'Ronald Reagan', '1911-02-06', '2004-06-05', 4, "Ancien acteur ; baisse des impôts, fermeté puis dialogue avec l'URSS de Gorbatchev.", 'Ronald Reagan', '1981-01-20', '1989-01-20'),
    (6140, 'George H. W. Bush', '1924-06-12', '2018-11-30', 3, "Président à la fin de la guerre froide et pendant la guerre du Golfe.", 'George H. W. Bush', '1989-01-20', '1993-01-20'),
    (6141, 'Bill Clinton', '1946-08-19', 'en cours', 3, "Croissance des années 1990 ; mis en accusation pour l'affaire Lewinsky, acquitté par le Sénat.", 'Bill Clinton', '1993-01-20', '2001-01-20'),
    (6142, 'George W. Bush', '1946-07-06', 'en cours', 3, "Fils de George H. W. Bush ; président lors du 11 Septembre, il lance les guerres d'Afghanistan et d'Irak.", 'George W. Bush', '2001-01-20', '2009-01-20'),
    (6143, 'Barack Obama', '1961-08-04', 'en cours', 4, "Premier président afro-américain ; réforme de l'assurance santé, prix Nobel de la paix en 2009.", 'Barack Obama', '2009-01-20', '2017-01-20'),
    (6144, 'Donald Trump', '1946-06-14', 'en cours', 4, "Homme d'affaires ; président de 2017 à 2021, puis de nouveau depuis le 20 janvier 2025.", 'Donald Trump', '2017-01-20', '2021-01-20'),
    (6145, 'Joe Biden', '1942-11-20', 'en cours', 3, "Vice-président de Barack Obama, élu président en 2020 ; il renonce à se représenter en 2024.", 'Joe Biden', '2021-01-20', '2025-01-20'),
]

LOT_PR = [(k, PF, n, d, m, False, i, True, t, wp(a)) for (k, n, d, m, i, t, a, _, _) in _FR] + \
         [(k, PA, n, d, m, False, i, True, t, wp(a)) for (k, n, d, m, i, t, a, _, _) in _US]

PERIODES_PRESIDENTS = {k: ('Présidence', m1, m2) for (k, *_r, m1, m2) in _FR + _US}
PERIODES_PRESIDENTS[6122] = ('Première présidence', '1885-03-04', '1889-03-04')
PERIODES_PRESIDENTS[6144] = ('Première présidence', '2017-01-20', '2021-01-20')

NOUVELLES_FAMILLES_PR = {PF: 'pol', PA: 'pol'}

PAYS_PR = '|'.join(str(r[0]) + ' FR' for r in _FR) + '|' + '|'.join(str(r[0]) + ' US' for r in _US)
