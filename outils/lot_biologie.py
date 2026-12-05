# Biologie et évolution (rubrique 15 du tableau des 100 catégories) : découvertes sur le vivant, en points.
# Les biologistes ont leur barre de vie dans Savantes et savants ; la médecine aura sa propre rubrique.
# Sources : Wikipédia en français. Numéros 9701 et suivants.
from urllib.parse import quote

BI = 'Biologie et évolution'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_BI = [
    (9701, BI, 'Aristote classe les animaux', '-340', None, True, 2, False, "Il observe et décrit plus de 500 espèces, à Lesbos ; premier grand classement du vivant.", wp('Histoire des animaux')),
    (9702, BI, 'Théophraste, père de la botanique', '-300', None, True, 1, False, "Élève d'Aristote, il décrit des centaines de plantes.", wp('Théophraste')),
    (9703, BI, 'Jardin botanique de Padoue', '1545', None, False, 1, False, "Le plus ancien jardin botanique universitaire encore à sa place d'origine.", wp('Jardin botanique de Padoue')),
    (9704, BI, 'Histoire des animaux de Gessner', '1551', None, False, 1, False, "Le Suisse Conrad Gessner réunit tout ce que l'on sait des animaux, avec des gravures.", wp('Conrad Gessner')),
    (9705, BI, 'Harvey et la circulation du sang', '1628', None, False, 3, False, "Le cœur est une pompe et le sang tourne en circuit fermé.", wp('William Harvey')),
    (9706, BI, 'Malpighi voit les capillaires', '1661', None, False, 1, False, "Au microscope, il découvre les minuscules vaisseaux qui relient artères et veines.", wp('Marcello Malpighi')),
    (9707, BI, 'Hooke nomme la cellule', '1665', None, False, 2, False, "Dans Micrographia, il voit des petites chambres dans le liège et les appelle cellules.", wp('Micrographia')),
    (9708, BI, 'Redi et les asticots', '1668', None, False, 1, False, "En couvrant la viande, Francesco Redi montre que les asticots naissent des œufs de mouches.", wp('Francesco Redi')),
    (9709, BI, 'Leeuwenhoek voit les « animalcules »', '1676-10-09', None, False, 2, False, "Dans une lettre à Londres, il décrit les êtres minuscules qui grouillent dans une goutte d'eau.", wp('Antoni van Leeuwenhoek')),
    (9710, BI, 'Systema Naturae de Linné', '1735', None, False, 3, False, "Chaque espèce reçoit un nom en deux mots latins : Homo sapiens, Canis lupus.", wp('Systema naturae')),
    (9711, BI, 'Histoire naturelle de Buffon', '1749', None, False, 2, False, "Premiers volumes d'une œuvre immense, lue dans toute l'Europe ; il imagine une Terre très ancienne.", wp('Histoire naturelle, générale et particulière')),
    (9712, BI, 'Spallanzani et les microbes', '1768', None, False, 1, False, "Il montre qu'un bouillon chauffé et fermé reste stérile.", wp('Lazzaro Spallanzani')),
    (9713, BI, "Création du Muséum national d'histoire naturelle", '1793-06-10', None, False, 2, False, "La Convention transforme le Jardin du roi en Muséum, à Paris.", wp("Muséum national d'histoire naturelle")),
    (9714, BI, 'Philosophie zoologique de Lamarck', '1809', None, False, 2, False, "Les espèces se transforment avec le temps : première théorie de l'évolution.", wp('Philosophie zoologique')),
    (9715, BI, "L'ichtyosaure de Mary Anning", '1811', None, False, 1, False, "À Lyme Regis, la jeune chasseuse de fossiles dégage un reptile marin géant.", wp('Mary Anning')),
    (9716, BI, 'Premier dinosaure nommé', '1824-02-20', None, False, 2, False, "William Buckland décrit le mégalosaure ; le mot « dinosaure » viendra en 1842.", wp('Megalosaurus')),
    (9717, BI, 'Le voyage du Beagle', '1831-12-27', '1836-10-02', False, 3, False, "Cinq ans autour du monde pour le jeune Darwin ; les pinsons des Galápagos le font réfléchir.", wp('HMS Beagle')),
    (9718, BI, 'Théorie cellulaire', '1838', None, False, 2, False, "Schleiden pour les plantes, puis Schwann pour les animaux : tout être vivant est fait de cellules.", wp('Théorie cellulaire')),
    (9719, BI, 'Darwin et Wallace à la Société linnéenne', '1858-07-01', None, False, 2, False, "Leurs textes sur la sélection naturelle sont lus le même soir à Londres.", wp('Alfred Russel Wallace')),
    (9720, BI, "L'Origine des espèces", '1859-11-24', None, False, 5, False, "Darwin explique l'évolution par la sélection naturelle ; le premier tirage est vendu le jour même.", wp("L'Origine des espèces")),
    (9721, BI, "Découverte de l'archéoptéryx", '1861', None, False, 2, False, "Un fossile mi-reptile mi-oiseau, trouvé en Bavière, deux ans après le livre de Darwin.", wp('Archaeopteryx')),
    (9722, BI, 'Pasteur et la génération spontanée', '1864-04-07', None, False, 2, False, "À la Sorbonne, avec ses ballons à col de cygne, il montre que les microbes viennent de l'air.", wp('Génération spontanée')),
    (9723, BI, "Les lois de Mendel", '1865', None, False, 3, False, "Le moine présente ses croisements de pois à Brno : les lois de l'hérédité, ignorées pendant 35 ans.", wp('Lois de Mendel')),
    (9724, BI, 'Le mot « écologie »', '1866', None, False, 1, False, "Ernst Haeckel nomme la science des relations entre les êtres vivants et leur milieu.", wp('Écologie')),
    (9725, BI, "Découverte de l'ADN", '1869', None, False, 2, False, "Friedrich Miescher isole la « nucléine » dans le pus de bandages ; on ignore encore son rôle.", wp('Friedrich Miescher')),
    (9726, BI, 'Cajal et les neurones', '1888', None, False, 2, False, "Santiago Ramón y Cajal montre que le cerveau est fait de cellules séparées.", wp('Santiago Ramón y Cajal')),
    (9727, BI, 'Redécouverte des lois de Mendel', '1900', None, False, 1, False, "Trois botanistes retrouvent ses résultats la même année : la génétique est lancée.", wp('Lois de Mendel')),
    (9728, BI, 'Pavlov et le réflexe conditionné', '1903', None, False, 2, False, "Ses chiens salivent au signal annonçant la nourriture.", wp('Ivan Pavlov')),
    (9729, BI, 'Morgan et les mouches drosophiles', '1910', None, False, 1, False, "Les gènes sont portés par les chromosomes.", wp('Thomas Hunt Morgan')),
    (9730, BI, 'Le cœlacanthe pêché vivant', '1938-12-22', None, False, 1, False, "Ce poisson, connu seulement par des fossiles et qu'on croyait disparu, est pêché en Afrique du Sud.", wp('Cœlacanthe')),
    (9731, BI, "Synthèse moderne de l'évolution", '1942', None, False, 1, False, "Julian Huxley réunit la sélection naturelle de Darwin et la génétique.", wp("Théorie synthétique de l'évolution")),
    (9732, BI, "L'ADN porte l'hérédité", '1944', None, False, 2, False, "Oswald Avery et ses collègues montrent que les gènes sont faits d'ADN.", wp('Expérience d\'Avery, MacLeod et McCarty')),
    (9733, BI, 'Barbara McClintock et les gènes sauteurs', '1950', None, False, 1, False, "Dans le maïs, des gènes changent de place ; prix Nobel 33 ans plus tard.", wp('Barbara McClintock')),
    (9734, BI, "La double hélice de l'ADN", '1953-04-25', None, False, 5, False, "Watson et Crick publient sa structure, grâce aux images de Rosalind Franklin.", wp('Acide désoxyribonucléique')),
    (9735, BI, 'Jane Goodall arrive à Gombe', '1960-07-14', None, False, 1, False, "Elle commence à observer les chimpanzés de Tanzanie : ils fabriquent des outils.", wp('Jane Goodall')),
    (9736, BI, 'Déchiffrement du code génétique', '1961', None, False, 2, False, "Marshall Nirenberg lit le premier « mot » de trois lettres de l'ADN.", wp('Code génétique')),
    (9737, BI, "L'opéron de Jacob et Monod", '1961', None, False, 1, False, "À l'Institut Pasteur, ils expliquent comment les gènes s'allument et s'éteignent ; prix Nobel 1965 avec Lwoff.", wp('Opéron')),
    (9738, BI, 'Printemps silencieux', '1962-09-27', None, False, 2, False, "Le livre de Rachel Carson montre les dégâts des pesticides et lance l'écologie politique.", wp('Printemps silencieux')),
    (9739, BI, 'Lynn Margulis et l\'endosymbiose', '1967', None, False, 1, False, "Nos cellules contiennent d'anciennes bactéries devenues des organes.", wp('Lynn Margulis')),
    (9740, BI, 'Premier ADN recombinant', '1973', None, False, 2, False, "Cohen et Boyer transfèrent un gène d'un organisme à un autre : début du génie génétique.", wp('ADN recombinant')),
    (9741, BI, "Séquençage de l'ADN", '1977', None, False, 2, False, "Frederick Sanger invente une méthode pour lire les gènes lettre par lettre.", wp('Méthode de Sanger')),
    (9742, BI, 'La PCR', '1983', None, False, 2, False, "Kary Mullis invente la photocopieuse à ADN, outil de base des tests génétiques.", wp('Réaction en chaîne par polymérase')),
    (9743, BI, 'Empreinte génétique', '1984-09-10', None, False, 2, False, "Alec Jeffreys découvre qu'on peut identifier une personne par son ADN.", wp('Empreinte génétique')),
    (9744, BI, 'Convention sur la diversité biologique', '1992-06-05', None, False, 1, False, "Signée au sommet de la Terre de Rio pour protéger les espèces.", wp('Convention sur la diversité biologique')),
    (9745, BI, 'Naissance de la brebis Dolly', '1996-07-05', None, False, 3, False, "Premier mammifère cloné à partir d'une cellule adulte, en Écosse.", wp('Dolly (brebis)')),
    (9746, BI, 'Séquençage du génome humain', '2003-04-14', None, False, 3, False, "Fin du programme international : environ 20 000 gènes, bien moins qu'on ne le pensait.", wp('Projet génome humain')),
    (9747, BI, 'Cellules souches de Yamanaka', '2006', None, False, 1, False, "Des cellules de peau redeviennent des cellules capables de tout fabriquer ; prix Nobel 2012.", wp('Cellule souche pluripotente induite')),
    (9748, BI, 'Génome de Néandertal', '2010-05-07', None, False, 2, False, "Svante Pääbo montre que nous portons un peu d'ADN de Néandertal ; prix Nobel 2022.", wp('Génome de Néandertal')),
    (9749, BI, 'Les ciseaux génétiques CRISPR', '2012-06-28', None, False, 3, False, "Emmanuelle Charpentier et Jennifer Doudna publient un outil pour modifier l'ADN avec précision.", wp('CRISPR')),
    (9750, BI, "Rapport de l'IPBES sur la biodiversité", '2019-05-06', None, False, 1, False, "Un million d'espèces animales et végétales menacées d'extinction.", wp('IPBES')),
]

NOUVELLES_FAMILLES_BI = {BI: 'sci'}

PAYS_BI = """
9701 GR|9702 GR|9703 IT|9704 CH|9705 GB|9706 IT|9707 GB|9708 IT|9709 NL|9710 SE|9711 FR|9712 IT|9713 FR|9714 FR
9715 GB|9716 GB|9717 GB|9718 DE|9719 GB|9720 GB|9721 DE|9722 FR|9723 CZ|9724 DE|9725 CH|9726 ES|9728 RU|9729 US
9730 ZA|9731 GB|9732 US|9733 US|9734 GB|9735 TZ|9736 US|9737 FR|9738 US|9739 US|9740 US|9741 GB|9742 US|9743 GB
9744 BR|9745 GB|9746 US,GB|9747 JP|9748 DE|9749 US,FR|9750 FR
"""
