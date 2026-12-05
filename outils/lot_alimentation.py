# Alimentation (rubrique 79 du tableau des 100 catégories) : aliments, boissons, cuisine, habitudes et labels.
# Domestications dans Agriculture ; conserve et micro-ondes dans Inventions ; Coca-Cola et McDonald's dans Grandes entreprises.
# Sources : Wikipédia en français. Numéros 20001 et suivants.
from urllib.parse import quote

AL = 'Alimentation'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_AL = [
    (20001, AL, 'Le plus ancien pain connu', '-12400', None, True, 2, False, "En Jordanie, des chasseurs-cueilleurs cuisent une galette de céréales sauvages, avant même l'agriculture.", wp('Pain')),
    (20002, AL, 'Le vin en Géorgie', '-6000', None, True, 2, False, "Des jarres du Caucase gardent les plus anciennes traces de vin de raisin.", wp('Histoire du vin')),
    (20003, AL, 'Le fromage', '-5500', None, True, 2, False, "En Pologne, des poteries percées servaient à égoutter le lait caillé.", wp('Fromage')),
    (20004, AL, 'La bière', '-4000', None, True, 2, False, "En Mésopotamie, la bière d'orge se boit à la paille ; elle a sa déesse, Ninkasi.", wp('Histoire de la bière')),
    (20005, AL, 'Les plus anciennes nouilles', '-2000', None, True, 1, False, "Un bol de nouilles de millet de 4 000 ans retrouvé sous une coulée de boue, en Chine.", wp('Nouilles')),
    (20006, AL, 'Le cacao en Amérique', '-1500', None, True, 2, False, "Olmèques puis Mayas boivent le cacao, amer et épicé ; ses fèves serviront de monnaie.", wp('Histoire du chocolat')),
    (20007, AL, 'Le sucre cristallisé', '350', None, True, 2, False, "En Inde, on apprend à faire des cristaux avec le jus de canne.", wp('Sucre')),
    (20008, AL, "Le livre de cuisine d'Apicius", '400', None, True, 1, False, "Recueil de recettes romaines : garum, sauces aigres-douces, loir farci.", wp('De re coquinaria')),
    (20009, AL, 'Le Classique du thé', '760', None, True, 2, False, "Lu Yu écrit le premier livre consacré au thé et à sa préparation.", wp('Lu Yu')),
    (20010, AL, 'La fourchette arrive à Venise', '1004', None, True, 1, False, "Une princesse byzantine mange avec une fourchette d'or ; on trouve cela choquant.", wp('Fourchette')),
    (20011, AL, 'Le Viandier de Taillevent', '1380', None, True, 1, False, "Le cuisinier de Charles V écrit l'un des premiers livres de cuisine en français.", wp('Le Viandier')),
    (20012, AL, 'Le café au Yémen', '1450', None, True, 2, False, "Des soufis boivent du café pour veiller pendant leurs prières ; la boisson gagne La Mecque et Istanbul.", wp('Café')),
    (20013, AL, 'La tomate en Italie', '1548', None, False, 1, False, "Venue d'Amérique, elle est d'abord une curiosité, parfois crue toxique.", wp('Tomate')),
    (20014, AL, 'Le chocolat en Espagne', '1585', None, False, 2, False, "Première cargaison officielle à Séville ; on y ajoute du sucre et il devient la boisson des cours.", wp('Histoire du chocolat')),
    (20015, AL, 'Le thé à la cour d\'Angleterre', '1662', None, False, 1, False, "Catherine de Bragance, reine portugaise, met le thé à la mode à Londres.", wp('Catherine de Bragance')),
    (20016, AL, 'Le café Procope', '1686', None, False, 2, False, "Premier grand café de Paris, où viendront Voltaire, Diderot et les révolutionnaires.", wp('Le Procope')),
    (20017, AL, 'Première maison de champagne', '1729-09-01', None, False, 2, False, "Nicolas Ruinart fonde à Reims la première maison consacrée au vin effervescent.", wp('Ruinart')),
    (20018, AL, 'Le sandwich', '1762', None, False, 1, False, "Le comte de Sandwich, dit-on, demande sa viande entre deux tranches pour ne pas quitter la table de jeu.", wp('Sandwich')),
    (20019, AL, 'Le premier restaurant', '1765', None, False, 2, False, "À Paris, Mathurin Roze de Chantoiseau sert des bouillons « restaurants » à des tables séparées ; le Boulanger souvent cité serait une légende.", wp('Restaurant')),
    (20020, AL, 'Les sushis nigiri', '1820', None, True, 1, False, "À Edo, on sert du poisson cru sur une boulette de riz, en fast-food de rue.", wp('Sushi')),
    (20021, AL, 'Physiologie du goût', '1825-12', None, False, 2, False, "Brillat-Savarin : « Dis-moi ce que tu manges, je te dirai ce que tu es. »", wp('Physiologie du goût')),
    (20022, AL, 'La Société végétarienne', '1847-09-30', None, False, 1, False, "Fondée en Angleterre, elle popularise le mot « végétarien ».", wp('Vegetarian Society')),
    (20023, AL, 'Classement des vins de Bordeaux', '1855-04-18', None, False, 2, False, "Pour l'Exposition universelle, les grands crus du Médoc sont classés ; il n'a presque pas changé.", wp('Classement officiel des vins de Bordeaux de 1855')),
    (20024, AL, 'La pasteurisation', '1865', None, False, 3, False, "Pasteur chauffe le vin pour tuer les microbes qui le gâtent ; la méthode passera au lait.", wp('Pasteurisation')),
    (20025, AL, 'La margarine', '1869', None, False, 1, False, "Hippolyte Mège-Mouriès invente un beurre bon marché pour un concours de Napoléon III.", wp('Margarine')),
    (20026, AL, 'Le ketchup Heinz', '1876', None, False, 1, False, "Henry Heinz commercialise sa sauce tomate en bouteille.", wp('Ketchup')),
    (20027, AL, 'La pizza Margherita', '1889-06-11', None, False, 2, False, "Selon la tradition, un pizzaiolo de Naples la crée aux couleurs de l'Italie pour la reine Marguerite.", wp('Pizza Margherita')),
    (20028, AL, 'Les corn flakes', '1894', None, False, 1, False, "Les frères Kellogg, dans un sanatorium, inventent les flocons de maïs du petit déjeuner.", wp('Corn flakes')),
    (20029, AL, 'Le Guide culinaire d\'Escoffier', '1903', None, False, 2, False, "Auguste Escoffier codifie la cuisine française et organise les brigades en cuisine.", wp('Auguste Escoffier')),
    (20030, AL, "Interdiction de l'absinthe", '1915-03-16', None, False, 1, False, "La « fée verte », accusée de rendre fou, est interdite en France.", wp('Absinthe')),
    (20031, AL, 'Les étoiles Michelin', '1926', None, False, 2, False, "Le guide rouge commence à récompenser les bonnes tables d'une étoile.", wp('Guide Michelin')),
    (20032, AL, 'Le pain de mie tranché', '1928-07-07', None, False, 1, False, "Première vente de pain tranché à la machine, dans le Missouri.", wp('Pain de mie')),
    (20033, AL, 'Les surgelés', '1930-03-06', None, False, 2, False, "Clarence Birdseye, qui a vu les Inuits congeler le poisson, vend les premiers produits surgelés.", wp('Surgélation')),
    (20034, AL, 'Le premier supermarché', '1930-08-04', None, False, 2, False, "King Kullen ouvre à New York : libre-service, grands rayons et parking.", wp('Supermarché')),
    (20035, AL, 'Les appellations d\'origine contrôlée', '1935-07-30', None, False, 2, False, "La France crée les AOC pour protéger les vins de leur terroir ; les fromages suivront.", wp("Appellation d'origine contrôlée")),
    (20036, AL, 'Le Nescafé', '1938-04-01', None, False, 1, False, "Nestlé lance le café soluble, mis au point pour écouler les stocks du Brésil.", wp('Nescafé')),
    (20037, AL, 'Les tickets de rationnement', '1940-09', '1949-02', False, 2, False, "Pendant la guerre et après, pain, viande et sucre sont limités par des cartes en France.", wp('Rationnement en France')),
    (20038, AL, 'La Vegan Society', '1944-11', None, False, 1, False, "En Angleterre, Donald Watson invente le mot « vegan ».", wp('Vegan Society')),
    (20039, AL, 'Les nouilles instantanées', '1958-08-25', None, False, 2, False, "Momofuku Ando lance au Japon le premier ramen instantané.", wp('Nouilles instantanées')),
    (20040, AL, 'Le Nutella', '1964-04-20', None, False, 1, False, "Ferrero lance la pâte à tartiner, née de la pâte de noisettes de l'après-guerre, faute de cacao.", wp('Nutella')),
    (20041, AL, 'La nouvelle cuisine', '1973-10', None, False, 2, False, "Gault et Millau publient ses dix commandements : cuissons courtes, produits frais, sauces légères.", wp('Nouvelle cuisine')),
    (20042, AL, 'Les Restos du cœur', '1985-12-21', None, False, 2, False, "Coluche ouvre les premiers centres de repas gratuits.", wp('Les Restos du cœur')),
    (20043, AL, "Le Bocuse d'or", '1987-01', None, False, 1, False, "Paul Bocuse crée à Lyon un concours mondial de cuisine.", wp("Bocuse d'or")),
    (20044, AL, 'Le manifeste Slow Food', '1989-12-09', None, False, 1, False, "Signé à Paris par un mouvement né en Italie, contre la restauration rapide.", wp('Slow Food')),
    (20045, AL, 'La pyramide alimentaire', '1992', None, False, 1, False, "Le gouvernement américain dessine les aliments à manger le plus et le moins.", wp('Pyramide alimentaire')),
    (20046, AL, 'Le repas gastronomique des Français', '2010-11-16', None, False, 2, False, "L'Unesco l'inscrit au patrimoine culturel immatériel de l'humanité.", wp('Repas gastronomique des Français')),
    (20047, AL, 'Le washoku', '2013-12-04', None, False, 1, False, "La cuisine traditionnelle japonaise entre au patrimoine immatériel de l'Unesco.", wp('Washoku')),
    (20048, AL, 'Le Nutri-Score', '2017-10-31', None, False, 1, False, "Une note de A à E sur les emballages pour comparer les aliments.", wp('Nutri-Score')),
    (20049, AL, 'Le couscous à l\'Unesco', '2020-12-16', None, False, 1, False, "Algérie, Maroc, Mauritanie et Tunisie l'inscrivent ensemble au patrimoine immatériel.", wp('Couscous')),
    (20050, AL, "La baguette à l'Unesco", '2022-11-30', None, False, 1, False, "Le savoir-faire de la baguette de pain entre au patrimoine immatériel.", wp('Baguette (pain)')),
]

NOUVELLES_FAMILLES_AL = {AL: 'quo'}

PAYS_AL = """
20001 JO|20002 GE|20003 PL|20004 IQ|20005 CN|20006 MX|20007 IN|20008 IT|20009 CN|20010 IT|20011 FR|20012 YE|20013 IT
20014 ES|20015 GB|20016 FR|20017 FR|20018 GB|20019 FR|20020 JP|20021 FR|20022 GB|20023 FR|20024 FR|20025 FR|20026 US
20027 IT|20028 US|20029 FR|20030 FR|20031 FR|20032 US|20033 US|20034 US|20035 FR|20036 CH|20037 FR|20038 GB|20039 JP
20040 IT|20041 FR|20042 FR|20043 FR|20044 IT|20045 US|20046 FR|20047 JP|20048 FR|20049 DZ,MA,TN|20050 FR
"""
