# Catastrophes naturelles (lot 51)
CAN = 'Catastrophes naturelles'

NOUVELLES_FAMILLES_CAN = {CAN: 'rep'}

LOT_CAN = [
    (8901, CAN, 'Éruption de Santorin', '-1600', None, True, 2, False, 'Explosion géante en mer Égée ; elle a pu affaiblir la civilisation minoenne. Date discutée.', 'u:https://fr.wikipedia.org/w/index.php?search=%C3%89ruption%20minoenne'),
    (8902, CAN, 'Le Vésuve ensevelit Pompéi', '79', None, False, 3, False, 'Pompéi et Herculanum disparaissent sous les cendres ; date exacte discutée (août ou octobre).', 'u:https://fr.wikipedia.org/w/index.php?search=%C3%89ruption%20du%20V%C3%A9suve%20en%2079'),
    (8903, CAN, 'Séisme de Lisbonne', '1755-11-01', None, False, 3, False, 'Tremblement de terre, tsunami et incendie ; il bouleverse la pensée des Lumières.', 'u:https://fr.wikipedia.org/w/index.php?search=S%C3%A9isme%20de%201755%20%C3%A0%20Lisbonne'),
    (8904, CAN, 'Éruption du Laki', '1783-06-08', '1784-02', False, 1, False, "Gaz toxiques sur l'Islande et l'Europe ; famine en Islande.", 'u:https://fr.wikipedia.org/w/index.php?search=Laki'),
    (8905, CAN, 'Éruption du Tambora', '1815-04-10', None, False, 2, False, "La plus puissante éruption connue de l'histoire moderne ; 1816 devient « l'année sans été ».", 'u:https://fr.wikipedia.org/w/index.php?search=%C3%89ruption%20du%20Tambora%20en%201815'),
    (8906, CAN, 'Éruption du Krakatoa', '1883-08-27', None, False, 2, False, 'Explosion entendue à des milliers de kilomètres, tsunami meurtrier.', 'u:https://fr.wikipedia.org/w/index.php?search=Krakatoa'),
    (8907, CAN, 'Éruption de la montagne Pelée', '1902-05-08', None, False, 2, False, 'Saint-Pierre de la Martinique est détruite : environ 28 000 morts.', 'u:https://fr.wikipedia.org/w/index.php?search=%C3%89ruption%20de%20la%20montagne%20Pel%C3%A9e%20en%201902'),
    (8908, CAN, 'Séisme de San Francisco', '1906-04-18', None, False, 2, False, 'Séisme puis incendie qui ravagent la ville.', 'u:https://fr.wikipedia.org/w/index.php?search=S%C3%A9isme%20de%201906%20%C3%A0%20San%20Francisco'),
    (8909, CAN, 'Séisme de Messine', '1908-12-28', None, False, 1, False, "Le plus meurtrier d'Europe au XXe siècle.", 'u:https://fr.wikipedia.org/w/index.php?search=S%C3%A9isme%20de%201908%20%C3%A0%20Messine'),
    (8910, CAN, 'Grand séisme du Kantō', '1923-09-01', None, False, 2, False, 'Tokyo et Yokohama détruites, plus de 100 000 morts.', 'u:https://fr.wikipedia.org/w/index.php?search=S%C3%A9isme%20de%201923%20de%20Kant%C5%8D'),
    (8911, CAN, 'Le Dust Bowl', '1930', '1936', True, 1, False, 'Tempêtes de poussière dans les Grandes Plaines américaines.', 'u:https://fr.wikipedia.org/w/index.php?search=Dust%20Bowl'),
    (8912, CAN, 'Séisme de Valdivia', '1960-05-22', None, False, 2, False, 'Le plus puissant séisme jamais mesuré (9,5).', 'u:https://fr.wikipedia.org/w/index.php?search=S%C3%A9isme%20de%201960%20%C3%A0%20Valdivia'),
    (8913, CAN, 'Cyclone de Bhola', '1970-11-12', None, False, 2, False, "Le cyclone le plus meurtrier connu, dans l'actuel Bangladesh.", 'u:https://fr.wikipedia.org/w/index.php?search=Cyclone%20de%20Bhola'),
    (8914, CAN, 'Séisme de Tangshan', '1976-07-28', None, False, 2, False, 'Ville chinoise rasée ; bilan officiel de plus de 240 000 morts.', 'u:https://fr.wikipedia.org/w/index.php?search=S%C3%A9isme%20de%201976%20%C3%A0%20Tangshan'),
    (8915, CAN, 'Éruption du mont Saint Helens', '1980-05-18', None, False, 1, False, "Le flanc du volcan s'effondre dans l'État de Washington.", 'u:https://fr.wikipedia.org/w/index.php?search=%C3%89ruption%20du%20mont%20Saint%20Helens%20en%201980'),
    (8916, CAN, "Tragédie d'Armero", '1985-11-13', None, False, 1, False, 'Coulée de boue du Nevado del Ruiz en Colombie.', 'u:https://fr.wikipedia.org/w/index.php?search=Trag%C3%A9die%20d%27Armero'),
    (8917, CAN, 'Tempêtes Lothar et Martin', '1999-12-26', '1999-12-28', False, 2, False, 'Deux tempêtes traversent la France ; forêts dévastées.', 'u:https://fr.wikipedia.org/w/index.php?search=Temp%C3%AAtes%20de%20fin%20d%C3%A9cembre%201999%20en%20Europe'),
    (8918, CAN, 'Canicule de 2003', '2003-08', None, False, 2, False, 'Des dizaines de milliers de morts en Europe, dont environ 15 000 en France.', 'u:https://fr.wikipedia.org/w/index.php?search=Canicule%20europ%C3%A9enne%20de%202003'),
    (8919, CAN, "Tsunami de l'océan Indien", '2004-12-26', None, False, 3, False, 'Séisme au large de Sumatra ; environ 230 000 morts dans une douzaine de pays.', 'u:https://fr.wikipedia.org/w/index.php?search=S%C3%A9isme%20et%20tsunami%20de%202004%20dans%20l%27oc%C3%A9an%20Indien'),
    (8920, CAN, 'Ouragan Katrina', '2005-08-29', None, False, 2, False, 'La Nouvelle-Orléans inondée.', 'u:https://fr.wikipedia.org/w/index.php?search=Ouragan%20Katrina'),
    (8921, CAN, "Séisme d'Haïti", '2010-01-12', None, False, 2, False, 'Port-au-Prince dévastée.', 'u:https://fr.wikipedia.org/w/index.php?search=S%C3%A9isme%20de%202010%20en%20Ha%C3%AFti'),
    (8922, CAN, 'Tempête Xynthia', '2010-02-28', None, False, 1, False, 'Submersion marine sur la côte atlantique française.', 'u:https://fr.wikipedia.org/w/index.php?search=Temp%C3%AAte%20Xynthia'),
    (8923, CAN, "Éruption de l'Eyjafjallajökull", '2010-04-14', None, False, 1, False, 'Son nuage de cendres paralyse le trafic aérien européen.', 'u:https://fr.wikipedia.org/w/index.php?search=%C3%89ruption%20de%20l%27Eyjafjallaj%C3%B6kull%20en%202010'),
    (8924, CAN, 'Séisme, tsunami et accident de Fukushima', '2011-03-11', None, False, 3, False, 'Tsunami au Japon et catastrophe nucléaire à la centrale de Fukushima.', 'u:https://fr.wikipedia.org/w/index.php?search=S%C3%A9isme%20et%20tsunami%20de%202011%20de%20la%20c%C3%B4te%20Pacifique%20du%20T%C5%8Dhoku'),
    (8925, CAN, 'Typhon Haiyan', '2013-11-08', None, False, 1, False, 'Un des cyclones les plus violents jamais observés, aux Philippines.', 'u:https://fr.wikipedia.org/w/index.php?search=Typhon%20Haiyan'),
    (8926, CAN, 'Incendies en Australie', '2019-09', '2020-03', False, 2, False, "Des millions d'hectares brûlés ; des centaines de millions d'animaux touchés selon les estimations.", 'u:https://fr.wikipedia.org/w/index.php?search=Saison%20des%20feux%20de%20brousse%202019-2020%20en%20Australie'),
    (8927, CAN, 'Séisme en Turquie et en Syrie', '2023-02-06', None, False, 2, False, 'Plus de 50 000 morts.', 'u:https://fr.wikipedia.org/w/index.php?search=S%C3%A9isme%20de%202023%20en%20Turquie%20et%20en%20Syrie'),
    (8928, CAN, 'Inondations de Derna', '2023-09-10', None, False, 1, False, 'La rupture de deux barrages en Libye fait des milliers de morts.', 'u:https://fr.wikipedia.org/w/index.php?search=Inondations%20de%202023%20en%20Libye'),
    (8929, CAN, 'Inondations de Valence', '2024-10-29', None, False, 1, False, 'Pluies diluviennes en Espagne, plus de 200 morts.', 'u:https://fr.wikipedia.org/w/index.php?search=Inondations%20de%202024%20en%20Espagne'),
    (8930, CAN, 'Cyclone Chido à Mayotte', '2024-12-14', None, False, 1, False, "Le cyclone le plus destructeur à Mayotte depuis près d'un siècle.", 'u:https://fr.wikipedia.org/w/index.php?search=Cyclone%20Chido'),
]

PAYS_CAN = """
8901 GR|8902 IT|8903 PT|8904 IS|8905 ID|8906 ID|8907 FR|8908 US|8909 IT|8910 JP|8911 US|8912 CL|8913 BD|8914 CN|8915 US|8916 CO|8917 FR|8918 FR|8919 ID,TH,LK,IN|8920 US|8921 HT|8922 FR|8923 IS|8924 JP|8925 PH|8926 AU|8927 TR,SY|8928 LY|8929 ES|8930 FR
"""
