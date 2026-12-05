# Courants de mode, troisième lot : surtout avant 1720 (la rubrique commençait à la robe à la française), plus quelques jalons manquants.
# Déjà ailleurs : Mercure galant (Grands journaux), les stylistes (Worth, Chanel…). Numéros 20901 et suivants.
from urllib.parse import quote

CM = 'Courants de mode'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_CM3 = [
    (20901, CM, 'Le chiton et le péplos', '-600', None, True, 1, False, "En Grèce, on s'habille d'une pièce de tissu drapée et retenue par des fibules.", wp('Chiton')),
    (20902, CM, 'La toge romaine', '-200', None, True, 2, False, "Réservée aux citoyens, elle dit le rang de celui qui la porte par sa bande pourpre.", wp('Toge')),
    (20903, CM, 'La loi Oppia', '-215', '-195', False, 1, False, "Rome interdit aux femmes l'or et les étoffes teintes en temps de guerre ; elles obtiennent son abrogation.", wp('Lex Oppia')),
    (20904, CM, 'Le pourpoint et les poulaines', '1340', None, True, 2, False, "Les vêtements d'homme raccourcissent et se cintrent ; les chaussures s'allongent en pointe.", wp('Poulaine')),
    (20905, CM, 'Le hennin à la cour de Bourgogne', '1430', None, True, 1, False, "Les dames portent de hauts bonnets coniques ; la cour de Bourgogne donne le ton à l'Europe.", wp('Hennin')),
    (20906, CM, 'Le vertugadin', '1470', None, True, 1, False, "Né en Espagne, ce jupon à cerceaux donne aux jupes une forme de cloche.", wp('Vertugadin')),
    (20907, CM, 'Les crevés', '1500', None, True, 1, False, "Venue des mercenaires suisses et allemands, la mode des tissus tailladés laisse voir la doublure.", wp('Crevé (habillement)')),
    (20908, CM, "Le noir de la cour d'Espagne", '1550', None, True, 2, False, "Sous Philippe II, le noir austère devient le signe d'élégance de toute l'Europe.", wp('Mode espagnole')),
    (20909, CM, 'La fraise', '1560', '1630', True, 2, False, "Ce grand col plissé et empesé encadre le visage des hommes et des femmes.", wp('Fraise (costume)')),
    (20910, CM, 'La perruque', '1670', None, True, 2, False, "Louis XIV adopte la grande perruque ; la cour et l'Europe suivent pendant un siècle.", wp('Perruque')),
    (20911, CM, 'La coiffure à la Fontange', '1680', '1710', True, 1, False, "Une coiffure haute en dentelle, du nom d'une favorite de Louis XIV.", wp('Fontange')),
    (20912, CM, 'La Galerie des modes', '1778', '1787', False, 1, False, "Des gravures en couleurs montrent chaque nouveauté : la mode se diffuse par l'image.", wp('Galerie des Modes et Costumes français')),
    (20913, CM, 'La chemise à la reine', '1783', None, False, 1, False, "Peinte par Vigée Le Brun en robe de mousseline, Marie-Antoinette fait scandale.", wp('Marie-Antoinette en chemise')),
    (20914, CM, 'Les sans-culottes', '1792', None, False, 2, False, "Le pantalon de l'ouvrier, opposé à la culotte des nobles, devient un signe politique.", wp('Sans-culottes')),
    (20915, CM, 'Les premiers mannequins vivants', '1853', None, False, 1, False, "Chez Gagelin à Paris, Marie Vernet présente les châles sur elle ; elle épousera Worth.", wp('Marie Vernet Worth')),
    (20916, CM, 'La Chambre syndicale de la couture', '1868', None, False, 2, False, "Worth organise les couturiers parisiens : la haute couture devient une institution.", wp('Fédération de la haute couture et de la mode')),
    (20917, CM, 'Le japonisme dans la mode', '1870', None, True, 1, False, "Kimonos et motifs japonais inspirent robes d'intérieur et tissus à Paris.", wp('Japonisme')),
    (20918, CM, 'Le wax en Afrique de l\'Ouest', '1890', None, True, 2, False, "Des tissus imprimés hollandais, inspirés du batik, deviennent l'emblème des élégantes africaines.", wp('Wax (tissu)')),
    (20919, CM, 'La petite robe noire', '1926-10', None, False, 2, False, "Vogue compare la robe noire de Chanel à la Ford T : simple, pour toutes.", wp('Petite robe noire')),
    (20920, CM, 'Le tee-shirt sort des dessous', '1951', None, False, 1, False, "Marlon Brando le porte seul dans Un tramway nommé Désir ; il devient un vêtement.", wp('T-shirt')),
    (20921, CM, 'Le tailleur Chanel', '1954-02-05', None, False, 2, False, "À 70 ans, Chanel rouvre sa maison ; son tailleur en tweed devient un classique.", wp('Tailleur Chanel')),
    (20922, CM, 'La bataille de Versailles', '1973-11-28', None, False, 1, False, "Un défilé oppose couturiers français et stylistes américains, qui créent la surprise.", wp('Bataille de Versailles (défilé de mode)')),
    (20923, CM, 'Fashion Revolution', '2014-04-24', None, False, 1, False, "Un an après le Rana Plaza, le mouvement demande « Qui a fait mes vêtements ? ».", wp('Fashion Revolution')),
    (20924, CM, 'La seconde main en ligne', '2008', None, False, 1, False, "Vinted naît en Lituanie ; acheter des vêtements d'occasion devient courant.", wp('Vinted')),
]

PAYS_CM3 = """
20901 GR|20902 IT|20903 IT|20904 FR|20905 FR,BE|20906 ES|20907 DE,CH|20908 ES|20909 ES,FR|20910 FR|20911 FR|20912 FR
20913 FR|20914 FR|20915 FR|20916 FR|20917 FR,JP|20918 NL,GH|20919 FR|20920 US|20921 FR|20922 FR,US|20923 GB|20924 LT
"""
