# Hygiène (rubrique 82 du tableau des 100 catégories, famille Vie quotidienne) : eau, bains, toilettes, savons et soins du corps.
# Semmelweis, Snow et l'antisepsie sont dans Grandes épidémies et Médecine. Sources : Wikipédia en français.
# Numéros 20201 et suivants.
from urllib.parse import quote

HY = 'Hygiène'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_HY = [
    (20201, HY, 'Le savon babylonien', '-2800', None, True, 2, False, "Des tablettes décrivent un mélange de graisse et de cendres pour laver la laine.", wp('Savon')),
    (20202, HY, 'Les égouts de Mohenjo-daro', '-2500', None, True, 2, False, "Dans la vallée de l'Indus, les maisons ont des salles d'eau reliées à des égouts couverts.", wp('Mohenjo-daro')),
    (20203, HY, 'La Cloaca Maxima', '-600', None, True, 2, False, "Le grand égout de Rome, construit sous les rois, fonctionne encore en partie.", wp('Cloaca Maxima')),
    (20204, HY, 'Le premier aqueduc de Rome', '-312', None, False, 2, False, "L'Aqua Appia amène l'eau des sources ; onze aqueducs suivront.", wp('Aqua Appia')),
    (20205, HY, 'Les thermes de Caracalla', '216', None, False, 2, False, "Des bains publics géants où 1 600 Romains se lavent, nagent et se retrouvent.", wp('Thermes de Caracalla')),
    (20206, HY, 'Les étuves de Paris', '1292', None, False, 1, False, "Paris compte 26 bains publics ; on s'y lave, on y mange, on y fait la fête.", wp('Étuves (bains)')),
    (20207, HY, 'La brosse à dents chinoise', '1498', None, False, 2, False, "Un brevet chinois décrit une brosse en poils de porc sur un manche en os.", wp('Brosse à dents')),
    (20208, HY, "La peur de l'eau", '1550', None, True, 2, False, "On croit que l'eau ouvre la peau aux maladies : les étuves ferment, on se « lave » avec du linge propre.", wp("Histoire de l'hygiène")),
    (20209, HY, 'Le hammam de Çemberlitaş', '1584', None, False, 1, False, "À Istanbul, Sinan construit un hammam toujours ouvert ; le bain reste au cœur de la vie ottomane.", wp('Hammam')),
    (20210, HY, 'Les bains publics japonais', '1591', None, True, 1, False, "Le premier sentō ouvre à Edo : se baigner ensemble devient une habitude quotidienne.", wp('Sentō')),
    (20211, HY, 'La chasse d\'eau de Harington', '1596', None, False, 2, False, "John Harington, filleul d'Élisabeth Ire, invente un cabinet à chasse d'eau pour son château.", wp('John Harington')),
    (20212, HY, 'Le savon de Marseille', '1688-10-05', None, False, 2, False, "Un édit de Colbert fixe sa recette : uniquement des huiles d'olive pures.", wp('Savon de Marseille')),
    (20213, HY, "L'eau de Cologne", '1709', None, False, 1, False, "Jean-Marie Farina crée à Cologne une eau parfumée qui fait le tour des cours d'Europe.", wp('Eau de Cologne')),
    (20214, HY, 'Le bidet', '1710', None, True, 1, False, "Apparu en France, il se répand dans les maisons aisées du XVIIIe siècle.", wp('Bidet')),
    (20215, HY, 'Le siphon de Cummings', '1775', None, False, 2, False, "Alexander Cummings brevète le coude en S qui garde l'eau et bloque les odeurs.", wp('Siphon (plomberie)')),
    (20216, HY, 'La brosse à dents de William Addis', '1780', None, False, 1, False, "En prison, il fabrique une brosse avec un os et des poils ; il en fera une industrie.", wp('Brosse à dents')),
    (20217, HY, "L'eau de Javel", '1789', None, False, 2, False, "Fabriquée dans le village de Javel, près de Paris, d'après les travaux de Berthollet sur le chlore.", wp('Eau de Javel')),
    (20218, HY, 'Les vespasiennes', '1834', None, False, 1, False, "Le préfet Rambuteau installe des urinoirs publics dans les rues de Paris.", wp('Vespasienne')),
    (20219, HY, 'Le rapport de Villermé', '1840', None, False, 1, False, "Le médecin décrit les logements sales et le travail des enfants dans les usines textiles.", wp('Louis René Villermé')),
    (20220, HY, "L'aqueduc de Croton", '1842-07-04', None, False, 1, False, "New York reçoit enfin de l'eau propre, venue de 66 km au nord.", wp('Old Croton Aqueduct')),
    (20221, HY, 'Les bains et lavoirs publics', '1851-02-03', None, False, 1, False, "Une loi aide les communes à construire des bains et des lavoirs pour les ouvriers.", wp('Lavoir')),
    (20222, HY, 'Les égouts de Belgrand', '1854', None, False, 2, False, "Sous Haussmann, l'ingénieur Eugène Belgrand creuse un réseau de 600 km d'égouts à Paris.", wp('Égouts de Paris')),
    (20223, HY, 'Le papier toilette', '1857', None, False, 1, False, "Joseph Gayetty vend à New York le premier papier fait exprès, feuille par feuille.", wp('Papier toilette')),
    (20224, HY, 'La Grande Puanteur', '1858', None, False, 2, False, "L'été, la Tamise pue tant que le Parlement vote les égouts de Joseph Bazalgette.", wp('Grande Puanteur')),
    (20225, HY, 'Les douches de Delabost', '1872', None, False, 1, False, "À la prison de Rouen, le médecin Merry Delabost invente la douche collective, plus économe que le bain.", wp('Merry Delabost')),
    (20226, HY, 'Les fontaines Wallace', '1872', None, False, 2, False, "Un mécène anglais offre à Paris des fontaines d'eau potable gratuites.", wp('Fontaine Wallace')),
    (20227, HY, 'Les poubelles', '1883-11-24', None, False, 2, False, "Le préfet Eugène Poubelle oblige les Parisiens à mettre leurs ordures dans des boîtes ; elles prennent son nom.", wp('Eugène Poubelle')),
    (20228, HY, 'Le premier déodorant', '1888', None, False, 1, False, "Mum, une crème vendue à Philadelphie.", wp('Déodorant')),
    (20229, HY, "Le tout-à-l'égout", '1894-07-10', None, False, 2, False, "Une loi oblige les immeubles de Paris à envoyer eaux usées et matières dans les égouts.", wp("Tout-à-l'égout")),
    (20230, HY, 'Le dentifrice en tube', '1896', None, False, 1, False, "Colgate vend le dentifrice dans un tube souple, comme la peinture.", wp('Dentifrice')),
    (20231, HY, 'Le rasoir Gillette', '1901', None, False, 1, False, "King Gillette invente le rasoir à lames jetables.", wp('Gillette (entreprise)')),
    (20232, HY, 'Loi sur la santé publique', '1902-02-15', None, False, 1, False, "Les communes françaises doivent veiller à l'eau potable et à la salubrité.", wp('Loi du 15 février 1902')),
    (20233, HY, 'Le shampoing', '1903', None, False, 1, False, "Hans Schwarzkopf vend une poudre à cheveux soluble à Berlin.", wp('Shampoing')),
    (20234, HY, 'La lessive Persil', '1907', None, False, 1, False, "Première lessive qui blanchit toute seule, sans frotter.", wp('Persil (lessive)')),
    (20235, HY, "Le chlore dans l'eau potable", '1908', None, False, 2, False, "Jersey City désinfecte son eau au chlore ; la typhoïde recule.", wp('Chloration de l\'eau')),
    (20236, HY, 'La machine à laver électrique', '1908', None, False, 2, False, "La Thor, à Chicago, fait tourner le linge avec un moteur.", wp('Lave-linge')),
    (20237, HY, 'La serviette hygiénique jetable', '1920', None, False, 1, False, "Kotex, née d'un pansement de guerre en cellulose.", wp('Serviette hygiénique')),
    (20238, HY, 'Le coton-tige', '1923', None, False, 1, False, "Leo Gerstenzang voit sa femme enrouler du coton sur un cure-dent.", wp('Coton-tige')),
    (20239, HY, 'Le Kleenex', '1924', None, False, 1, False, "D'abord pour se démaquiller, il devient le mouchoir jetable.", wp('Kleenex')),
    (20240, HY, 'Le tampon Tampax', '1936', None, False, 1, False, "Commercialisé aux États-Unis après le brevet d'un médecin.", wp('Tampon hygiénique')),
    (20241, HY, 'La brosse à dents en nylon', '1938', None, False, 1, False, "Les poils de nylon remplacent les poils de porc.", wp('Brosse à dents')),
    (20242, HY, "Le fluor dans l'eau", '1945-01-25', None, False, 1, False, "Grand Rapids, aux États-Unis, ajoute du fluor à l'eau contre les caries.", wp("Fluoration de l'eau")),
    (20243, HY, 'La brosse à dents électrique', '1954', None, False, 1, False, "Inventée en Suisse par Philippe-Guy Woog.", wp('Brosse à dents électrique')),
    (20244, HY, 'Les couches jetables Pampers', '1961', None, False, 2, False, "Procter & Gamble lance des couches à jeter : fin des langes lavés à la main.", wp('Pampers')),
    (20245, HY, 'Les toilettes lavantes', '1980', None, False, 1, False, "Toto lance le Washlet au Japon, aujourd'hui dans la majorité des foyers japonais.", wp('Toilettes japonaises')),
    (20246, HY, 'La Sanisette', '1981', None, False, 1, False, "Jean-Claude Decaux installe à Paris des toilettes publiques qui se nettoient seules.", wp('Sanisette')),
    (20247, HY, 'Le gel hydroalcoolique', '1995', None, False, 2, False, "À l'hôpital de Genève, Didier Pittet le généralise ; l'OMS le diffuse dans le monde.", wp('Solution hydroalcoolique')),
    (20248, HY, 'Journée mondiale du lavage des mains', '2008-10-15', None, False, 1, False, "Se laver les mains au savon sauverait des centaines de milliers d'enfants chaque année.", wp('Journée mondiale du lavage des mains')),
    (20249, HY, "Le droit à l'eau", '2010-07-28', None, False, 2, False, "L'ONU reconnaît l'accès à l'eau potable et à l'assainissement comme un droit humain.", wp("Droit à l'eau")),
    (20250, HY, 'Journée mondiale des toilettes', '2013-11-19', None, False, 1, False, "L'ONU rappelle que des milliards de personnes n'ont pas de toilettes sûres.", wp('Journée mondiale des toilettes')),
]

NOUVELLES_FAMILLES_HY = {HY: 'quo'}

PAYS_HY = """
20201 IQ|20202 PK|20203 IT|20204 IT|20205 IT|20206 FR|20207 CN|20208 FR|20209 TR|20210 JP|20211 GB|20212 FR|20213 DE
20214 FR|20215 GB|20216 GB|20217 FR|20218 FR|20219 FR|20220 US|20221 FR|20222 FR|20223 US|20224 GB|20225 FR|20226 FR
20227 FR|20228 US|20229 FR|20230 US|20231 US|20232 FR|20233 DE|20234 DE|20235 US|20236 US|20237 US|20238 US|20239 US
20240 US|20241 US|20242 US|20243 CH|20244 US|20245 JP|20246 FR|20247 CH
"""
