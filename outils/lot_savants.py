# Savantes et savants (lot de 50) : mathématiques, astronomie, médecine, chimie, biologie, géologie.
# Les physiciens, inventeurs, ingénieurs et pionniers de l'informatique ont leur propre rubrique.
# Sources : Wikipédia en français. Numéros 7001 et suivants.
from urllib.parse import quote

SA = 'Savantes et savants'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_SA = [
    (7001, SA, 'Thalès', '-625', '-547', True, 2, True, "Savant grec de Milet, l'un des premiers à chercher des explications sans les dieux ; le théorème porte son nom.", wp('Thalès')),
    (7002, SA, 'Pythagore', '-570', '-495', True, 2, True, "Philosophe et mathématicien grec ; pour lui, tout est nombre.", wp('Pythagore')),
    (7003, SA, 'Hippocrate', '-460', '-377', True, 3, True, "Médecin grec qui cherche des causes naturelles aux maladies ; les médecins prêtent encore un serment à son nom.", wp('Hippocrate')),
    (7004, SA, 'Aristote', '-384', '-322', False, 3, True, "Philosophe grec, précepteur d'Alexandre ; il classe les animaux et pose les bases de la logique.", wp('Aristote')),
    (7005, SA, 'Euclide', '-325', '-265', True, 2, True, "Mathématicien d'Alexandrie ; ses Éléments ont servi à apprendre la géométrie pendant plus de 2 000 ans.", wp('Euclide')),
    (7006, SA, 'Ératosthène', '-276', '-194', True, 2, True, "Directeur de la bibliothèque d'Alexandrie ; il mesure la circonférence de la Terre avec des ombres.", wp('Ératosthène')),
    (7007, SA, 'Ptolémée', '100', '170', True, 2, True, "Astronome d'Alexandrie ; son système, avec la Terre au centre, sert jusqu'à Copernic.", wp('Claude Ptolémée')),
    (7008, SA, 'Galien', '129', '216', True, 2, True, "Médecin grec de Rome ; ses livres font autorité pendant treize siècles.", wp('Galien')),
    (7009, SA, 'Hypatie', '370', '415-03', True, 2, True, "Mathématicienne et philosophe d'Alexandrie, tuée par une foule de chrétiens.", wp('Hypatie')),
    (7010, SA, 'Al-Khwârizmî', '780', '850', True, 2, True, "Savant de Bagdad ; « algèbre » vient du titre de son livre et « algorithme » de son nom.", wp('Al-Khwârizmî')),
    (7011, SA, 'Avicenne', '980', '1037', False, 2, True, "Médecin et philosophe persan ; son Canon de la médecine est enseigné en Europe jusqu'au XVIIe siècle.", wp('Avicenne')),
    (7012, SA, 'Fibonacci', '1170', '1250', True, 1, True, "Mathématicien de Pise qui fait connaître en Europe les chiffres arabes.", wp('Leonardo Fibonacci')),
    (7013, SA, 'Nicolas Copernic', '1473-02-19', '1543-05-24', False, 3, True, "Chanoine polonais qui place le Soleil au centre et fait tourner la Terre autour.", wp('Nicolas Copernic')),
    (7014, SA, 'Ambroise Paré', '1510', '1590-12-20', True, 2, True, "Chirurgien des rois de France ; il ligature les artères au lieu de les brûler.", wp('Ambroise Paré')),
    (7015, SA, 'André Vésale', '1514-12-31', '1564-10-15', False, 2, True, "Médecin bruxellois qui dissèque lui-même les corps ; son atlas fonde l'anatomie moderne.", wp('André Vésale')),
    (7016, SA, 'Tycho Brahe', '1546-12-14', '1601-10-24', False, 1, True, "Astronome danois aux mesures d'une précision inégalée avant la lunette.", wp('Tycho Brahe')),
    (7017, SA, 'Johannes Kepler', '1571-12-27', '1630-11-15', False, 2, True, "Il découvre que les planètes tournent en ellipses autour du Soleil.", wp('Johannes Kepler')),
    (7018, SA, 'William Harvey', '1578-04-01', '1657-06-03', False, 2, True, "Médecin anglais qui démontre la circulation du sang.", wp('William Harvey')),
    (7019, SA, 'René Descartes', '1596-03-31', '1650-02-11', False, 3, True, "Philosophe et mathématicien : « Je pense, donc je suis » ; il invente les coordonnées qui portent son nom.", wp('René Descartes')),
    (7020, SA, 'Antoni van Leeuwenhoek', '1632-10-24', '1723-08-26', False, 2, True, "Drapier hollandais qui, avec ses microscopes, voit le premier des bactéries.", wp('Antoni van Leeuwenhoek')),
    (7021, SA, 'Gottfried Wilhelm Leibniz', '1646-07-01', '1716-11-14', False, 2, True, "Philosophe allemand, inventeur du calcul infinitésimal en même temps que Newton.", wp('Gottfried Wilhelm Leibniz')),
    (7022, SA, 'Émilie du Châtelet', '1706-12-17', '1749-09-10', False, 2, True, "Mathématicienne, première traductrice en français des Principes de Newton.", wp('Émilie du Châtelet')),
    (7023, SA, 'Leonhard Euler', '1707-04-15', '1783-09-18', False, 2, True, "Mathématicien suisse, l'un des plus productifs de l'histoire, même devenu aveugle.", wp('Leonhard Euler')),
    (7024, SA, 'Carl von Linné', '1707-05-23', '1778-01-10', False, 2, True, "Botaniste suédois qui donne à chaque espèce un nom latin en deux mots.", wp('Carl von Linné')),
    (7025, SA, 'Buffon', '1707-09-07', '1788-04-16', False, 2, True, "Naturaliste, intendant du Jardin du roi, auteur d'une Histoire naturelle en 36 volumes.", wp('Georges-Louis Leclerc de Buffon')),
    (7026, SA, 'Antoine Lavoisier', '1743-08-26', '1794-05-08', False, 3, True, "Père de la chimie moderne : « Rien ne se perd, rien ne se crée ». Guillotiné sous la Terreur.", wp('Antoine Lavoisier')),
    (7027, SA, 'Jean-Baptiste de Lamarck', '1744-08-01', '1829-12-18', False, 2, True, "Naturaliste, premier à proposer une théorie de l'évolution des espèces.", wp('Jean-Baptiste de Lamarck')),
    (7028, SA, 'Pierre-Simon de Laplace', '1749-03-23', '1827-03-05', False, 2, True, "Mathématicien et astronome, maître du calcul des probabilités et de la mécanique céleste.", wp('Pierre-Simon de Laplace')),
    (7029, SA, 'Sophie Germain', '1776-04-01', '1831-06-27', False, 1, True, "Mathématicienne autodidacte ; elle signe d'un nom d'homme pour être lue.", wp('Sophie Germain')),
    (7030, SA, 'Carl Friedrich Gauss', '1777-04-30', '1855-02-23', False, 2, True, "Le « prince des mathématiciens », aussi grand en astronomie et en magnétisme.", wp('Carl Friedrich Gauss')),
    (7031, SA, 'Georges Cuvier', '1769-08-23', '1832-05-13', False, 2, True, "Fondateur de la paléontologie : il prouve que des espèces ont disparu.", wp('Georges Cuvier')),
    (7032, SA, 'Alexander von Humboldt', '1769-09-14', '1859-05-06', False, 2, True, "Naturaliste et explorateur allemand de l'Amérique du Sud, pionnier de l'écologie.", wp('Alexander von Humboldt')),
    (7033, SA, 'Charles Darwin', '1809-02-12', '1882-04-19', False, 3, True, "Après le voyage du Beagle, il explique l'évolution des espèces par la sélection naturelle (1859).", wp('Charles Darwin')),
    (7034, SA, 'Évariste Galois', '1811-10-25', '1832-05-31', False, 1, True, "Mathématicien génial mort en duel à 20 ans, après avoir écrit ses idées la veille.", wp('Évariste Galois')),
    (7035, SA, 'Claude Bernard', '1813-07-12', '1878-02-10', False, 2, True, "Physiologiste, fondateur de la médecine expérimentale.", wp('Claude Bernard')),
    (7036, SA, 'Gregor Mendel', '1822-07-20', '1884-01-06', False, 2, True, "Moine qui, en croisant des petits pois, découvre les lois de l'hérédité.", wp('Gregor Mendel')),
    (7037, SA, 'Louis Pasteur', '1822-12-27', '1895-09-28', False, 3, True, "Chimiste et biologiste : les microbes, la pasteurisation, le vaccin contre la rage.", wp('Louis Pasteur')),
    (7038, SA, 'Dmitri Mendeleïev', '1834-02-08', '1907-02-02', False, 2, True, "Chimiste russe qui range les éléments dans un tableau et prédit ceux qui manquent.", wp('Dmitri Mendeleïev')),
    (7039, SA, 'Robert Koch', '1843-12-11', '1910-05-27', False, 2, True, "Médecin allemand qui découvre les microbes de la tuberculose et du choléra.", wp('Robert Koch')),
    (7040, SA, 'Henri Poincaré', '1854-04-29', '1912-07-17', False, 2, True, "Mathématicien et physicien, l'un des derniers savants universels.", wp('Henri Poincaré')),
    (7041, SA, 'Sigmund Freud', '1856-05-06', '1939-09-23', False, 3, True, "Médecin viennois, fondateur de la psychanalyse.", wp('Sigmund Freud')),
    (7042, SA, 'Alfred Wegener', '1880-11-01', '1930-11', False, 2, True, "Il propose que les continents se déplacent ; on se moque de lui, il meurt au Groenland. On lui donnera raison dans les années 1960.", wp('Alfred Wegener')),
    (7043, SA, 'Alexander Fleming', '1881-08-06', '1955-03-11', False, 2, True, "Biologiste écossais qui découvre la pénicilline.", wp('Alexander Fleming')),
    (7044, SA, 'Edwin Hubble', '1889-11-20', '1953-09-28', False, 2, True, "Astronome américain : d'autres galaxies existent, et l'Univers est en expansion.", wp('Edwin Hubble')),
    (7045, SA, 'Rachel Carson', '1907-05-27', '1964-04-14', False, 1, True, "Biologiste américaine ; son livre Printemps silencieux, contre les pesticides, lance le mouvement écologiste.", wp('Rachel Carson')),
    (7046, SA, 'Rosalind Franklin', '1920-07-25', '1958-04-16', False, 2, True, "Chimiste britannique dont les images aux rayons X révèlent la double hélice de l'ADN.", wp('Rosalind Franklin')),
    (7047, SA, 'Alexandre Grothendieck', '1928-03-28', '2014-11-13', False, 1, True, "Mathématicien qui a transformé la géométrie, puis s'est retiré dans un village des Pyrénées.", wp('Alexandre Grothendieck')),
    (7048, SA, 'Jane Goodall', '1934-04-03', '2025-10-01', False, 2, True, "Primatologue britannique ; elle observe les chimpanzés de Tanzanie pendant plus de 60 ans.", wp('Jane Goodall')),
    (7049, SA, 'Katalin Karikó', '1955-01-17', 'en cours', False, 2, True, "Biochimiste hongroise dont les travaux sur l'ARN messager ont permis les vaccins contre le Covid ; prix Nobel 2023.", wp('Katalin Karikó')),
    (7050, SA, 'Emmanuelle Charpentier', '1968-12-11', 'en cours', False, 2, True, "Microbiologiste française, co-inventrice des « ciseaux génétiques » CRISPR ; prix Nobel de chimie 2020.", wp('Emmanuelle Charpentier')),
]

NOUVELLES_FAMILLES_SA = {SA: 'sci'}

PAYS_SA = """
7001 TR|7002 GR|7003 GR|7004 GR|7005 EG|7006 EG|7007 EG|7008 TR|7009 EG|7010 IQ|7011 IR|7012 IT|7013 PL|7014 FR
7015 BE|7016 DK|7017 DE|7018 GB|7019 FR|7020 NL|7021 DE|7022 FR|7023 CH|7024 SE|7025 FR|7026 FR|7027 FR|7028 FR
7029 FR|7030 DE|7031 FR|7032 DE|7033 GB|7034 FR|7035 FR|7036 CZ|7037 FR|7038 RU|7039 DE|7040 FR|7041 AT|7042 DE
7043 GB|7044 US|7045 US|7046 GB|7047 FR|7048 GB|7049 HU|7050 FR
"""
