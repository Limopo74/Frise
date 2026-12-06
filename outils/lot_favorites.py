# Favorites et salonnières : la rubrique n'avait que 10 fiches. Dates vérifiées sur Wikipédia (anglais et français),
# Britannica et le Dictionnaire historique de la Suisse ; quand les sources divergent, c'est écrit dans la fiche.
# Numéros 22430 et suivants.
from urllib.parse import quote

FS = 'Favorites et salonnières'


def rech(terme):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(terme)


LOT_FAV = [
    # Favorites
    (22430, FS, 'Yang Guifei', '719', '756-07-15', False, 2, True, "Favorite de l'empereur Tang Xuanzong, rendue responsable de la révolte d'An Lushan ; l'armée exige sa mort. L'une des quatre beautés de la Chine ancienne.", rech('Yang Guifei')),
    (22431, FS, 'Alice Perrers', '1348', '1400', True, 1, True, "Maîtresse d'Édouard III d'Angleterre, devenue la femme la plus riche du royaume ; le Parlement la condamne et la bannit en 1376. Morte pendant l'hiver 1400-1401, dates approximatives.", rech('Alice Perrers')),
    (22432, FS, 'Roxelane', '1502', '1558-04-15', True, 2, True, "Esclave du harem de Soliman le Magnifique, elle devient son épouse et pèse sur la politique ottomane. Connue aussi sous le nom de Hürrem. Naissance approximative.", rech('Roxelane')),
    (22433, FS, 'Barbara Villiers', '1640-11-27', '1709-10-09', False, 1, True, "Favorite de Charles II d'Angleterre, mère de cinq de ses enfants reconnus, faite duchesse de Cleveland.", rech('Barbara Villiers')),
    (22434, FS, 'Louise de La Vallière', '1644-08-06', '1710-06-06', False, 2, True, "Première favorite officielle de Louis XIV, de 1661 à 1667, supplantée par Madame de Montespan ; elle finit sa vie au Carmel. Certaines sources donnent sa mort le 7 juin.", rech('Louise de La Vallière')),
    (22435, FS, 'Nell Gwyn', '1650-02-02', '1687-11-14', False, 1, True, "Vendeuse d'oranges devenue l'une des premières actrices anglaises, puis maîtresse de Charles II, très populaire à Londres.", rech('Nell Gwyn')),
    (22436, FS, 'Madame de Châteauroux', '1717-10-05', '1744-12-08', False, 1, True, "Favorite de Louis XV ; elle le pousse à prendre la tête de ses armées. Chassée lors de la maladie du roi à Metz, rappelée, elle meurt aussitôt.", rech('Marie-Anne de Mailly-Nesle')),
    (22437, FS, 'Gabrielle de Polignac', '1749-09-08', '1793-12-09', False, 1, True, "Amie intime de Marie-Antoinette, gouvernante des enfants de France ; ses faveurs coûteuses la rendent impopulaire. Elle émigre dès juillet 1789.", rech('Yolande de Polastron')),
    (22438, FS, 'Emma Hamilton', '1765-04-26', '1815-01-15', False, 1, True, "Modèle de peintres, épouse de l'ambassadeur britannique à Naples, puis compagne de l'amiral Nelson ; elle meurt pauvre à Calais.", rech('Emma Hamilton')),
    (22439, FS, 'La comtesse de Castiglione', '1837-03-22', '1899-11-28', False, 1, True, "Envoyée à Paris par Cavour pour gagner Napoléon III à la cause italienne ; elle pose pour plus de quatre cents photographies.", rech('Virginia Oldoini')),
    # Courtisanes
    (22440, FS, 'Ninon de Lenclos', '1620-11-10', '1705-10-17', False, 2, True, "Femme libre et lettrée, elle reçoit écrivains et grands seigneurs ; elle lègue de quoi acheter des livres au jeune Voltaire.", rech('Ninon de Lenclos')),
    (22441, FS, 'La Païva', '1819-05-07', '1884-01-21', False, 1, True, "Née à Moscou, courtisane la plus célèbre du Second Empire ; elle se fait bâtir un hôtel fastueux sur les Champs-Élysées.", rech('La Païva')),
    (22442, FS, 'Marie Duplessis', '1824-01-15', '1847-02-03', False, 1, True, "Courtisane morte de la tuberculose à 23 ans ; Alexandre Dumas fils en fait La Dame aux camélias, et Verdi La Traviata.", rech('Marie Duplessis')),
    (22443, FS, 'La Belle Otero', '1868-11-04', '1965-04-10', False, 1, True, "Danseuse espagnole, l'une des grandes courtisanes de la Belle Époque ; elle perd sa fortune au jeu et finit à Nice.", rech('Caroline Otero')),
    (22444, FS, 'Liane de Pougy', '1869-07-02', '1950-12-26', False, 1, True, "Danseuse des Folies Bergère et courtisane, devenue princesse Ghika puis religieuse tertiaire dominicaine.", rech('Liane de Pougy')),
    (22445, FS, 'Cléo de Mérode', '1875-09-27', '1966-10-17', False, 1, True, "Danseuse de l'Opéra, l'une des femmes les plus photographiées de la Belle Époque.", rech('Cléo de Mérode')),
    # Salonnières
    (22446, FS, 'Madame de Rambouillet', '1588', '1665-12', False, 2, True, "Dans sa « chambre bleue » de l'hôtel de Rambouillet, à partir de 1620 environ, naît le premier grand salon littéraire parisien. Sources divergentes sur le jour de sa mort, 2 ou 27 décembre.", rech('Catherine de Vivonne')),
    (22447, FS, 'Madeleine de Scudéry', '1607-11-15', '1701-06-02', False, 2, True, "Romancière de la préciosité, auteure de Clélie et de sa « Carte de Tendre » ; elle tient salon le samedi.", rech('Madeleine de Scudéry')),
    (22448, FS, 'Madame de Lambert', '1647', '1733-07-12', False, 1, True, "Son salon, ouvert à la fin des années 1690, est surnommé l'antichambre de l'Académie française.", rech('Anne-Thérèse de Marguenat de Courcelles')),
    (22449, FS, 'Madame de Tencin', '1682-04-27', '1749-12-04', False, 1, True, "Romancière et salonnière ; Montesquieu, Marivaux et Fontenelle fréquentent son salon. Elle est la mère de d'Alembert, qu'elle a abandonné.", rech('Claudine Guérin de Tencin')),
    (22450, FS, 'Madame du Deffand', '1696-09-25', '1780-09-23', False, 2, True, "Salon des Lumières à Paris ; devenue aveugle, elle laisse une correspondance célèbre avec Voltaire et Horace Walpole. Certaines sources la font naître en 1697.", rech('Marie du Deffand')),
    (22451, FS, 'Madame Geoffrin', '1699-06-26', '1777-10-06', False, 2, True, "Bourgeoise dont le salon reçoit artistes le lundi et philosophes le mercredi ; elle aide à financer l'Encyclopédie.", rech('Marie-Thérèse Rodet Geoffrin')),
    (22452, FS, 'Julie de Lespinasse', '1732-11-09', '1776-05-23', False, 1, True, "Lectrice de Madame du Deffand, renvoyée, elle ouvre son propre salon où règne d'Alembert ; ses lettres passionnées sont publiées après sa mort.", rech('Julie de Lespinasse')),
    (22453, FS, 'Madame Necker', '1737', '1794-05', False, 1, True, "Suzanne Curchod, épouse du ministre Necker et mère de Madame de Staël ; dernier grand salon de l'Ancien Régime, et fondatrice de l'hôpital Necker. Jour de sa mort discuté (6 ou 15 mai).", rech('Suzanne Curchod')),
    (22454, FS, 'La princesse Mathilde', '1820-05-27', '1904-01-02', False, 1, True, "Cousine de Napoléon III ; son salon de la rue de Courcelles reçoit Flaubert, les Goncourt, Sainte-Beuve et le jeune Proust.", rech('Mathilde Bonaparte')),
    (22455, FS, 'Natalie Clifford Barney', '1876-10-31', '1972-02-02', False, 1, True, "Américaine de Paris ; de 1909 à sa mort, son salon du vendredi, 20 rue Jacob, réunit des écrivains du monde entier.", rech('Natalie Clifford Barney')),
]


PAYS_FAV = """
22430 CN|22431 GB|22432 UA,TR|22433 GB|22434 FR|22435 GB|22436 FR|22437 FR|22438 GB|22439 IT,FR|22440 FR|22441 RU,FR|22442 FR|22443 ES,FR|22444 FR|22445 BE,FR|22446 FR|22447 FR|22448 FR|22449 FR|22450 FR|22451 FR|22452 FR|22453 CH,FR|22454 FR|22455 US,FR
"""
