# Grandes entreprises (lot 21) : sources Wikipédia en français
# Barre de la fondation à aujourd'hui, ou jusqu'à la disparition de l'entreprise.
from urllib.parse import quote

GE = 'Grandes entreprises'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_GE = [
    (1392, GE, 'Kongō Gumi', '578', '2006', False, 2, False, "Entreprise japonaise de construction de temples, longtemps la plus ancienne du monde, tenue par la même famille pendant 1 400 ans.", wp('Kongō Gumi')),
    (1393, GE, 'Stora Kopparberg', '1288', '1998', False, 2, False, "Mine de cuivre de Falun, en Suède : un acte de 1288 en fait la plus ancienne société par actions connue. Devenue Stora Enso.", wp('Stora Kopparbergs Bergslags')),
    (1394, GE, 'Compagnie anglaise des Indes orientales', '1600-12-31', '1874-06-01', False, 3, False, "Créée par une charte d'Élisabeth Ire pour le commerce avec l'Asie ; elle finit par gouverner une grande partie de l'Inde, avec sa propre armée.", wp('Compagnie anglaise des Indes orientales')),
    (1395, GE, 'Compagnie néerlandaise des Indes orientales', '1602-03-20', '1799-12-31', False, 3, False, "La VOC : première société dont les actions s'échangent en Bourse, à Amsterdam. Elle domine le commerce des épices.", wp('Compagnie néerlandaise des Indes orientales')),
    (1396, GE, "Compagnie de la baie d'Hudson", '1670-05-02', '2025', False, 2, False, "Fondée pour le commerce des fourrures au Canada, devenue chaîne de grands magasins. Elle ferme ses magasins en 2025 après sa faillite.", wp("Compagnie de la baie d'Hudson")),
    (1397, GE, 'Saint-Gobain', '1665', 'en cours', False, 2, False, "Née de la manufacture royale de glaces voulue par Colbert, qui fournit la galerie des Glaces de Versailles.", wp('Saint-Gobain')),
    (1398, GE, 'Hermès', '1837', 'en cours', False, 2, False, "Sellier-harnacheur parisien devenu maison de luxe.", wp('Hermès International')),
    (1399, GE, 'Siemens', '1847-10-01', 'en cours', False, 2, False, "Fondée à Berlin pour fabriquer des télégraphes, aujourd'hui géant allemand de l'industrie.", wp('Siemens')),
    (1400, GE, 'Lehman Brothers', '1850', '2008-09-15', False, 3, False, "Banque américaine née du commerce du coton. Sa faillite, la plus grosse de l'histoire des États-Unis, aggrave la crise financière de 2008.", wp('Lehman Brothers')),
    (1401, GE, 'Bayer', '1863-08-01', 'en cours', False, 2, False, "Fabricant allemand de colorants, puis de médicaments : il commercialise l'aspirine en 1899.", wp('Bayer')),
    (1402, GE, 'BASF', '1865-04-06', 'en cours', False, 2, False, "Fondée à Mannheim pour les colorants, devenue le premier groupe de chimie du monde.", wp('BASF')),
    (1403, GE, 'Nokia', '1865-05-12', 'en cours', False, 2, False, "Papeterie finlandaise devenue numéro un mondial du téléphone portable, de la fin des années 1990 à 2011.", wp('Nokia')),
    (1404, GE, 'Nestlé', '1866', 'en cours', False, 3, False, "Née à Vevey, en Suisse, avec la farine lactée d'Henri Nestlé ; premier groupe alimentaire du monde.", wp('Nestlé')),
    (1405, GE, 'Mitsubishi', '1870', 'en cours', False, 2, False, "Compagnie maritime d'Iwasaki Yatarō, devenue un immense groupe japonais : banque, chantiers, voitures.", wp('Mitsubishi')),
    (1406, GE, 'Standard Oil', '1870-01-10', '1911', False, 3, False, "Compagnie pétrolière de John D. Rockefeller. Trop puissante, elle est découpée en 34 sociétés sur décision de la Cour suprême, dont les futurs Exxon et Chevron.", wp('Standard Oil')),
    (1407, GE, 'Coca-Cola', '1886-05-08', 'en cours', False, 3, False, "Boisson créée par un pharmacien d'Atlanta, John Pemberton ; la marque devient l'une des plus connues au monde.", wp('Coca-Cola')),
    (1408, GE, 'Michelin', '1889-05-28', 'en cours', False, 2, False, "Fabricant de pneus de Clermont-Ferrand, créateur du guide rouge.", wp('Michelin')),
    (1409, GE, 'Nintendo', '1889-09-23', 'en cours', False, 2, False, "Fabricant de cartes à jouer à Kyoto, devenu géant du jeu vidéo avec Mario et la Game Boy.", wp('Nintendo')),
    (1410, GE, 'General Electric', '1892-04-15', 'en cours', False, 2, False, "Née de la fusion de la société d'Edison avec Thomson-Houston ; longtemps la plus grande entreprise industrielle américaine.", wp('General Electric')),
    (1411, GE, 'Shell', '1907', 'en cours', False, 2, False, "Alliance d'une compagnie pétrolière néerlandaise et d'une compagnie anglaise qui vendait au départ des coquillages.", wp('Shell plc')),
    (1412, GE, "L'Oréal", '1909', 'en cours', False, 2, False, "Fondée par le chimiste Eugène Schueller pour vendre des teintures pour cheveux ; premier groupe de cosmétiques du monde.", wp("L'Oréal")),
    (1413, GE, 'IBM', '1911-06-16', 'en cours', False, 3, False, "Machines à cartes perforées, puis ordinateurs : l'entreprise informatique dominante du XXe siècle.", wp('IBM')),
    (1414, GE, 'Boeing', '1916-07-15', 'en cours', False, 3, False, "Fondé à Seattle par William Boeing ; avec Airbus, il fabrique la plupart des avions de ligne.", wp('Boeing')),
    (1415, GE, 'Danone', '1919', 'en cours', False, 1, False, "Isaac Carasso fabrique des yaourts à Barcelone et donne à l'entreprise le surnom de son fils Daniel.", wp('Danone')),
    (1416, GE, 'TotalEnergies', '1924-03-28', 'en cours', False, 2, False, "Créée par l'État sous le nom de Compagnie française des pétroles ; première entreprise française par le chiffre d'affaires.", wp('TotalEnergies')),
    (1417, GE, 'Unilever', '1929', 'en cours', False, 1, False, "Fusion d'un fabricant néerlandais de margarine et d'un savonnier anglais.", wp('Unilever')),
    (1418, GE, 'Saudi Aramco', '1933', 'en cours', False, 3, False, "Compagnie pétrolière d'Arabie saoudite, nationalisée en 1980 ; elle fait les plus gros bénéfices du monde.", wp('Saudi Aramco')),
    (1419, GE, 'Volkswagen', '1937-05-28', 'en cours', False, 2, False, "Créée par le régime nazi pour la « voiture du peuple », devenue l'un des deux plus grands constructeurs du monde.", wp('Volkswagen')),
    (1420, GE, 'Toyota', '1937-08-28', 'en cours', False, 3, False, "Issue d'un fabricant de métiers à tisser ; premier constructeur automobile du monde en nombre de voitures.", wp('Toyota')),
    (1421, GE, 'Samsung', '1938-03-01', 'en cours', False, 3, False, "Petit commerce de Daegu, devenu le premier groupe de Corée du Sud : téléphones, puces, chantiers navals.", wp('Samsung')),
    (1422, GE, 'IKEA', '1943', 'en cours', False, 2, False, "Créée en Suède par Ingvar Kamprad, 17 ans ; les meubles en kit à monter soi-même.", wp('IKEA')),
    (1423, GE, 'Sony', '1946-05-07', 'en cours', False, 2, False, "Fondée à Tokyo après la guerre ; le Walkman en 1979, la PlayStation en 1994.", wp('Sony')),
    (1424, GE, "McDonald's", '1940', 'en cours', False, 2, False, "Restaurant des frères McDonald en Californie, étendu par Ray Kroc ; plus grande chaîne de restauration du monde.", wp("McDonald's")),
    (1425, GE, 'Walmart', '1962-07-02', 'en cours', False, 3, False, "Supermarchés de Sam Walton dans l'Arkansas ; plus gros chiffre d'affaires du monde et plus grand employeur privé.", wp('Walmart')),
    (1426, GE, 'Premier hypermarché Carrefour', '1963-06-15', None, False, 2, False, "À Sainte-Geneviève-des-Bois : tout sous un même toit, avec un grand parking. Le modèle se répand dans le monde.", wp('Carrefour (entreprise)')),
    (1427, GE, 'Warren Buffett prend Berkshire Hathaway', '1965', None, False, 2, False, "Il transforme une filature en difficulté en société d'investissement, l'une des plus riches du monde.", wp('Berkshire Hathaway')),
    (1428, GE, 'Intel', '1968-07-18', 'en cours', False, 2, False, "Fondée par Robert Noyce et Gordon Moore ; inventeur du microprocesseur en 1971.", wp('Intel')),
    (1429, GE, 'Airbus', '1970-12-18', 'en cours', False, 3, False, "Alliance européenne, surtout française et allemande, pour faire face à Boeing ; premier constructeur d'avions de ligne depuis 2019.", wp('Airbus')),
    (1430, GE, 'Microsoft', '1975-04-04', 'en cours', False, 3, False, "Fondée par Bill Gates et Paul Allen ; Windows équipe la plupart des ordinateurs du monde.", wp('Microsoft')),
    (1431, GE, 'Apple', '1976-04-01', 'en cours', False, 3, False, "Fondée par Steve Jobs et Steve Wozniak ; première entreprise à valoir 1 000 milliards de dollars en Bourse, en 2018.", wp('Apple')),
    (1432, GE, 'Enron', '1985', '2001-12-02', False, 2, False, "Géant américain de l'énergie qui s'effondre quand ses fraudes comptables sont découvertes.", wp('Enron')),
    (1433, GE, 'LVMH', '1987', 'en cours', False, 3, False, "Union de Moët Hennessy et de Louis Vuitton, dirigée par Bernard Arnault : premier groupe de luxe du monde.", wp('LVMH')),
    (1434, GE, 'TSMC', '1987-02-21', 'en cours', False, 3, False, "Fondeur taïwanais qui fabrique les puces des autres ; il produit la plupart des puces les plus avancées du monde.", wp('TSMC')),
    (1435, GE, 'Nvidia', '1993-04-05', 'en cours', False, 3, False, "Fabricant de cartes graphiques devenu indispensable à l'intelligence artificielle ; première entreprise à valoir 5 000 milliards de dollars en Bourse, en 2025.", wp('Nvidia')),
    (1436, GE, 'Amazon', '1994-07-05', 'en cours', False, 3, False, "Librairie en ligne de Jeff Bezos, devenue le géant du commerce en ligne et de l'hébergement informatique.", wp('Amazon')),
    (1437, GE, 'Google', '1998-09-04', 'en cours', False, 3, False, "Moteur de recherche de Larry Page et Sergey Brin, devenu le groupe Alphabet en 2015.", wp('Google')),
    (1438, GE, 'Tencent', '1998-11-11', 'en cours', False, 2, False, "Groupe chinois de Shenzhen : messageries QQ et WeChat, premier éditeur de jeux vidéo du monde.", wp('Tencent')),
    (1439, GE, 'Alibaba', '1999', 'en cours', False, 2, False, "Fondée par Jack Ma à Hangzhou ; son entrée à la Bourse de New York en 2014 bat tous les records.", wp('Alibaba Group')),
    (1440, GE, 'Tesla', '2003-07-01', 'en cours', False, 2, False, "Constructeur californien de voitures électriques, dirigé par Elon Musk depuis 2008.", wp('Tesla (automobile)')),
    (1441, GE, 'Facebook (Meta)', '2004-02-04', 'en cours', False, 3, False, "Réseau social de Mark Zuckerberg ; le groupe, qui possède aussi Instagram et WhatsApp, s'appelle Meta depuis 2021.", wp('Meta Platforms')),
]

NOUVELLES_FAMILLES_3 = {GE: 'tec'}
