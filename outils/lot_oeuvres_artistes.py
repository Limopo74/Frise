# Œuvres et artistes, lot 1 : peintres absents (dont cinq femmes) et chefs-d'œuvre de peintres déjà présents.
# Dates des peintres vérifiées sur le web (Wikipédia, Britannica, musées) ; dates des tableaux : dates
# couramment admises par les musées qui les conservent. Numéros 22520 et suivants.
from urllib.parse import quote

PE = 'Peintres'
CP = "Chefs-d'œuvre de la peinture"


def rech(terme):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(terme)


LOT_OA1 = [
    # Peintres
    (22520, PE, 'Rosa Bonheur', '1822-03-16', '1899-05-25', False, 2, True, "La grande peintre animalière du XIXe siècle ; première femme artiste décorée de la Légion d'honneur, en 1865.", rech('Rosa Bonheur')),
    (22521, PE, 'Henri Rousseau, le Douanier', '1844-05-21', '1910-09-02', False, 2, True, "Employé de l'octroi de Paris, peintre autodidacte de jungles rêvées ; il devient le modèle de l'art naïf.", rech('Henri Rousseau')),
    (22522, PE, 'Gustave Caillebotte', '1848-08-19', '1894-02-21', False, 2, True, "Peintre impressionniste au style plus réaliste, et mécène de ses amis : il lègue sa collection à l'État.", rech('Gustave Caillebotte')),
    (22523, PE, 'Hilma af Klint', '1862-10-26', '1944-10-21', False, 2, True, "Peintre suédoise : ses grands tableaux abstraits de 1906, inspirés par le spiritisme, précèdent ceux de Kandinsky ; ils ne sont montrés qu'à partir des années 1980.", rech('Hilma af Klint')),
    (22524, PE, 'Paul Signac', '1863-11-11', '1935-08-15', False, 1, True, "Avec Seurat, il invente le pointillisme ; il peint ports et bords de mer en petites touches de couleur pure.", rech('Paul Signac')),
    (22525, PE, 'Suzanne Valadon', '1865-09-23', '1938-04-07', False, 2, True, "Modèle de Renoir et Toulouse-Lautrec devenue peintre ; première femme admise au Salon de la Société nationale des beaux-arts, en 1894. Mère du peintre Maurice Utrillo.", rech('Suzanne Valadon')),
    (22526, PE, 'Francis Bacon (peintre)', '1909-10-28', '1992-04-28', False, 2, True, "Peintre britannique né à Dublin, aux figures déformées et tourmentées ; à ne pas confondre avec le philosophe du XVIIe siècle.", rech('Francis Bacon (artiste)')),
    (22527, PE, 'Lucian Freud', '1922-12-08', '2011-07-20', False, 1, True, "Petit-fils de Sigmund Freud, grand portraitiste britannique des corps et des visages, peints sans complaisance.", rech('Lucian Freud')),
    (22528, PE, 'Gerhard Richter', '1932-02-09', 'en cours', False, 2, True, "Peintre allemand qui passe de la peinture d'après photographie floue à l'abstraction pure.", rech('Gerhard Richter')),
    (22529, PE, 'David Hockney', '1937-07-09', '2026-06-11', False, 2, True, "Peintre britannique des piscines californiennes, puis des paysages du Yorkshire et de Normandie, jusqu'aux dessins sur tablette.", rech('David Hockney')),
    (22530, PE, 'Keith Haring', '1958-05-04', '1990-02-16', False, 2, True, "Ses silhouettes simples, d'abord dessinées à la craie dans le métro de New York, deviennent un langage connu partout ; mort du sida à 31 ans.", rech('Keith Haring')),
    # Chefs-d'œuvre
    (22531, CP, 'Le Printemps de Botticelli', '1478', None, True, 3, False, "Vénus, les Grâces et Flore dans un jardin d'orangers, aux Offices de Florence. Peint vers 1478-1482.", rech('Le Printemps (Botticelli)')),
    (22532, CP, 'La Tour de Babel de Bruegel', '1563', None, False, 2, False, "La tour inachevée, immense, pleine d'ouvriers ; au musée d'Histoire de l'art de Vienne.", rech('La Tour de Babel (Bruegel, Vienne)')),
    (22533, CP, 'Le Bœuf écorché', '1655', None, False, 2, False, "Rembrandt peint une carcasse suspendue comme un grand sujet ; au Louvre.", rech('Le Bœuf écorché')),
    (22534, CP, 'La Laitière', '1658', None, True, 3, False, "Une servante verse du lait dans la lumière d'une fenêtre ; au Rijksmuseum d'Amsterdam. Date approximative.", rech('La Laitière (Vermeer)')),
    (22535, CP, "L'Escarpolette", '1767', None, False, 2, False, "Fragonard : une jeune femme sur une balançoire envoie sa chaussure en l'air ; à la Wallace Collection de Londres.", rech("Les Hasards heureux de l'escarpolette")),
    (22536, CP, 'La Grande Odalisque', '1814', None, False, 2, False, "Le nu d'Ingres au dos trop long, qui choque au Salon ; au Louvre.", rech('La Grande Odalisque')),
    (22537, CP, 'Le Désespéré', '1843', None, True, 1, False, "Autoportrait de Courbet jeune, les mains dans les cheveux. Peint vers 1843-1845.", rech('Le Désespéré')),
    (22538, CP, 'Le Marché aux chevaux', '1853', None, False, 1, False, "Immense tableau de Rosa Bonheur, triomphe au Salon de 1853 ; au Metropolitan Museum de New York.", rech('Le Marché aux chevaux (Rosa Bonheur)')),
    (22539, CP, 'Des glaneuses', '1857', None, False, 2, False, "Millet peint trois paysannes qui ramassent les épis oubliés ; au musée d'Orsay.", rech('Des glaneuses')),
    (22540, CP, "L'Angélus", '1857', None, False, 2, False, "Deux paysans prient dans un champ au son de la cloche ; peint de 1857 à 1859, au musée d'Orsay.", rech("L'Angélus (Millet)")),
    (22541, CP, 'Les Raboteurs de parquet', '1875', None, False, 2, False, "Caillebotte peint des ouvriers au travail, refusé au Salon puis montré à l'exposition impressionniste de 1876 ; au musée d'Orsay.", rech('Les Raboteurs de parquet')),
    (22542, CP, 'Le Déjeuner des canotiers', '1880', None, False, 2, False, "Les amis de Renoir sur une terrasse au bord de la Seine, peints en 1880-1881 ; à la Phillips Collection de Washington.", rech('Le Déjeuner des canotiers')),
    (22543, CP, 'Les Tournesols', '1888-08', None, False, 3, False, "Van Gogh peint à Arles une série de bouquets de tournesols pour décorer la chambre de Gauguin.", rech('Les Tournesols (Van Gogh)')),
    (22544, CP, 'La Chambre à Arles', '1888-10', None, False, 2, False, "Van Gogh peint sa chambre de la Maison jaune, en couleurs pures ; il en fera trois versions.", rech('La Chambre à Arles')),
    (22545, CP, 'Les Joueurs de cartes', '1890', None, True, 2, False, "Série de Cézanne : des paysans d'Aix, immobiles, autour d'une table. Peints vers 1890-1895.", rech('Les Joueurs de cartes (Cézanne)')),
    (22546, CP, "D'où venons-nous ? Que sommes-nous ? Où allons-nous ?", '1897', None, False, 2, False, "Grande frise de Gauguin peinte à Tahiti, comme un testament ; au musée des Beaux-Arts de Boston.", rech("D'où venons-nous ? Que sommes-nous ? Où allons-nous ?")),
    (22547, CP, 'Le Rêve du Douanier Rousseau', '1910', None, False, 1, False, "Une femme sur un divan au milieu d'une jungle, son dernier tableau, exposé en mars 1910 ; au MoMA de New York.", rech('Le Rêve (Henri Rousseau)')),
    (22548, CP, 'La Danse de Matisse', '1910', None, False, 3, False, "Cinq danseurs rouges sur fond bleu et vert, commandés par le collectionneur russe Chtchoukine ; au musée de l'Ermitage.", rech('La Danse (Matisse)')),
    (22549, CP, 'Moi et le village', '1911', None, False, 2, False, "Chagall à Paris peint ses souvenirs de Biélorussie : une vache, un paysan, une église ; au MoMA.", rech('Moi et le village')),
    (22550, CP, 'Trois études de figures au pied d’une crucifixion', '1944', None, False, 1, False, "Le triptyque de Francis Bacon, montré à Londres en 1945, qui le fait connaître ; à la Tate Britain.", rech('Trois études de figures au pied d’une crucifixion')),
    (22551, CP, 'Le Fils de l’homme', '1964', None, False, 2, False, "Autoportrait de Magritte en chapeau melon, le visage caché par une pomme verte.", rech("Le Fils de l'homme")),
    (22552, CP, 'A Bigger Splash', '1967', None, False, 2, False, "Hockney peint l'éclaboussure d'un plongeon dans une piscine de Californie ; à la Tate Britain.", rech('A Bigger Splash')),
]


PAYS_OA1 = """
22520 FR|22521 FR|22522 FR|22523 SE|22524 FR|22525 FR|22526 GB,IE|22527 GB,DE|22528 DE|22529 GB|22530 US|22531 IT|22532 BE,AT|22533 NL,FR|22534 NL|22535 FR,GB|22536 FR|22537 FR|22538 FR,US|22539 FR|22540 FR|22541 FR|22542 FR,US|22543 FR,NL|22544 FR,NL|22545 FR|22546 PF,US|22547 FR,US|22548 FR,RU|22549 FR,BY|22550 GB|22551 BE|22552 US,GB
"""
