# Mathématiques (rubrique 11 du tableau des 100 catégories) : découvertes et grandes dates, en points.
# Les mathématiciens ont leur barre de vie dans Savantes et savants. Sources : Wikipédia en français. Numéros 9301 et suivants.
from urllib.parse import quote

MA = 'Mathématiques'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_MA = [
    (9301, MA, "Os d'Ishango", '-20000', None, True, 2, False, "Os gravé d'encoches trouvé au Congo, peut-être l'un des plus anciens objets de calcul.", wp("Os d'Ishango")),
    (9302, MA, 'Numération babylonienne', '-1800', None, True, 2, False, "En Mésopotamie, on compte en base 60 : d'où nos 60 minutes et nos 360 degrés.", wp('Numération babylonienne')),
    (9303, MA, 'Papyrus Rhind', '-1650', None, True, 1, False, "Manuel égyptien de problèmes : partages, surfaces, volumes de greniers.", wp('Papyrus Rhind')),
    (9304, MA, 'Théorème de Thalès', '-600', None, True, 1, False, "Thalès aurait mesuré la hauteur d'une pyramide grâce à son ombre.", wp('Théorème de Thalès')),
    (9305, MA, 'Découverte des nombres irrationnels', '-500', None, True, 1, False, "Les pythagoriciens découvrent que la diagonale du carré ne s'écrit pas comme une fraction.", wp('Nombre irrationnel')),
    (9306, MA, 'Paradoxes de Zénon', '-450', None, True, 1, False, "Achille ne rattraperait jamais la tortue : premières réflexions sur l'infini.", wp("Paradoxes de Zénon")),
    (9307, MA, "Les Éléments d'Euclide", '-300', None, True, 3, False, "Treize livres qui démontrent la géométrie à partir de quelques axiomes ; le manuel le plus lu de l'histoire après la Bible.", wp("Éléments d'Euclide")),
    (9308, MA, 'Archimède encadre π', '-250', None, True, 2, False, "Avec des polygones de 96 côtés, il trouve que π est entre 3,1408 et 3,1429.", wp('Archimède')),
    (9309, MA, "Les Neuf Chapitres sur l'art mathématique", '-100', None, True, 1, False, "Grand recueil chinois : fractions, équations, nombres négatifs.", wp("Les Neuf Chapitres sur l'art mathématique")),
    (9310, MA, 'Arithmétique de Diophante', '250', None, True, 1, False, "À Alexandrie, il cherche des solutions entières aux équations ; Fermat l'annotera.", wp('Diophante d\'Alexandrie')),
    (9311, MA, 'Le zéro chez les Mayas', '350', None, True, 1, False, "Les Mayas notent le zéro par un coquillage dans leur calendrier, sans lien avec l'Inde.", wp('Numération maya')),
    (9312, MA, 'Zu Chongzhi calcule π', '480', None, True, 1, False, "En Chine, il trouve π avec sept décimales justes, un record pendant près de mille ans.", wp('Zu Chongzhi')),
    (9313, MA, 'Le zéro comme nombre, en Inde', '628', None, False, 3, False, "Brahmagupta donne les règles de calcul avec le zéro et les nombres négatifs.", wp('Brahmagupta')),
    (9314, MA, "L'algèbre d'Al-Khwârizmî", '825', None, True, 3, False, "À Bagdad, son traité de résolution des équations donne son nom à l'algèbre.", wp('Al-Khwârizmî')),
    (9315, MA, 'Liber abaci de Fibonacci', '1202', None, False, 2, False, "Il fait adopter en Europe les chiffres indo-arabes, avec le zéro.", wp('Liber abaci')),
    (9316, MA, 'Quipus incas', '1450', None, True, 1, False, "Cordelettes à nœuds qui servent à compter et à tenir les comptes de l'Empire inca.", wp('Quipu')),
    (9317, MA, 'Premiers signes + et −', '1489', None, False, 1, False, "Ils apparaissent dans un livre de calcul commercial de Johannes Widmann, en Allemagne.", wp('Signes plus et moins')),
    (9318, MA, 'Équations du troisième degré', '1545', None, False, 1, False, "Cardan publie leur résolution dans l'Ars Magna, après une querelle avec Tartaglia.", wp('Méthode de Cardan')),
    (9319, MA, 'Le signe =', '1557', None, False, 1, False, "Robert Recorde choisit deux traits parallèles, « car rien ne peut être plus égal ».", wp('Signe égal')),
    (9320, MA, 'Les logarithmes', '1614', None, False, 2, False, "John Napier les invente : les multiplications deviennent des additions, un gain énorme pour les astronomes.", wp('Logarithme')),
    (9321, MA, 'Géométrie analytique', '1637', None, False, 2, False, "Descartes relie les figures et les équations avec des coordonnées.", wp('Géométrie analytique')),
    (9322, MA, 'Le dernier théorème de Fermat', '1637', None, True, 2, False, "Dans une marge, Fermat écrit avoir une démonstration « merveilleuse » que la place manque pour écrire.", wp('Dernier théorème de Fermat')),
    (9323, MA, 'Naissance du calcul des probabilités', '1654', None, False, 2, False, "Pascal et Fermat s'écrivent sur le partage des mises d'un jeu interrompu.", wp('Probabilités histoire')),
    (9324, MA, 'Calcul infinitésimal', '1684', None, False, 3, False, "Leibniz publie le calcul différentiel ; Newton l'avait trouvé de son côté, d'où une longue querelle.", wp('Calcul infinitésimal')),
    (9325, MA, 'Le symbole π', '1706', None, False, 1, False, "William Jones l'utilise le premier ; Euler le rend courant.", wp('Pi')),
    (9326, MA, 'Les ponts de Königsberg', '1736', None, False, 1, False, "Euler montre qu'on ne peut pas traverser les sept ponts une seule fois : naissance de la théorie des graphes.", wp('Problème des sept ponts de Königsberg')),
    (9327, MA, "L'identité d'Euler", '1748', None, False, 1, False, "e^iπ + 1 = 0 relie les cinq nombres les plus importants des mathématiques.", wp("Identité d'Euler")),
    (9328, MA, 'Système métrique', '1795-04-07', None, False, 3, False, "La loi crée le mètre, le litre et le gramme, avec des multiples de dix.", wp('Système métrique')),
    (9329, MA, 'Disquisitiones arithmeticae', '1801', None, False, 1, False, "Gauss, 24 ans, fonde la théorie moderne des nombres.", wp('Disquisitiones arithmeticae')),
    (9330, MA, 'Géométries non euclidiennes', '1829', None, False, 2, False, "Lobatchevski publie une géométrie où plusieurs parallèles passent par un même point ; Einstein s'en servira.", wp('Géométrie non euclidienne')),
    (9331, MA, 'La lettre de Galois', '1832-05-29', None, False, 1, False, "La veille de son duel mortel, il résume ses découvertes sur les équations.", wp('Évariste Galois')),
    (9332, MA, 'Hypothèse de Riemann', '1859', None, False, 2, False, "Conjecture sur les nombres premiers, toujours pas démontrée.", wp('Hypothèse de Riemann')),
    (9333, MA, 'Cantor et les infinis', '1874', None, False, 2, False, "Il montre qu'il existe des infinis plus grands que d'autres.", wp('Georg Cantor')),
    (9334, MA, 'Sofia Kovalevskaïa, docteure', '1874', None, False, 1, False, "Première femme docteure en mathématiques, à Göttingen, puis professeure à Stockholm.", wp('Sofia Kovalevskaïa')),
    (9335, MA, 'Les 23 problèmes de Hilbert', '1900-08-08', None, False, 2, False, "À Paris, David Hilbert fixe le programme des mathématiques du XXe siècle.", wp('Problèmes de Hilbert')),
    (9336, MA, 'Ramanujan arrive à Cambridge', '1914', None, False, 1, False, "Employé autodidacte de Madras, il est invité par Hardy après une lettre pleine de formules.", wp('Srinivasa Ramanujan')),
    (9337, MA, 'Théorème de Noether', '1918', None, False, 1, False, "Emmy Noether relie les symétries aux lois de conservation de la physique.", wp('Théorème de Noether')),
    (9338, MA, "Théorèmes d'incomplétude de Gödel", '1931', None, False, 2, False, "Kurt Gödel prouve que certaines vérités mathématiques ne peuvent pas être démontrées.", wp("Théorèmes d'incomplétude de Gödel")),
    (9339, MA, 'Naissance de Nicolas Bourbaki', '1935', None, False, 1, False, "Des mathématiciens français écrivent sous ce nom inventé pour refonder toutes les mathématiques.", wp('Nicolas Bourbaki')),
    (9340, MA, 'Première médaille Fields', '1936', None, False, 2, False, "Remise à Oslo ; le « Nobel des mathématiques » récompense des moins de 40 ans.", wp('Médaille Fields')),
    (9341, MA, 'Théorie des jeux', '1944', None, False, 1, False, "Von Neumann et Morgenstern appliquent les mathématiques aux choix stratégiques et à l'économie.", wp('Théorie des jeux')),
    (9342, MA, 'Les fractales', '1975', None, False, 2, False, "Benoît Mandelbrot invente le mot pour des formes qui se répètent à toutes les échelles.", wp('Fractale')),
    (9343, MA, 'Théorème des quatre couleurs', '1976', None, False, 1, False, "Première grande démonstration faite avec un ordinateur : quatre couleurs suffisent pour toute carte.", wp('Théorème des quatre couleurs')),
    (9344, MA, 'Chiffrement RSA', '1977', None, False, 2, False, "Rivest, Shamir et Adleman protègent les messages grâce aux grands nombres premiers ; il sécurise encore Internet.", wp('Chiffrement RSA')),
    (9345, MA, 'Démonstration du théorème de Fermat', '1994', None, False, 3, False, "Andrew Wiles achève la démonstration, 357 ans après la note de Fermat.", wp('Andrew Wiles')),
    (9346, MA, 'Conjecture de Kepler', '1998', None, False, 1, False, "Thomas Hales prouve que les oranges s'empilent au mieux comme chez l'épicier.", wp('Conjecture de Kepler')),
    (9347, MA, 'Les problèmes du millénaire', '2000-05-24', None, False, 1, False, "L'institut Clay promet un million de dollars pour chacun de sept problèmes.", wp('Problèmes du prix du millénaire')),
    (9348, MA, 'Conjecture de Poincaré démontrée', '2003', None, False, 2, False, "Grigori Perelman la démontre, puis refuse la médaille Fields et le million de dollars.", wp('Conjecture de Poincaré')),
    (9349, MA, 'Premier prix Abel', '2003', None, False, 1, False, "Prix norvégien créé pour récompenser toute une carrière ; premier lauréat, Jean-Pierre Serre.", wp('Prix Abel')),
    (9350, MA, 'Maryam Mirzakhani, médaille Fields', '2014-08-13', None, False, 2, False, "L'Iranienne est la première femme à recevoir la médaille Fields.", wp('Maryam Mirzakhani')),
]

NOUVELLES_FAMILLES_MA = {MA: 'sci'}

PAYS_MA = """
9301 CD|9302 IQ|9303 EG|9304 GR|9305 GR|9306 GR|9307 EG|9308 IT|9309 CN|9310 EG|9311 MX|9312 CN|9313 IN|9314 IQ
9315 IT|9316 PE|9317 DE|9318 IT|9319 GB|9320 GB|9321 FR|9322 FR|9323 FR|9324 DE|9325 GB|9326 DE|9327 CH|9328 FR
9329 DE|9330 RU|9331 FR|9332 DE|9333 DE|9334 RU,DE|9335 FR|9336 IN,GB|9337 DE|9338 AT|9339 FR|9340 NO|9341 US
9342 FR|9343 US|9344 US|9345 GB|9346 US|9347 FR|9348 RU|9349 NO|9350 IR
"""
