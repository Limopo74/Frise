# Objets du quotidien (rubrique 87 du tableau des 100 catégories, famille Vie quotidienne).
# Les grandes inventions, les objets design, les meubles et les montres ont leurs rubriques ; machine à laver, brosse à dents
# et papier toilette sont dans Hygiène. Sources : Wikipédia en français. Numéros 20701 et suivants.
from urllib.parse import quote

OQ = 'Objets du quotidien'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_OQ = [
    (20701, OQ, 'Le miroir', '-6000', None, True, 2, False, "À Çatal Höyük, en Anatolie, des miroirs en obsidienne polie.", wp('Miroir')),
    (20702, OQ, 'La serrure à clé', '-2000', None, True, 2, False, "Les Égyptiens et les Assyriens ferment leurs portes avec des serrures en bois à goupilles.", wp('Serrure')),
    (20703, OQ, 'Le bouton et la boutonnière', '1250', None, True, 2, False, "Au XIIIe siècle, boutons et boutonnières se répandent en Europe : les vêtements deviennent ajustés.", wp('Bouton (habillement)')),
    (20704, OQ, 'La boîte aux lettres', '1653', None, False, 1, False, "Renouard de Villayer installe à Paris des boîtes pour une poste à l'intérieur de la ville.", wp('Boîte aux lettres')),
    (20705, OQ, 'Le parapluie pliant', '1710', None, False, 1, False, "Le marchand parisien Jean Marius reçoit le privilège de vendre un parapluie qui se replie.", wp('Parapluie')),
    (20706, OQ, 'La gomme', '1770', None, False, 1, False, "Le chimiste Joseph Priestley remarque que le caoutchouc efface le crayon.", wp('Gomme (papeterie)')),
    (20707, OQ, 'Le réveil', '1787', None, False, 1, False, "Levi Hutchins fabrique un réveil qui sonne à 4 heures, pour se lever avant le soleil.", wp('Réveil (horloge)')),
    (20708, OQ, 'Le crayon Conté', '1795', None, False, 2, False, "Privé du graphite anglais, Nicolas-Jacques Conté mélange graphite et argile : le crayon moderne.", wp('Nicolas-Jacques Conté')),
    (20709, OQ, "L'imperméable", '1823', None, False, 1, False, "Charles Macintosh colle du caoutchouc entre deux tissus.", wp('Imperméable')),
    (20710, OQ, 'La cuisinière à gaz', '1826', None, False, 1, False, "James Sharp en invente une ; elle remplacera peu à peu le fourneau à bois et à charbon.", wp('Cuisinière')),
    (20711, OQ, 'Les allumettes', '1827', None, False, 2, False, "Le pharmacien John Walker vend les premières allumettes qui s'allument en frottant.", wp('Allumette')),
    (20712, OQ, 'Le taille-crayon', '1828', None, False, 1, False, "Le mathématicien français Bernard Lassimone brevète un taille-crayon.", wp('Taille-crayon')),
    (20713, OQ, "L'épingle de sûreté", '1849-04-10', None, False, 1, False, "Walter Hunt l'invente en tordant un fil de fer, pour payer une dette.", wp('Épingle de sûreté')),
    (20714, OQ, "L'ouvre-boîte", '1858', None, False, 1, False, "Les conserves existent depuis 50 ans ; on les ouvrait au marteau et au burin.", wp('Ouvre-boîte')),
    (20715, OQ, 'Le sac en papier à fond plat', '1871', None, False, 1, False, "Margaret Knight invente la machine qui le fabrique et défend son brevet en justice.", wp('Margaret E. Knight')),
    (20716, OQ, 'Le tire-bouchon', '1795', None, False, 1, False, "Le pasteur anglais Samuel Henshall brevète le premier tire-bouchon.", wp('Tire-bouchon')),
    (20717, OQ, 'Le fer à repasser électrique', '1882', None, False, 1, False, "Henry Seeley le brevète à New York ; on chauffait jusque-là les fers sur le poêle.", wp('Fer à repasser')),
    (20718, OQ, 'Le ventilateur électrique', '1882', None, False, 1, False, "Schuyler Wheeler monte une hélice sur un moteur électrique.", wp('Ventilateur')),
    (20719, OQ, 'Le stylo-plume', '1884', None, False, 2, False, "Lewis Waterman met au point un stylo qui ne fait plus de pâtés.", wp('Stylo-plume')),
    (20720, OQ, 'Le lave-vaisselle', '1886', None, False, 1, False, "Josephine Cochrane, lassée de la vaisselle cassée, l'invente elle-même.", wp('Lave-vaisselle')),
    (20721, OQ, 'Le sèche-cheveux', '1890', None, False, 1, False, "Le coiffeur parisien Alexandre Godefroy invente un séchoir à capuche.", wp('Sèche-cheveux')),
    (20722, OQ, 'La capsule de bouteille', '1892', None, False, 1, False, "William Painter invente la capsule couronne, et bientôt le décapsuleur.", wp('Capsule de bouteille')),
    (20723, OQ, 'Le trombone', '1893', None, True, 1, False, "Une publicité montre déjà le modèle Gem à double boucle ; on l'a longtemps cru inventé par un Norvégien.", wp('Trombone (bureau)')),
    (20724, OQ, 'La lampe de poche', '1899', None, False, 1, False, "Une pile, une ampoule et un tube : la lampe portative est vendue par Eveready.", wp('Lampe de poche')),
    (20725, OQ, "L'aspirateur", '1901', None, False, 2, False, "Hubert Booth invente à Londres un aspirateur géant tiré par des chevaux ; les modèles domestiques suivent.", wp('Aspirateur')),
    (20726, OQ, 'La machine à expresso', '1901', None, False, 1, False, "Luigi Bezzera brevète à Milan une machine qui fait passer la vapeur sous pression dans le café.", wp('Machine à expresso')),
    (20727, OQ, 'La climatisation', '1902', None, False, 2, False, "Willis Carrier refroidit l'air d'une imprimerie de Brooklyn pour contrôler l'humidité.", wp('Climatisation')),
    (20728, OQ, 'Le cintre en fil de fer', '1903', None, False, 1, False, "Albert Parkhouse, faute de patères, plie un fil de fer en forme d'épaules.", wp('Cintre')),
    (20729, OQ, 'La bouteille Thermos', '1904', None, False, 1, False, "Une bouteille à double paroi sous vide garde le chaud et le froid.", wp('Bouteille isotherme')),
    (20730, OQ, 'Le sachet de thé', '1908', None, False, 1, False, "Le marchand Thomas Sullivan envoie des échantillons dans des sachets de soie ; les clients les plongent dans l'eau.", wp('Sachet de thé')),
    (20731, OQ, 'Le réfrigérateur domestique', '1913', None, False, 2, False, "Le Domelre, à Chicago, se pose sur une glacière ; Frigidaire suivra.", wp('Réfrigérateur')),
    (20732, OQ, 'Le grille-pain automatique', '1919', None, False, 1, False, "Charles Strite invente le grille-pain qui éjecte les tartines.", wp('Grille-pain')),
    (20733, OQ, 'Les lunettes de soleil', '1929', None, False, 1, False, "Foster Grant les vend sur les plages d'Atlantic City.", wp('Lunettes de soleil')),
    (20734, OQ, 'Le ruban adhésif transparent', '1930', None, False, 1, False, "Richard Drew, chez 3M, invente le Scotch.", wp('Ruban adhésif')),
    (20735, OQ, 'Le moulin-légumes Moulinex', '1932', None, False, 1, False, "Jean Mantelet invente un presse-purée parce que celle de sa femme a des grumeaux.", wp('Moulinex')),
    (20736, OQ, 'Le chariot de supermarché', '1937', None, False, 1, False, "Sylvan Goldman met deux paniers sur une chaise pliante à roulettes.", wp('Chariot de supermarché')),
    (20737, OQ, 'Le stylo à bille', '1938', None, False, 2, False, "Le journaliste hongrois László Bíró brevète un stylo à bille ; Bic le rendra bon marché.", wp('Stylo à bille')),
    (20738, OQ, 'Les bas nylon', '1940-05-15', None, False, 2, False, "Le jour de leur mise en vente aux États-Unis, la ruée est telle que quatre millions de paires partent en quelques jours.", wp('Bas (vêtement)')),
    (20739, OQ, 'Le Tupperware', '1946', None, False, 1, False, "Des boîtes en plastique hermétiques, vendues pendant des réunions à domicile.", wp('Tupperware')),
    (20740, OQ, 'La télécommande', '1950', None, False, 1, False, "La « Lazy Bones » de Zenith, reliée au téléviseur par un fil.", wp('Télécommande')),
    (20741, OQ, 'Le Livre de Poche', '1953-02-09', None, False, 2, False, "Hachette lance des romans à petit prix ; le premier est Kœnigsmark de Pierre Benoit.", wp('Le Livre de poche')),
    (20742, OQ, 'La poêle Tefal', '1956', None, False, 1, False, "Marc Grégoire colle du Téflon sur l'aluminium : une poêle où rien n'attache.", wp('Tefal')),
    (20743, OQ, 'La pile alcaline', '1959', None, False, 1, False, "Lewis Urry met au point une pile qui dure bien plus longtemps.", wp('Pile alcaline')),
    (20744, OQ, "La canette en aluminium", '1959-01-22', None, False, 1, False, "La brasserie Coors lance la canette d'aluminium en deux pièces, légère et recyclable.", wp('Canette (boisson)')),
    (20745, OQ, 'Le sac plastique', '1965', None, False, 2, False, "L'ingénieur suédois Sten Thulin brevète le sac de caisse en polyéthylène.", wp('Sac plastique')),
    (20746, OQ, 'La valise à roulettes', '1970', None, False, 1, False, "Bernard Sadow met des roulettes à une valise après avoir vu un ouvrier pousser une machine sur un chariot.", wp('Valise')),
    (20747, OQ, 'Le Thermomix', '1971', None, False, 1, False, "Vorwerk lance un robot qui mixe et cuit à la fois.", wp('Thermomix')),
    (20748, OQ, 'Le code-barres', '1974-06-26', None, False, 2, False, "Un paquet de chewing-gums est le premier produit scanné en caisse, dans l'Ohio.", wp('Code-barres')),
    (20749, OQ, 'La clé USB', '2000', None, False, 1, False, "Une petite mémoire qui se branche partout remplace la disquette.", wp('Clé USB')),
    (20750, OQ, 'La liseuse Kindle', '2007-11-19', None, False, 1, False, "Amazon lance une liseuse à encre électronique qui télécharge les livres.", wp('Amazon Kindle')),
]

NOUVELLES_FAMILLES_OQ = {OQ: 'quo'}

PAYS_OQ = """
20701 TR|20702 EG|20703 DE|20704 FR|20705 FR|20706 GB|20707 US|20708 FR|20709 GB|20710 GB|20711 GB|20712 FR|20713 US
20714 US|20715 US|20716 GB|20717 US|20718 US|20719 US|20720 US|20721 FR|20722 US|20723 US|20724 US|20725 GB|20726 IT
20727 US|20728 US|20729 DE|20730 US|20731 US|20732 US|20733 US|20734 US|20735 FR|20736 US|20737 HU|20738 US|20739 US
20740 US|20741 FR|20742 FR|20743 US|20744 US|20745 SE|20746 US|20747 DE|20748 US|20749 IL|20750 US
"""
