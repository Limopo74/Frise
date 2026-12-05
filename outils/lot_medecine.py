# Médecine (rubrique 16 du tableau des 100 catégories) : soins, opérations, outils et institutions, en points.
# Les épidémies et les vaccins sont dans Grandes épidémies, les médecins dans Savantes et savants.
# Sources : Wikipédia en français. Numéros 9901 et suivants.
from urllib.parse import quote

ME = 'Médecine'


def wp(recherche):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(recherche)


LOT_ME = [
    (9901, ME, "Trépanation d'Ensisheim", '-5000', None, True, 1, False, "Un crâne trouvé en Alsace porte deux trous percés de son vivant et cicatrisés : le patient a survécu.", wp('Trépanation')),
    (9902, ME, 'Papyrus Edwin Smith', '-1600', None, True, 2, False, "Le plus ancien traité de chirurgie connu : 48 cas de blessures, décrits avec calme et méthode.", wp('Papyrus Edwin Smith')),
    (9903, ME, 'Sushruta et la chirurgie indienne', '-600', None, True, 1, False, "Son traité décrit plus de 300 opérations, dont la reconstruction du nez.", wp('Sushruta Samhita')),
    (9904, ME, "Le serment d'Hippocrate", '-400', None, True, 3, False, "« D'abord, ne pas nuire » : les médecins prêtent encore un serment qui en descend.", wp("Serment d'Hippocrate")),
    (9905, ME, "Le Classique interne de l'empereur Jaune", '-200', None, True, 1, False, "Texte fondateur de la médecine chinoise : énergie, méridiens, acupuncture.", wp("Huangdi Neijing")),
    (9906, ME, "Fondation de l'Hôtel-Dieu de Paris", '651', None, False, 2, False, "Selon la tradition, le plus ancien hôpital de Paris, au pied de Notre-Dame.", wp('Hôtel-Dieu de Paris')),
    (9907, ME, "Le Canon de la médecine d'Avicenne", '1025', None, False, 2, False, "Encyclopédie médicale enseignée en Europe jusqu'au XVIIe siècle.", wp('Canon de la médecine')),
    (9908, ME, 'École de médecine de Salerne', '1050', None, True, 1, False, "Première école de médecine d'Europe, où enseignent aussi des femmes, comme Trotula.", wp('École de médecine de Salerne')),
    (9909, ME, 'Faculté de médecine de Montpellier', '1220', None, False, 1, False, "Elle reçoit ses statuts : la plus ancienne faculté de médecine encore en activité.", wp('Faculté de médecine de Montpellier')),
    (9910, ME, 'La Fabrica de Vésale', '1543', None, False, 3, False, "Atlas d'anatomie aux gravures précises, fondé sur la dissection ; il corrige Galien.", wp('De humani corporis fabrica')),
    (9911, ME, 'Ambroise Paré et la ligature', '1552', None, False, 2, False, "Pendant un siège, il ferme les artères avec un fil au lieu de les brûler au fer rouge.", wp('Ambroise Paré')),
    (9912, ME, 'Le quinquina arrive en Europe', '1630', None, True, 2, False, "Les jésuites rapportent du Pérou une écorce qui soigne la fièvre du paludisme ; la quinine en sera tirée.", wp('Quinquina')),
    (9913, ME, 'Première transfusion sanguine', '1667-06-15', None, False, 1, False, "Jean-Baptiste Denis injecte du sang d'agneau à un jeune homme ; la pratique sera vite interdite.", wp('Jean-Baptiste Denis')),
    (9914, ME, 'Lind et le scorbut', '1747-05-20', None, False, 2, False, "Sur un navire, James Lind guérit des marins avec des oranges et des citrons : un des premiers essais cliniques.", wp('James Lind')),
    (9915, ME, 'Pinel et les malades mentaux', '1795', None, False, 2, False, "À la Salpêtrière, Philippe Pinel fait retirer les chaînes et soigne la folie comme une maladie.", wp('Philippe Pinel')),
    (9916, ME, 'Isolement de la morphine', '1804', None, False, 1, False, "Friedrich Sertürner tire de l'opium sa substance active contre la douleur.", wp('Morphine')),
    (9917, ME, 'Le stéthoscope', '1816', None, False, 2, False, "Laennec roule un cahier pour écouter le cœur d'une patiente, puis invente un tube en bois.", wp('Stéthoscope')),
    (9918, ME, "L'anesthésie à l'éther", '1846-10-16', None, False, 3, False, "À Boston, William Morton endort un patient en public : fin des opérations à vif.", wp('Anesthésie générale')),
    (9919, ME, 'Florence Nightingale à Scutari', '1854-11', None, False, 2, False, "Pendant la guerre de Crimée, elle fait baisser la mortalité des blessés par l'hygiène ; naissance des soins infirmiers.", wp('Florence Nightingale')),
    (9920, ME, 'Fondation de la Croix-Rouge', '1863-02-17', None, False, 3, False, "Henry Dunant, marqué par la bataille de Solférino, crée à Genève un comité pour secourir les blessés.", wp('Comité international de la Croix-Rouge')),
    (9921, ME, "L'antisepsie de Lister", '1867', None, False, 2, False, "Joseph Lister désinfecte plaies et instruments à l'acide phénique : les infections chutent.", wp('Joseph Lister')),
    (9922, ME, 'Sérum contre la diphtérie', '1894', None, False, 2, False, "Émile Roux, à l'Institut Pasteur, sauve des enfants avec le sérum de chevaux immunisés.", wp('Émile Roux')),
    (9923, ME, 'Première radiographie', '1895-12-22', None, False, 3, False, "Röntgen photographie la main de sa femme aux rayons X ; on voit ses os et sa bague.", wp('Radiographie')),
    (9924, ME, 'Les groupes sanguins', '1901', None, False, 2, False, "Karl Landsteiner découvre les groupes A, B et O : les transfusions deviennent sûres.", wp('Groupe sanguin')),
    (9925, ME, "L'électrocardiogramme", '1903', None, False, 1, False, "Willem Einthoven enregistre l'activité électrique du cœur.", wp('Électrocardiographie')),
    (9926, ME, 'Le Salvarsan', '1910', None, False, 1, False, "Paul Ehrlich crée le premier médicament chimique contre un microbe précis, la syphilis.", wp('Arsphénamine')),
    (9927, ME, 'Premier vaccin BCG', '1921-07-18', None, False, 2, False, "Calmette et Guérin vaccinent un nouveau-né contre la tuberculose.", wp('Bacille de Calmette et Guérin')),
    (9928, ME, "L'insuline", '1922-01-11', None, False, 3, False, "À Toronto, un garçon diabétique de 14 ans reçoit la première injection : le diabète cesse d'être mortel.", wp('Insuline')),
    (9929, ME, "L'électroencéphalogramme", '1924', None, False, 1, False, "Hans Berger enregistre pour la première fois l'activité électrique du cerveau humain.", wp('Électroencéphalographie')),
    (9930, ME, 'La streptomycine', '1943', None, False, 1, False, "Premier antibiotique efficace contre la tuberculose.", wp('Streptomycine')),
    (9931, ME, 'Création de la Sécurité sociale', '1945-10-04', None, False, 3, False, "Une ordonnance crée en France une assurance maladie pour tous les salariés.", wp('Sécurité sociale en France')),
    (9932, ME, 'Machine cœur-poumon', '1953-05-06', None, False, 1, False, "John Gibbon opère un cœur à l'arrêt pendant qu'une machine fait circuler le sang.", wp('Circulation extracorporelle')),
    (9933, ME, 'Première greffe de rein réussie', '1954-12-23', None, False, 2, False, "À Boston, entre deux jumeaux, pour éviter le rejet.", wp('Transplantation rénale')),
    (9934, ME, 'Premier stimulateur cardiaque implanté', '1958-10-08', None, False, 1, False, "À Stockholm, Arne Larsson en recevra 26 au cours de sa vie.", wp('Stimulateur cardiaque')),
    (9935, ME, 'La pilule contraceptive autorisée', '1960-05-09', None, False, 2, False, "Les États-Unis autorisent la première pilule ; la France suivra en 1967.", wp('Pilule contraceptive')),
    (9936, ME, 'Scandale de la thalidomide', '1961-11', None, False, 2, False, "Ce calmant donné aux femmes enceintes a causé des milliers de malformations ; les médicaments seront mieux contrôlés.", wp('Thalidomide')),
    (9937, ME, 'Première greffe du cœur', '1967-12-03', None, False, 3, False, "Christiaan Barnard opère au Cap ; le patient vit 18 jours.", wp('Transplantation cardiaque')),
    (9938, ME, 'Premier scanner', '1971-10-01', None, False, 2, False, "Premier examen d'un patient à Londres avec l'appareil de Godfrey Hounsfield.", wp('Tomodensitométrie')),
    (9939, ME, 'Création de Médecins sans frontières', '1971-12', None, False, 2, False, "Des médecins français, dont Bernard Kouchner, veulent soigner partout, sans attendre l'accord des États.", wp('Médecins sans frontières')),
    (9940, ME, "Première IRM d'un corps humain", '1977-07-03', None, False, 2, False, "L'imagerie par résonance magnétique voit à l'intérieur du corps sans rayons X.", wp('Imagerie par résonance magnétique')),
    (9941, ME, 'Louise Brown, premier bébé-éprouvette', '1978-07-25', None, False, 3, False, "Première naissance après une fécondation in vitro, en Angleterre.", wp('Louise Brown')),
    (9942, ME, 'Amandine, premier bébé-éprouvette français', '1982-02-24', None, False, 1, False, "Née à Clamart grâce à René Frydman et Jacques Testart.", wp('Fécondation in vitro')),
    (9943, ME, "Découverte du virus de l'hépatite C", '1989', None, False, 1, False, "Prix Nobel 2020 ; des traitements la guérissent aujourd'hui.", wp('Virus de l\'hépatite C')),
    (9944, ME, 'Première thérapie génique', '1990-09-14', None, False, 2, False, "Une fillette américaine privée de défenses immunitaires reçoit des cellules corrigées.", wp('Thérapie génique')),
    (9945, ME, 'Le Glivec', '2001', None, False, 1, False, "Premier grand médicament ciblé contre un cancer, la leucémie myéloïde.", wp('Imatinib')),
    (9946, ME, 'Opération Lindbergh', '2001-09-07', None, False, 2, False, "Depuis New York, un chirurgien opère une patiente à Strasbourg grâce à un robot.", wp('Opération Lindbergh')),
    (9947, ME, 'Loi sur les droits des malades', '2002-03-04', None, False, 1, False, "En France, le patient a accès à son dossier et doit consentir aux soins.", wp('Loi relative aux droits des malades et à la qualité du système de santé')),
    (9948, ME, 'Première greffe du visage', '2005-11-27', None, False, 2, False, "À Amiens, Isabelle Dinoire reçoit une partie du visage d'une donneuse.", wp('Greffe du visage')),
    (9949, ME, 'Vaccin contre le papillomavirus', '2006', None, False, 1, False, "Premier vaccin qui protège d'un cancer, celui du col de l'utérus.", wp('Vaccin contre le papillomavirus')),
    (9950, ME, 'Cœur artificiel Carmat', '2013-12-18', None, False, 1, False, "Première pose de ce cœur artificiel complet français, à l'hôpital Georges-Pompidou.", wp('Carmat')),
]

NOUVELLES_FAMILLES_ME = {ME: 'sci'}

PAYS_ME = """
9901 FR|9902 EG|9903 IN|9904 GR|9905 CN|9906 FR|9907 IR|9908 IT|9909 FR|9910 BE|9911 FR|9912 PE|9913 FR|9914 GB
9915 FR|9916 DE|9917 FR|9918 US|9919 GB|9920 CH|9921 GB|9922 FR|9923 DE|9924 AT|9925 NL|9926 DE|9927 FR|9928 CA
9929 DE|9930 US|9931 FR|9932 US|9933 US|9934 SE|9935 US|9936 DE|9937 ZA|9938 GB|9939 FR|9940 US|9941 GB|9942 FR
9943 US|9944 US|9945 CH|9946 FR,US|9947 FR|9948 FR|9949 US|9950 FR
"""
