# Bâtisseurs : souverains, architectes et sculpteurs qui ont fait bâtir ou conçu des monuments déjà dans la frise
# (numéros 16001 et suivants). Ajoutés pour relier ces monuments à une personne.
from urllib.parse import quote

ROI = 'Rois, reines et empereurs'
ARC = 'Architectes'
SCU = 'Sculpteurs'
POL = 'Grandes figures politiques'


def w(terme):
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(terme)


# (n°, rubrique, titre, début, fin, vers, importance, personne, texte, source)
LOT_BAT = [
    (16001, ROI, 'Khéops', '-2589', '-2566', True, 3, True, "Pharaon de la IVe dynastie qui fait bâtir la grande pyramide de Gizeh. Dates de règne, approximatives : on ignore sa date de naissance.", w('Khéops')),
    (16002, ROI, 'Nabuchodonosor II', '-634', '-562', True, 2, True, "Roi de Babylone qui prend Jérusalem et déporte une partie des Juifs. On lui attribue les jardins suspendus.", w('Nabuchodonosor II')),
    (16003, ROI, 'Vespasien', '0009-11-17', '0079-06-23', False, 2, True, "Empereur romain qui lance la construction du Colisée ; son fils Titus l'inaugure.", w('Vespasien')),
    (16004, ROI, 'Hadrien', '0076-01-24', '0138-07-10', False, 3, True, "Empereur romain voyageur et bâtisseur : Panthéon de Rome reconstruit, mur d'Hadrien en Grande-Bretagne.", w('Hadrien')),
    (16005, ROI, 'Abd al-Malik', '646', '0705-10', True, 2, True, "Calife omeyyade de Damas qui fait bâtir le Dôme du Rocher à Jérusalem.", w('Abd al-Malik')),
    (16006, ROI, 'Al-Walid Ier', '674', '0715-02-23', True, 1, True, "Calife omeyyade, fils d'Abd al-Malik, qui fait bâtir la Grande Mosquée de Damas.", w('Al-Walid Ier')),
    (16007, POL, 'Suger', '1081', '1151-01-13', True, 2, True, "Abbé de Saint-Denis et conseiller des rois ; en rebâtissant son abbatiale, il ouvre la voie au gothique.", w('Suger')),
    (16008, ROI, 'Yongle', '1360-05-02', '1424-08-12', False, 2, True, "Empereur Ming qui installe la capitale à Pékin et y fait bâtir la Cité interdite.", w('Yongle')),
    (16009, ROI, 'Ivan le Terrible', '1530-08-25', '1584-03-28', False, 3, True, "Premier grand-prince de Moscou couronné tsar ; il fait bâtir Saint-Basile après la prise de Kazan.", w('Ivan IV')),
    (16010, ROI, 'Marie de Médicis', '1575-04-26', '1642-07-03', False, 2, True, "Reine de France, épouse d'Henri IV puis régente ; elle fait bâtir le palais et le jardin du Luxembourg.", w('Marie de Médicis')),
    (16011, ROI, 'Shah Jahan', '1592-01-05', '1666-01-22', False, 2, True, "Empereur moghol qui fait élever le Taj Mahal pour son épouse Mumtaz Mahal.", w('Shah Jahan')),
    (16012, ARC, 'Sedefkâr Mehmed Ağa', '1540', '1617', True, 1, True, "Élève de Sinan, architecte de la Mosquée bleue d'Istanbul.", w('Sedefkâr Mehmed Ağa')),
    (16013, ARC, 'Charles Barry', '1795-05-23', '1860-05-12', False, 1, True, "Architecte du nouveau palais de Westminster, rebâti en néogothique après l'incendie de 1834.", w('Charles Barry')),
    (16014, ARC, 'Paul Abadie', '1812-11-09', '1884-08-03', False, 1, True, "Architecte de la basilique du Sacré-Cœur de Montmartre, mort avant la fin du chantier.", w('Paul Abadie')),
    (16015, ARC, 'Frederick Law Olmsted', '1822-04-26', '1903-08-28', False, 1, True, "Paysagiste américain qui dessine Central Park avec Calvert Vaux.", w('Frederick Law Olmsted')),
    (16016, ROI, 'Louis II de Bavière', '1845-08-25', '1886-06-13', False, 2, True, "Roi passionné de Wagner et de châteaux de rêve, dont Neuschwanstein ; mort mystérieusement dans un lac.", w('Louis II de Bavière')),
    (16017, SCU, 'Gutzon Borglum', '1867-03-25', '1941-03-06', False, 1, True, "Sculpteur américain des quatre visages du mont Rushmore ; il meurt avant la fin du chantier.", w('Gutzon Borglum')),
    (16018, ARC, 'William Van Alen', '1883-08-10', '1954-05-24', False, 1, True, "Architecte du Chrysler Building, dont la flèche cachée est hissée en secret pour battre un rival.", w('William Van Alen')),
    (16019, ARC, 'César Pelli', '1926-10-12', '2019-07-19', False, 1, True, "Architecte argentino-américain des tours Petronas de Kuala Lumpur.", w('César Pelli')),
    (16020, ARC, 'Gae Aulenti', '1927-12-04', '2012-10-31', False, 1, True, "Architecte italienne de l'aménagement intérieur du musée d'Orsay, installé dans l'ancienne gare ; le bâtiment est confié au cabinet ACT.", w('Gae Aulenti')),
    (16021, ARC, 'Johan Otto von Spreckelsen', '1929-05-04', '1987-03-16', False, 1, True, "Architecte danois de la Grande Arche de la Défense, mort avant son achèvement.", w('Johan Otto von Spreckelsen')),
]

NOUVELLES_FAMILLES_BAT = {}

PAYS_BAT = """
16001 EG|16002 IQ|16003 IT|16004 IT|16005 SY|16006 SY|16007 FR|16008 CN|16009 RU|16010 FR,IT|16011 IN|16012 TR
16013 GB|16014 FR|16015 US|16016 DE|16017 US|16018 US|16019 AR,US|16020 IT|16021 DK
"""
