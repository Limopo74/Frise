# Œuvres et artistes, lot 2 : sculpteurs absents et chefs-d'œuvre de la sculpture, chacun relié à son auteur.
# Dates des sculpteurs vérifiées sur le web (Wikipédia, Britannica, musée d'Orsay, Centre Pompidou, Tate) ;
# dates des œuvres : celles des musées ou des lieux qui les conservent. Numéros 22560 et suivants.
from urllib.parse import quote

SC = 'Sculpteurs'
CS = "Chefs-d'œuvre de la sculpture"


def rech(terme):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(terme)


LOT_SC2 = [
    # Sculpteurs
    (22560, SC, 'Benvenuto Cellini', '1500-11-03', '1571-02-13', False, 2, True, "Orfèvre et sculpteur florentin, auteur de la salière de François Ier et du Persée ; ses mémoires racontent une vie de bagarres et de chefs-d'œuvre.", rech('Benvenuto Cellini')),
    (22561, SC, 'Pierre Puget', '1620-10-16', '1694-12-02', False, 2, True, "Le grand sculpteur baroque français, à Marseille et Toulon, loin de la cour. Certaines sources le font naître en 1622.", rech('Pierre Puget')),
    (22562, SC, 'Edmonia Lewis', '1844', '1907-09-17', True, 1, True, "Première sculptrice afro-américaine et amérindienne reconnue internationalement ; elle travaille le marbre à Rome. Date de naissance incertaine ; sa mort à Londres n'a été retrouvée que récemment.", rech('Edmonia Lewis')),
    (22563, SC, 'François Pompon', '1855-05-09', '1933-05-06', False, 1, True, "Praticien de Rodin et de Camille Claudel pendant des années, il devient célèbre à 67 ans avec ses animaux aux formes lisses.", rech('François Pompon')),
    (22564, SC, 'Marcel Duchamp', '1887-07-28', '1968-10-02', False, 3, True, "Il expose des objets tout faits, les « ready-made », et change la question même de ce qu'est une œuvre d'art.", rech('Marcel Duchamp')),
    (22565, SC, 'Anish Kapoor', '1954-03-12', 'en cours', False, 1, True, "Sculpteur britannique né à Bombay, aux grandes surfaces miroirs et aux couleurs profondes ; prix Turner 1991.", rech('Anish Kapoor')),
    # Chefs-d'œuvre
    (22566, CS, 'La porte du Paradis', '1452', None, False, 2, False, "Les portes de bronze doré du baptistère de Florence, ciselées par Ghiberti pendant vingt-sept ans ; Michel-Ange les aurait baptisées ainsi.", rech('Porte du Paradis (Florence)')),
    (22567, CS, 'Le David de Donatello', '1440', None, True, 2, False, "Premier nu en bronze grandeur nature depuis l'Antiquité ; au musée du Bargello à Florence. Date approximative.", rech('David (Donatello)')),
    (22568, CS, 'Le Moïse de Michel-Ange', '1513', None, True, 2, False, "Moïse assis, cornu, pour le tombeau du pape Jules II, à Saint-Pierre-aux-Liens de Rome. Sculpté vers 1513-1515.", rech('Moïse (Michel-Ange)')),
    (22569, CS, 'Le Persée de Cellini', '1545', None, False, 2, False, "Persée brandit la tête de Méduse, sous la loggia des Lanzi à Florence ; commencé en 1545, dévoilé en 1554.", rech('Persée tenant la tête de Méduse')),
    (22570, CS, 'Apollon et Daphné', '1622', None, False, 2, False, "Le Bernin saisit la nymphe au moment où elle se change en laurier ; à la galerie Borghèse de Rome, achevé en 1625.", rech('Apollon et Daphné (Le Bernin)')),
    (22571, CS, 'Le Milon de Crotone de Puget', '1682', None, False, 1, False, "Le lutteur, la main prise dans un tronc, dévoré par un lion ; installé dans les jardins de Versailles, aujourd'hui au Louvre.", rech('Milon de Crotone (Puget)')),
    (22572, CS, 'Le Voltaire assis de Houdon', '1781', None, False, 2, False, "Le philosophe très âgé, sourire en coin, en toge ; à la Comédie-Française.", rech('Voltaire assis')),
    (22573, CS, "Psyché ranimée par le baiser de l'Amour", '1787', None, False, 2, False, "Le chef-d'œuvre néoclassique de Canova, achevé en 1793 ; au Louvre.", rech("Psyché ranimée par le baiser de l'Amour")),
    (22574, CS, 'Le Départ des volontaires', '1833', None, False, 2, False, "« La Marseillaise » de François Rude, sur l'Arc de triomphe de l'Étoile, achevée en 1836.", rech('Le Départ des volontaires de 1792')),
    (22575, CS, 'La Danse de Carpeaux', '1869-07', None, False, 2, False, "Groupe de danseurs pour la façade de l'Opéra Garnier ; jugé indécent à son dévoilement. L'original est au musée d'Orsay.", rech('La Danse (Carpeaux)')),
    (22576, CS, 'Le Lion de Belfort', '1880', None, False, 2, False, "Lion géant taillé par Bartholdi dans le grès rose sous la citadelle, en souvenir de la résistance de Belfort en 1870-1871.", rech('Lion de Belfort')),
    (22577, CS, "La Porte de l'Enfer", '1880', None, False, 2, False, "Commande d'une porte inspirée de Dante ; Rodin y travaille jusqu'à sa mort, et en tire Le Penseur et Le Baiser.", rech("La Porte de l'Enfer")),
    (22578, CS, 'La Petite Danseuse de quatorze ans', '1881', None, False, 2, False, "Seule sculpture exposée par Degas de son vivant : une danseuse de cire avec un vrai tutu et de vrais cheveux.", rech('Petite Danseuse de quatorze ans')),
    (22579, CS, 'La Mort de Cléopâtre', '1876', None, False, 1, False, "Marbre d'Edmonia Lewis montré à l'Exposition du centenaire de Philadelphie, perdu puis retrouvé un siècle plus tard ; au Smithsonian.", rech('The Death of Cleopatra (Edmonia Lewis)')),
    (22580, CS, 'Fontaine de Duchamp', '1917', None, False, 3, False, "Un urinoir signé « R. Mutt » proposé à une exposition à New York : l'œuvre-objet la plus discutée du XXe siècle.", rech('Fontaine (Duchamp)')),
    (22581, CS, 'Ours blanc de Pompon', '1922', None, False, 2, False, "Présenté au Salon d'automne de 1922, il fait enfin connaître Pompon ; la grande version en pierre est au musée d'Orsay.", rech('Ours blanc (Pompon)')),
    (22582, CS, "L'Oiseau dans l'espace", '1923', None, False, 2, False, "Brancusi réduit l'oiseau à un élan pur, qu'il reprend en une trentaine de versions de marbre et de bronze.", rech("L'Oiseau dans l'espace")),
    (22583, CS, 'Cloud Gate', '2006-05-15', None, False, 1, False, "« Le Haricot » d'Anish Kapoor, grande coque d'acier poli qui reflète la ville de Chicago, inaugurée en 2006.", rech('Cloud Gate')),
]


PAYS_SC2 = """
22560 IT|22561 FR|22562 US,IT|22563 FR|22564 FR,US|22565 GB,IN|22566 IT|22567 IT|22568 IT|22569 IT|22570 IT|22571 FR|22572 FR|22573 IT,FR|22574 FR|22575 FR|22576 FR|22577 FR|22578 FR|22579 US|22580 US|22581 FR|22582 FR|22583 US
"""
