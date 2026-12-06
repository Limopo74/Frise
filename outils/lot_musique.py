# Œuvres et artistes, lot 3 : compositrices et compositeurs absents, grandes œuvres de la musique savante,
# chacune reliée à son auteur. Dates vérifiées sur le web (Wikipédia, Britannica, IRCAM, BnF, IMSLP, La Scala).
# Numéros 22590 et suivants.
from urllib.parse import quote

CO = 'Compositeurs'
OP = 'Opéras et ballets'
CM = "Chefs-d'œuvre de la musique"

NOUVELLES_FAMILLES_MUS = {CM: 'let'}


def rech(terme):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(terme)


LOT_MUS = [
    # Compositrices et compositeurs
    (22590, CO, 'Fanny Mendelssohn', '1805', '1847', False, 2, True, "Pianiste et compositrice de plus de 450 œuvres, sœur aînée de Felix Mendelssohn ; une partie de ses lieder a d'abord paru sous le nom de son frère.", rech('Fanny Mendelssohn')),
    (22591, CO, 'Clara Schumann', '1819-09-13', '1896-05-20', False, 2, True, "Grande pianiste de concert pendant plus de soixante ans et compositrice, épouse de Robert Schumann et amie de Brahms.", rech('Clara Schumann')),
    (22592, CO, 'Lili Boulanger', '1893', '1918', False, 2, True, "Première femme à recevoir le prix de Rome de composition, en 1913 ; morte à 24 ans. Sœur cadette de Nadia Boulanger.", rech('Lili Boulanger')),
    (22593, CO, 'John Williams', '1932-02-08', 'en cours', False, 2, True, "Compositeur américain des musiques de Star Wars, des Dents de la mer, d'E.T. et des premiers Harry Potter.", rech('John Williams (compositeur)')),
    (22594, CO, 'Arvo Pärt', '1935-09-11', 'en cours', False, 2, True, "Compositeur estonien à la musique dépouillée, inspirée du chant ancien et du son des cloches ; il est l'un des compositeurs vivants les plus joués au monde.", rech('Arvo Pärt')),
    (22595, CO, 'Philip Glass', '1937-01-31', 'en cours', False, 2, True, "Figure de la musique minimaliste américaine, faite de motifs répétés : opéras, symphonies et musiques de films.", rech('Philip Glass')),
    # Chefs-d'œuvre de la musique
    (22596, CM, 'Les Quatre Saisons', '1725', None, False, 3, False, "Quatre concertos pour violon de Vivaldi, chacun accompagné d'un poème sur une saison ; publiés à Amsterdam en 1725, composés quelques années plus tôt.", rech('Les Quatre Saisons')),
    (22597, CM, 'La Passion selon saint Matthieu', '1727-04-11', None, False, 3, False, "Grand oratorio de Bach pour deux chœurs et deux orchestres, sur la mort du Christ ; joué sans doute pour la première fois le Vendredi saint 1727 à Leipzig, oublié puis redécouvert par Mendelssohn en 1829.", rech('Passion selon saint Matthieu')),
    (22598, CM, 'Le Messie de Haendel', '1742-04-13', None, False, 3, False, "Oratorio créé à Dublin au profit d'œuvres de charité ; son « Alléluia » est l'un des chœurs les plus connus au monde.", rech('Le Messie (Haendel)')),
    (22599, CM, 'Cinquième symphonie de Beethoven', '1808-12-22', None, False, 3, False, "Ses quatre notes d'ouverture sont parmi les plus célèbres de la musique ; créée à Vienne lors d'un concert de plus de quatre heures.", rech('Symphonie no 5 de Beethoven')),
    (22600, CM, 'Neuvième symphonie de Beethoven', '1824-05-07', None, False, 4, False, "Première grande symphonie avec chœur, sur l'« Ode à la joie » de Schiller ; Beethoven, déjà sourd, est sur scène à sa création à Vienne. Son final est devenu l'hymne européen.", rech('Symphonie no 9 de Beethoven')),
    (22601, CM, 'Symphonie fantastique', '1830-12-05', None, False, 3, False, "Berlioz raconte en musique les rêves d'un artiste amoureux : une symphonie qui suit une histoire, créée au Conservatoire de Paris.", rech('Symphonie fantastique')),
    (22602, CM, 'Le Beau Danube bleu', '1867-02-15', None, False, 2, False, "Valse de Johann Strauss fils, d'abord chantée par un chœur d'hommes à Vienne ; son succès vient de la version pour orchestre jouée à l'Exposition universelle de Paris la même année.", rech('Le Beau Danube bleu')),
    (22603, CM, 'Symphonie du Nouveau Monde', '1893-12-16', None, False, 3, False, "Écrite par Dvořák pendant son séjour aux États-Unis et créée au Carnegie Hall de New York.", rech('Symphonie du Nouveau Monde')),
    (22604, CM, "Prélude à l'après-midi d'un faune", '1894-12-22', None, False, 3, False, "Pièce d'orchestre de Debussy d'après un poème de Mallarmé ; son ouverture à la flûte est souvent vue comme le début de la musique moderne.", rech("Prélude à l'après-midi d'un faune")),
    (22605, CM, 'Rhapsody in Blue', '1924-02-12', None, False, 3, False, "Gershwin mêle jazz et musique d'orchestre ; créée à New York, avec lui-même au piano.", rech('Rhapsody in Blue')),
    (22606, CM, 'Pierre et le Loup', '1936-05-02', None, False, 2, False, "Conte musical de Prokofiev pour faire découvrir l'orchestre aux enfants : chaque personnage a son instrument. Créé à Moscou.", rech('Pierre et le Loup')),
    (22607, CM, 'Quatuor pour la fin du temps', '1941-01-15', None, False, 3, False, "Composé par Olivier Messiaen prisonnier de guerre, et créé devant les détenus du Stalag VIII-A, en Silésie.", rech('Quatuor pour la fin du temps')),
    (22608, CM, '4′33″', '1952-08-29', None, False, 2, False, "Pièce de John Cage où le musicien ne joue aucune note pendant quatre minutes trente-trois : la musique, ce sont les bruits de la salle. Créée à Woodstock, près de New York.", rech('4′33″')),
    # Opéras
    (22609, OP, 'Les Indes galantes', '1735', None, False, 2, False, "Opéra-ballet de Rameau en plusieurs entrées, chacune dans un pays lointain ; créé à l'Opéra de Paris.", rech('Les Indes galantes')),
    (22610, OP, 'Fidelio', '1805', None, False, 2, False, "Seul opéra de Beethoven : une femme se déguise en homme pour libérer son mari prisonnier. Créé à Vienne, puis remanié jusqu'en 1814.", rech('Fidelio')),
    (22611, OP, 'Nabucco', '1842', None, False, 2, False, "Premier grand succès de Verdi, créé à la Scala de Milan ; le chœur des esclaves « Va, pensiero » devient un chant patriotique italien.", rech('Nabucco')),
    (22612, OP, 'Turandot', '1926-04-25', None, False, 2, False, "Dernier opéra de Puccini, laissé inachevé à sa mort en 1924. À la création à la Scala, Toscanini pose sa baguette là où Puccini s'était arrêté.", rech('Turandot')),
]


PAYS_MUS = """
22590 DE|22591 DE|22592 FR|22593 US|22594 EE|22595 US|22596 IT|22597 DE|22598 IE|22599 AT|22600 AT|22601 FR|22602 AT|22603 US|22604 FR|22605 US|22606 RU|22607 PL|22608 US|22609 FR|22610 AT|22611 IT|22612 IT
"""
