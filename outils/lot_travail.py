# Travail (rubrique 86 du tableau des 100 catégories, famille Vie quotidienne) : métiers, usines, lois et protections des travailleurs.
# Les grèves sont dans Mouvements sociaux et grèves ; le Front populaire, le droit de grève et les syndicats dans Histoire de France
# et Droits et libertés ; le travail des enfants dans École et enfance. Sources : Wikipédia en français. Numéros 20601 et suivants.
from urllib.parse import quote

TR = 'Travail'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_TR = [
    (20601, TR, 'Les bâtisseurs des pyramides', '-2550', None, True, 2, False, "Pas des esclaves : des ouvriers organisés en équipes, logés et nourris près du chantier de Gizeh.", wp('Pyramides de Gizeh')),
    (20602, TR, "Le Livre des métiers d'Étienne Boileau", '1268', None, True, 2, False, "Le prévôt de Paris met par écrit les règles d'une centaine de métiers.", wp('Livre des métiers')),
    (20603, TR, 'Le Statut des travailleurs anglais', '1351', None, False, 1, False, "Après la peste noire, la main-d'œuvre manque : le roi bloque les salaires.", wp('Statut des travailleurs')),
    (20604, TR, 'La manufacture des Gobelins', '1662', None, False, 1, False, "Colbert crée une manufacture royale où des centaines d'artisans travaillent pour le roi.", wp('Manufacture des Gobelins')),
    (20605, TR, "L'usine de Cromford", '1771', None, False, 2, False, "Richard Arkwright installe des machines à filer mues par l'eau : la première usine moderne.", wp('Cromford Mill')),
    (20606, TR, "Turgot supprime les corporations", '1776-02', None, False, 1, False, "Le ministre de Louis XVI veut libérer le travail ; les corporations sont rétablies quelques mois plus tard.", wp('Édit de Turgot')),
    (20607, TR, "Le décret d'Allarde", '1791-03-02', None, False, 1, False, "La Révolution proclame la liberté du travail et supprime les corporations.", wp("Décret d'Allarde")),
    (20608, TR, 'La loi Le Chapelier', '1791-06-14', None, False, 2, False, "Elle interdit aux ouvriers comme aux patrons de s'associer ; les syndicats attendront 1884.", wp('Loi Le Chapelier')),
    (20609, TR, 'Le livret ouvrier', '1803-04-12', None, False, 1, False, "Chaque ouvrier doit avoir un carnet visé par ses patrons successifs.", wp('Livret ouvrier')),
    (20610, TR, "Les prud'hommes", '1806-03-18', None, False, 1, False, "Créés à Lyon pour régler les conflits entre fabricants et ouvriers de la soie.", wp("Conseil de prud'hommes (France)")),
    (20611, TR, 'Factory Act', '1833', None, False, 1, False, "Le Royaume-Uni crée des inspecteurs pour contrôler le travail dans les filatures.", wp('Factory Acts')),
    (20612, TR, 'La journée de 10 heures', '1848-03-02', None, False, 1, False, "La IIe République limite le travail à 10 heures par jour à Paris et 11 en province ; la mesure est abrogée dès septembre.", wp('Durée du travail en France')),
    (20613, TR, "L'assurance maladie de Bismarck", '1883-06-15', None, False, 2, False, "L'Allemagne crée la première assurance maladie obligatoire pour les ouvriers.", wp('Otto von Bismarck')),
    (20614, TR, 'La pointeuse', '1888', None, False, 1, False, "Willard Bundy invente l'horloge où l'on enregistre ses heures d'arrivée et de départ.", wp('Pointeuse')),
    (20615, TR, "L'assurance vieillesse allemande", '1889-06-22', None, False, 1, False, "Premières retraites obligatoires, à 70 ans.", wp('Retraite')),
    (20616, TR, "L'inspection du travail", '1892-11-02', None, False, 1, False, "Une loi crée en France un corps d'inspecteurs de l'État.", wp('Inspection du travail en France')),
    (20617, TR, 'La loi sur les accidents du travail', '1898-04-09', None, False, 2, False, "Le patron doit indemniser l'ouvrier blessé, même sans faute de sa part.", wp('Accident du travail en France')),
    (20618, TR, 'Le repos du dimanche', '1906-07-13', None, False, 2, False, "Après la catastrophe de Courrières, la loi impose un jour de repos par semaine.", wp('Repos dominical')),
    (20619, TR, 'Le ministère du Travail', '1906-10-25', None, False, 1, False, "Clemenceau crée le ministère et le confie à René Viviani.", wp('Ministère du Travail (France)')),
    (20620, TR, 'Le salaire des femmes mariées', '1907-07-13', None, False, 1, False, "Les épouses peuvent enfin disposer librement de leur salaire.", wp('Droit des femmes en France')),
    (20621, TR, 'Le Code du travail', '1910-12-28', None, False, 1, False, "Premier livre réunissant les lois françaises sur le travail.", wp('Code du travail (France)')),
    (20622, TR, 'Le taylorisme', '1911', None, False, 2, False, "Frederick Taylor découpe le travail en gestes chronométrés pour aller plus vite.", wp('Taylorisme')),
    (20623, TR, 'Les 5 dollars par jour de Ford', '1914-01-05', None, False, 2, False, "Henry Ford double les salaires pour garder ses ouvriers à la chaîne.", wp('Fordisme')),
    (20624, TR, "L'administration selon Fayol", '1916', None, False, 1, False, "Henri Fayol définit les tâches du chef : prévoir, organiser, commander, coordonner, contrôler.", wp('Henri Fayol')),
    (20625, TR, 'Les conventions collectives', '1919-03-25', None, False, 1, False, "Patrons et syndicats peuvent signer des accords pour toute une branche.", wp('Convention collective en France')),
    (20626, TR, "L'Organisation internationale du travail", '1919-04-11', None, False, 2, False, "Créée par le traité de Versailles pour améliorer le sort des travailleurs du monde.", wp('Organisation internationale du travail')),
    (20627, TR, 'La journée de 8 heures', '1919-04-23', None, False, 2, False, "La France fixe la durée du travail à 8 heures par jour.", wp('Journée de huit heures')),
    (20628, TR, 'Les congés payés et les 40 heures', '1936-06-20', None, False, 3, False, "Deux semaines de vacances payées : les ouvriers partent pour la première fois à la mer.", wp('Congés payés')),
    (20629, TR, 'Fair Labor Standards Act', '1938-06-25', None, False, 1, False, "Les États-Unis fixent un salaire minimum et la semaine de 40 heures.", wp('Fair Labor Standards Act')),
    (20630, TR, "Les comités d'entreprise", '1945-02-22', None, False, 1, False, "Les salariés élisent des représentants qui gèrent aussi les activités sociales.", wp("Comité d'entreprise en France")),
    (20631, TR, 'La médecine du travail', '1946-10-11', None, False, 1, False, "Toutes les entreprises doivent faire suivre la santé de leurs salariés.", wp('Médecine du travail')),
    (20632, TR, 'Le statut des fonctionnaires', '1946-10-19', None, False, 1, False, "Maurice Thorez fait voter un statut général de la fonction publique.", wp('Fonction publique française')),
    (20633, TR, "L'intérim", '1948', None, False, 1, False, "Manpower est fondée aux États-Unis : des salariés prêtés aux entreprises pour quelques jours.", wp('Travail temporaire')),
    (20634, TR, 'Le système de production Toyota', '1950', None, True, 2, False, "Juste à temps et amélioration continue : le modèle japonais copié dans le monde.", wp('Toyotisme')),
    (20635, TR, "L'assurance chômage", '1958-12-31', None, False, 2, False, "Patronat et syndicats créent l'Unédic pour indemniser les chômeurs.", wp('Unédic')),
    (20636, TR, 'Le premier robot industriel', '1961', None, False, 2, False, "Unimate soude des carrosseries dans une usine General Motors.", wp('Unimate')),
    (20637, TR, "L'ANPE", '1967-07-13', None, False, 1, False, "L'Agence nationale pour l'emploi aide les chômeurs à retrouver du travail ; elle deviendra Pôle emploi.", wp("Agence nationale pour l'emploi")),
    (20638, TR, 'Les accords de Grenelle', '1968-05-27', None, False, 2, False, "En pleine grève générale, le salaire minimum augmente de 35 % et la section syndicale entre dans l'entreprise.", wp('Accords de Grenelle')),
    (20639, TR, "L'open space", '1968', None, False, 1, False, "Herman Miller lance l'Action Office : des cloisons basses remplacent les bureaux fermés.", wp('Bureau paysager')),
    (20640, TR, 'La cinquième semaine de congés', '1982-01-16', None, False, 1, False, "Les salariés français passent aussi aux 39 heures.", wp('Congés payés')),
    (20641, TR, 'La retraite à 60 ans', '1982-03-26', None, False, 2, False, "Une ordonnance abaisse l'âge légal de la retraite de 65 à 60 ans.", wp('Retraite en France')),
    (20642, TR, "L'égalité professionnelle", '1983-07-13', None, False, 1, False, "La loi Roudy interdit les discriminations entre femmes et hommes au travail.", wp('Loi Roudy')),
    (20643, TR, 'Les 35 heures', '1998-06-13', None, False, 2, False, "La loi Aubry réduit la durée légale du travail en France.", wp('Semaine de 35 heures en France')),
    (20644, TR, "L'ubérisation", '2009', None, False, 2, False, "Uber naît à San Francisco : des travailleurs indépendants payés à la course par une application.", wp('Ubérisation')),
    (20645, TR, "Le compagnonnage à l'Unesco", '2010-11-16', None, False, 1, False, "La transmission des savoirs par le tour de France des compagnons entre au patrimoine immatériel.", wp('Compagnonnage')),
    (20646, TR, 'La semaine de quatre jours en Islande', '2015', '2019', False, 1, False, "Des essais à grande échelle montrent une productivité maintenue avec moins d'heures.", wp('Semaine de quatre jours')),
    (20647, TR, 'La loi travail', '2016-08-08', None, False, 1, False, "La loi El Khomri donne plus de place aux accords d'entreprise ; elle provoque des mois de manifestations.", wp('Loi travail')),
    (20648, TR, 'Le revenu de base en Finlande', '2017-01-01', '2018-12-31', False, 1, False, "2 000 chômeurs reçoivent 560 euros par mois sans condition, pour tester un revenu universel.", wp('Revenu de base')),
    (20649, TR, 'Le télétravail généralisé', '2020-03-17', None, False, 2, False, "Avec le confinement, des millions de salariés travaillent de chez eux du jour au lendemain.", wp('Télétravail')),
    (20650, TR, 'La retraite à 64 ans', '2023-04-14', None, False, 1, False, "La réforme est validée par le Conseil constitutionnel après des mois de manifestations.", wp('Réforme des retraites en France de 2023')),
]

NOUVELLES_FAMILLES_TR = {TR: 'quo'}

PAYS_TR = """
20601 EG|20602 FR|20603 GB|20604 FR|20605 GB|20606 FR|20607 FR|20608 FR|20609 FR|20610 FR|20611 GB|20612 FR|20613 DE
20614 US|20615 DE|20616 FR|20617 FR|20618 FR|20619 FR|20620 FR|20621 FR|20622 US|20623 US|20624 FR|20625 FR|20626 CH
20627 FR|20628 FR|20629 US|20630 FR|20631 FR|20632 FR|20633 US|20634 JP|20635 FR|20636 US|20637 FR|20638 FR|20639 US
20640 FR|20641 FR|20642 FR|20643 FR|20644 US|20645 FR|20646 IS|20647 FR|20648 FI|20649 FR|20650 FR
"""
