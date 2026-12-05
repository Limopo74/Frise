# Fiches « partenaires » : créateurs, auteurs et entreprises qui manquaient pour relier
# les rubriques les plus vides (séries, théâtre, littérature jeunesse, comédies musicales, films).
# Sources : Wikipédia en français. Numéros 21601 et suivants.
from urllib.parse import quote

EC = 'Écrivains'
CI = 'Cinéastes'
AA = 'Actrices et acteurs'
GE = 'Grandes entreprises'
CO = 'Compositeurs'


def wp(titre):
    """Lien direct vers l'article de Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/wiki/' + quote(titre.replace(' ', '_'))


LOT_PAR = [
    (21601, EC, 'Sophocle', '-495', '-406', True, 3, True, "Auteur tragique d'Athènes : Œdipe roi, Antigone, Électre. Sept de ses pièces nous sont parvenues. Dates approximatives.", wp('Sophocle')),
    (21602, EC, 'Beaumarchais', '1732-01-24', '1799-05-18', False, 3, True, "Horloger, espion, marchand d'armes et auteur du Barbier de Séville et du Mariage de Figaro.", wp('Beaumarchais')),
    (21603, EC, 'Lewis Carroll', '1832-01-27', '1898-01-14', False, 3, True, "Professeur de mathématiques à Oxford, il invente Alice pour une petite fille, Alice Liddell.", wp('Lewis Carroll')),
    (21604, EC, 'Maurice Leblanc', '1864-12-11', '1941-11-06', False, 2, True, "Romancier normand, créateur d'Arsène Lupin, le gentleman cambrioleur.", wp('Maurice Leblanc')),
    (21605, EC, 'Samuel Beckett', '1906-04-13', '1989-12-22', False, 3, True, "Irlandais installé à Paris, il écrit en français En attendant Godot ; prix Nobel de littérature en 1969.", wp('Samuel Beckett')),
    (21606, EC, 'Maurice Druon', '1918-04-23', '2009-04-14', False, 2, True, "Auteur des Rois maudits ; avec son oncle Joseph Kessel, il écrit les paroles du Chant des partisans à Londres.", wp('Maurice Druon')),
    (21607, EC, 'George R. R. Martin', '1948-09-20', 'en cours', False, 2, True, "Romancier américain du Trône de fer, saga de fantasy commencée en 1996.", wp('George R. R. Martin')),
    (21608, AA, 'Lucille Ball', '1911-08-06', '1989-04-26', False, 2, True, "Actrice comique d'I Love Lucy ; elle dirige ensuite son propre studio, Desilu.", wp('Lucille Ball')),
    (21609, CI, 'Sergio Leone', '1929-01-03', '1989-04-30', False, 3, True, "Maître du western italien : Le Bon, la Brute et le Truand, Il était une fois dans l'Ouest, toujours avec Ennio Morricone.", wp('Sergio Leone')),
    (21610, CI, 'David Lynch', '1946-01-20', '2025-01-16', False, 3, True, "Cinéaste de l'étrange : Elephant Man, Sailor et Lula (Palme d'or 1990), Mulholland Drive, et la série Twin Peaks.", wp('David Lynch')),
    (21611, CO, 'Andrew Lloyd Webber', '1948-03-22', 'en cours', False, 2, True, "Compositeur anglais de comédies musicales : Jesus Christ Superstar, Evita, Cats, Le Fantôme de l'Opéra.", wp('Andrew Lloyd Webber')),
    (21612, GE, 'HBO', '1972-11-08', None, False, 2, False, "Chaîne payante américaine ; à partir de la fin des années 1990, ses séries changent la télévision.", wp('Home Box Office')),
    (21613, GE, 'Pixar', '1986-02-03', None, False, 3, False, "Steve Jobs rachète l'atelier d'images de synthèse de Lucasfilm ; Pixar signe le premier long métrage entièrement en images de synthèse.", wp('Pixar Animation Studios')),
    (21614, GE, 'Netflix', '1997-08-29', None, False, 3, False, "D'abord location de DVD par la poste en Californie, puis plateforme de séries en ligne dans le monde entier.", wp('Netflix')),
    # Deuxième série : Catastrophes, Objets du quotidien, Alimentation, Hygiène, Médecine
    (21615, 'Monuments et chantiers', 'Palais de Cnossos', '-1900', None, True, 2, False, "Grand palais minoen de Crète, aux salles peintes et aux réserves immenses ; les Grecs y placeront le labyrinthe du Minotaure. Date approximative.", wp('Palais de Cnossos')),
    (21616, GE, 'DuPont', '1802-07-19', None, False, 2, False, "Née comme poudrerie près de Wilmington, aux États-Unis ; ses chimistes inventent le nylon, le Téflon et le Kevlar.", wp('DuPont (entreprise)')),
    (21617, GE, 'Groupe SEB', '1857', None, False, 1, False, "Atelier de ferblanterie d'Antoine Lescure à Selongey, en Bourgogne ; il rachète Tefal en 1968 et Moulinex en 2001.", wp('Groupe SEB')),
    (21618, GE, 'Procter & Gamble', '1837-10-31', None, False, 2, False, "Un fabricant de bougies et un fabricant de savon s'associent à Cincinnati ; le groupe vend aujourd'hui Pampers, Gillette ou Tampax.", wp('Procter & Gamble')),
    (21619, GE, '3M', '1902', None, False, 1, False, "Minnesota Mining and Manufacturing, d'abord une petite mine ; elle invente le Scotch et le Post-it.", wp('3M')),
    (21620, 'Alimentation', 'Auguste Escoffier', '1846-10-28', '1935-02-12', False, 2, True, "Chef des hôtels Ritz et Savoy, surnommé « le roi des cuisiniers » ; il organise la brigade de cuisine.", wp('Auguste Escoffier')),
    (21621, 'Alimentation', 'Paul Bocuse', '1926-02-11', '2018-01-20', False, 2, True, "Chef lyonnais, trois étoiles pendant plus de cinquante ans, figure de la nouvelle cuisine.", wp('Paul Bocuse')),
    (21622, 'Philosophes', 'Rudolf Steiner', '1861-02-27', '1925-03-30', False, 2, True, "Penseur autrichien de l'anthroposophie, à l'origine des écoles Steiner-Waldorf et de la biodynamie.", wp('Rudolf Steiner')),
    (21623, 'Droits et libertés', 'Henry Dunant', '1828-05-08', '1910-10-30', False, 3, True, "Homme d'affaires genevois bouleversé par la bataille de Solférino ; fondateur de la Croix-Rouge, premier prix Nobel de la paix en 1901.", wp('Henry Dunant')),
    # Troisième série : constructeurs, carrossiers et designers des Belles voitures
    (21624, 'Belles voitures', 'Enzo Ferrari', '1898-02-18', '1988-08-14', False, 3, True, "Pilote puis patron d'écurie à Modène ; la première voiture à son nom sort en 1947. Il donne le nom de son fils, Dino, à une lignée de modèles.", wp('Enzo Ferrari')),
    (21625, 'Belles voitures', 'Ferruccio Lamborghini', '1916-04-28', '1993-02-20', False, 2, True, "Fabricant de tracteurs ; selon le récit le plus répété, mal reçu par Enzo Ferrari, il fonde en 1963 sa propre marque de sportives.", wp('Ferruccio Lamborghini')),
    (21626, 'Belles voitures', 'Carrosserie Bertone', '1912', None, False, 1, False, "Atelier fondé à Turin par Giovanni Bertone ; il forme Giugiaro et Gandini et dessine des voitures pour Alfa Romeo, Lamborghini ou Lancia.", wp('Bertone')),
    (21627, 'Belles voitures', 'Carrozzeria Touring', '1926', None, False, 1, False, "Carrossier de Milan, inventeur du procédé Superleggera : une fine peau d'aluminium sur un treillis de petits tubes.", wp('Carrozzeria Touring Superleggera')),
    (21628, 'Belles voitures', 'Pininfarina', '1930-05-22', None, False, 2, False, "Battista « Pinin » Farina fonde son atelier à Turin ; il dessine la plupart des Ferrari pendant plus de cinquante ans.", wp('Pininfarina')),
    (21629, 'Belles voitures', 'Giorgetto Giugiaro', '1938-08-07', 'en cours', False, 2, True, "Designer italien formé chez Bertone, fondateur d'Italdesign ; on lui doit la Golf, la DeLorean et la Lotus Esprit.", wp('Giorgetto Giugiaro')),
    (21630, 'Belles voitures', 'Marcello Gandini', '1938-08-26', '2024-03-13', False, 2, True, "Designer de Bertone, maître des formes en coin : Miura, Countach, Stratos.", wp('Marcello Gandini')),
]


PAYS_PAR = """
21601 GR|21602 FR|21603 GB|21604 FR|21605 IE|21606 FR|21607 US|21608 US|21609 IT|21610 US|21611 GB|21612 US|21613 US|21614 US
21615 GR|21616 US|21617 FR|21618 US|21619 US|21620 FR|21621 FR|21622 AT|21623 CH
21624 IT|21625 IT|21626 IT|21627 IT|21628 IT|21629 IT|21630 IT
"""
