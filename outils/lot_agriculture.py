# Agriculture (rubrique 28 du tableau des 100 catégories) : domestications, outils, politiques agricoles, en points (sauf la collectivisation).
# La révolution néolithique est dans Révolutions, les famines dans Grandes crises économiques, les engrais chimiques dans Chimie.
# Sources : Wikipédia en français. Numéros 19601 et suivants.
from urllib.parse import quote

AG = 'Agriculture'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_AG = [
    (19601, AG, 'Domestication du blé', '-9500', None, True, 3, False, "Dans le Croissant fertile, on sème l'engrain et l'amidonnier, ancêtres de nos blés.", wp('Blé')),
    (19602, AG, 'Domestication des chèvres et des moutons', '-8500', None, True, 2, False, "Dans les monts Zagros, les premiers troupeaux donnent lait, laine et viande.", wp('Domestication')),
    (19603, AG, 'Domestication du riz', '-7000', None, True, 3, False, "Dans la vallée du Yangzi, en Chine, le riz sauvage devient une culture.", wp('Riz')),
    (19604, AG, 'Domestication du maïs', '-7000', None, True, 2, False, "Au Mexique, une herbe sauvage, le téosinte, devient peu à peu le maïs.", wp('Maïs')),
    (19605, AG, 'La pomme de terre dans les Andes', '-6000', None, True, 2, False, "Les peuples du lac Titicaca cultivent des centaines de variétés.", wp('Pomme de terre')),
    (19606, AG, "L'irrigation en Mésopotamie", '-6000', None, True, 2, False, "Des canaux amènent l'eau du Tigre et de l'Euphrate dans les champs.", wp('Irrigation')),
    (19607, AG, "L'araire", '-4000', None, True, 2, False, "Tirée par des bœufs, elle gratte la terre : on cultive de plus grandes surfaces.", wp('Araire')),
    (19608, AG, 'Domestication du cheval', '-3500', None, True, 2, False, "Dans les steppes du Kazakhstan, les Botaï élèvent des chevaux, peut-être pour leur lait.", wp('Domestication du cheval')),
    (19609, AG, 'La soie', '-2700', None, True, 1, False, "En Chine, on élève le ver à soie ; le secret sera gardé pendant des siècles.", wp('Sériciculture')),
    (19610, AG, 'Le chadouf', '-2000', None, True, 1, False, "En Égypte, un balancier permet de puiser l'eau du Nil pour arroser.", wp('Chadouf')),
    (19611, AG, "L'assolement triennal", '800', None, True, 2, False, "Sous les Carolingiens, on cultive trois soles en rotation : blé, orge ou avoine, puis jachère.", wp('Assolement triennal')),
    (19612, AG, "Le collier d'épaule", '900', None, True, 1, False, "Il permet au cheval de tirer sans s'étrangler : plus de force pour labourer.", wp('Collier d\'épaule')),
    (19613, AG, 'Les chinampas aztèques', '1325', None, True, 1, False, "À Tenochtitlan, des jardins flottants sur le lac donnent plusieurs récoltes par an.", wp('Chinampa')),
    (19614, AG, "L'échange colombien", '1492', None, False, 3, False, "Maïs, pomme de terre, tomate partent vers l'Europe ; blé, chevaux et bœufs vers l'Amérique.", wp('Échange colombien')),
    (19615, AG, "Théâtre d'agriculture d'Olivier de Serres", '1600', None, False, 1, False, "Le grand livre agricole de la France d'Henri IV : « labourage et pâturage ».", wp("Théâtre d'agriculture et mesnage des champs")),
    (19616, AG, 'Le semoir de Jethro Tull', '1701', None, False, 1, False, "L'Anglais sème en lignes régulières au lieu de jeter les graines à la volée.", wp('Jethro Tull (agronome)')),
    (19617, AG, 'La rotation de Norfolk', '1730', None, True, 2, False, "Blé, navets, orge, trèfle : plus de jachère, plus de fourrage, plus de bétail. La révolution agricole anglaise commence.", wp('Révolution agricole')),
    (19618, AG, 'Parmentier et la pomme de terre', '1785-08-24', None, False, 2, False, "Louis XVI porte des fleurs de pomme de terre à sa boutonnière pour la faire aimer des Français.", wp('Antoine Parmentier')),
    (19619, AG, 'La batteuse de Meikle', '1786', None, False, 1, False, "L'Écossais Andrew Meikle mécanise le battage des céréales.", wp('Batteuse')),
    (19620, AG, 'École de Grignon', '1826', None, False, 1, False, "Une des premières écoles d'agronomie en France ; elle deviendra AgroParisTech.", wp('Institut national agronomique Paris-Grignon')),
    (19621, AG, 'La moissonneuse de McCormick', '1831', None, False, 2, False, "Tirée par un cheval, elle remplace des dizaines de faucheurs.", wp('Cyrus McCormick')),
    (19622, AG, 'La charrue en acier de John Deere', '1837', None, False, 2, False, "Elle tranche les sols lourds des Grandes Plaines américaines.", wp('John Deere')),
    (19623, AG, 'La ruée vers le guano', '1840', None, True, 1, False, "Les fientes d'oiseaux des îles du Pérou deviennent un engrais précieux, exporté par bateaux entiers.", wp('Guano')),
    (19624, AG, 'Homestead Act', '1862-05-20', None, False, 2, False, "Les États-Unis donnent 65 hectares à qui les cultive cinq ans : la conquête agricole de l'Ouest.", wp('Homestead Act')),
    (19625, AG, "Création du ministère de l'Agriculture", '1881-11-14', None, False, 1, False, "La France crée un ministère pour les paysans, alors la moitié de la population.", wp("Ministère de l'Agriculture (France)")),
    (19626, AG, 'Premier tracteur à essence', '1892', None, False, 2, False, "John Froelich, dans l'Iowa, monte un moteur à essence sur un châssis.", wp('Tracteur agricole')),
    (19627, AG, 'Le Crédit agricole', '1894', None, False, 1, False, "Une loi crée des caisses locales pour prêter aux agriculteurs.", wp('Crédit agricole')),
    (19628, AG, 'Les jardins ouvriers', '1896', None, False, 1, False, "L'abbé Lemire fonde une ligue pour donner aux ouvriers un potager.", wp('Jardin ouvrier')),
    (19629, AG, 'La révolte des vignerons', '1907-06', None, False, 2, False, "Dans le Languedoc ruiné par le vin frelaté, des centaines de milliers de manifestants ; des soldats refusent de tirer.", wp('Révolte des vignerons de 1907')),
    (19630, AG, 'Naissance de la biodynamie', '1924-06', None, False, 1, False, "Rudolf Steiner donne un cours aux agriculteurs : début de l'agriculture biologique organisée.", wp('Agriculture biodynamique')),
    (19631, AG, 'La collectivisation soviétique', '1929', '1933', False, 3, False, "Staline force les paysans dans des fermes d'État ; la famine qui suit tue des millions de personnes, surtout en Ukraine.", wp('Collectivisation en URSS')),
    (19632, AG, 'Plus de citadins que de ruraux en France', '1931', None, False, 1, False, "Le recensement montre que la France est devenue majoritairement urbaine.", wp('Exode rural')),
    (19633, AG, 'Le maïs hybride', '1933', None, True, 1, False, "Aux États-Unis, les semences hybrides font bondir les rendements ; on doit les racheter chaque année.", wp('Maïs')),
    (19634, AG, 'La moissonneuse-batteuse automotrice', '1938', None, False, 1, False, "Massey-Harris lance une machine qui coupe et bat le grain en avançant seule.", wp('Moissonneuse-batteuse')),
    (19635, AG, 'Le DDT', '1939', None, False, 2, False, "Paul Müller découvre ses effets contre les insectes ; il sera interdit pour ses dégâts sur la nature.", wp('DDT')),
    (19636, AG, 'Création de la FAO', '1945-10-16', None, False, 1, False, "Organisation de l'ONU contre la faim ; le 16 octobre est la Journée mondiale de l'alimentation.", wp("Organisation des Nations unies pour l'alimentation et l'agriculture")),
    (19637, AG, "Loi d'orientation agricole", '1960-08-05', None, False, 1, False, "La France modernise les fermes : remembrement, mécanisation, aide aux jeunes agriculteurs.", wp("Lois d'orientation agricole")),
    (19638, AG, 'Politique agricole commune', '1962-07-30', None, False, 3, False, "L'Europe garantit les prix agricoles : la PAC devient sa première politique commune.", wp('Politique agricole commune')),
    (19639, AG, "Salon international de l'agriculture", '1964', None, False, 1, False, "Premier salon à Paris, devenu un passage obligé des responsables politiques.", wp("Salon international de l'agriculture")),
    (19640, AG, 'La révolution verte en Inde', '1965', None, False, 2, False, "Blés à haut rendement de Norman Borlaug, engrais et irrigation : l'Inde évite la famine.", wp('Révolution verte')),
    (19641, AG, 'Les quotas laitiers', '1984-04-01', None, False, 1, False, "L'Europe limite la production de lait pour arrêter les excédents.", wp('Quota laitier')),
    (19642, AG, 'Le label AB', '1985', None, False, 1, False, "La France crée un logo pour l'agriculture biologique.", wp('Label AB')),
    (19643, AG, 'Robot de traite', '1992', None, False, 1, False, "Premier robot qui trait les vaches tout seul, aux Pays-Bas.", wp('Robot de traite')),
    (19644, AG, 'Via Campesina', '1993', None, False, 1, False, "Des paysans du monde entier s'unissent et défendent la souveraineté alimentaire.", wp('La Via Campesina')),
    (19645, AG, 'Premier aliment OGM', '1994-05-18', None, False, 2, False, "Les États-Unis autorisent la tomate Flavr Savr, qui mûrit sans se ramollir.", wp('Flavr Savr')),
    (19646, AG, 'La réserve mondiale de semences', '2008-02-26', None, False, 1, False, "Dans une montagne du Svalbard, une chambre forte garde des graines du monde entier.", wp('Réserve mondiale de semences du Svalbard')),
    (19647, AG, 'Fin des quotas laitiers', '2015-04-01', None, False, 1, False, "Après trente ans, l'Europe laisse à nouveau produire le lait librement.", wp('Quota laitier')),
    (19648, AG, 'Interdiction des néonicotinoïdes', '2018-09-01', None, False, 1, False, "La France interdit ces insecticides accusés de tuer les abeilles.", wp('Néonicotinoïde')),
    (19649, AG, 'Viande cultivée en laboratoire', '2020-12-02', None, False, 1, False, "Singapour autorise la première vente de viande produite à partir de cellules.", wp('Viande in vitro')),
    (19650, AG, 'La colère des agriculteurs', '2024-01', None, False, 1, False, "Barrages de tracteurs en France et dans toute l'Europe contre les normes, les prix et les traités de libre-échange.", wp('Manifestations d\'agriculteurs en 2024')),
]

NOUVELLES_FAMILLES_AG = {AG: 'tec'}

PAYS_AG = """
19601 TR|19602 IR|19603 CN|19604 MX|19605 PE|19606 IQ|19607 IQ|19608 KZ|19609 CN|19610 EG|19611 FR|19613 MX|19615 FR
19616 GB|19617 GB|19618 FR|19619 GB|19620 FR|19621 US|19622 US|19623 PE|19624 US|19625 FR|19626 US|19627 FR|19628 FR
19629 FR|19630 DE|19631 RU,UA|19632 FR|19633 US|19634 CA|19635 CH|19636 CA|19637 FR|19638 FR|19639 FR|19640 IN|19642 FR
19643 NL|19644 BE|19645 US|19646 NO|19648 FR|19649 SG|19650 FR
"""
