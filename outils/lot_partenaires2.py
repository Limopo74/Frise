# Fiches « partenaires », deuxième lot : cinéastes, acteurs, studios, patrons de presse,
# auteurs de bande dessinée, musiciens et entreprises qui manquaient pour relier
# des fiches restées seules. Sources : Wikipédia en français. Numéros 21631 et suivants.
from urllib.parse import quote

CI = 'Cinéastes'
AA = 'Actrices et acteurs'
GE = 'Grandes entreprises'
GJ = 'Grands journaux'
DE = 'Dessinateurs'
DA = 'Dessins animés'
EC = 'Écrivains'
CH = 'Chanteuses et chanteurs'
MU = 'Musiciens et groupes'
AV = 'Avions civils'
BC = 'Bateaux de croisière'
JJ = 'Jeux et jouets'
AL = 'Alimentation'
ST = 'Séries télévisées'


def wp(titre):
    """Lien direct vers l'article de Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/wiki/' + quote(titre.replace(' ', '_'))


LOT_PAR2 = [
    # Cinéastes
    (21631, CI, 'Steven Spielberg', '1946-12-18', 'en cours', False, 3, True, "Le cinéaste des plus grands succès populaires : Les Dents de la mer, E.T., Jurassic Park, La Liste de Schindler.", wp('Steven Spielberg')),
    (21632, CI, 'George Lucas', '1944-05-14', 'en cours', False, 3, True, "Créateur de La Guerre des étoiles ; son atelier d'images de synthèse deviendra Pixar.", wp('George Lucas')),
    (21633, CI, 'Francis Ford Coppola', '1939-04-07', 'en cours', False, 3, True, "Le Parrain et Apocalypse Now ; deux Palmes d'or.", wp('Francis Ford Coppola')),
    (21634, CI, 'Martin Scorsese', '1942-11-17', 'en cours', False, 3, True, "Cinéaste de New York et de la mafia : Taxi Driver, Les Affranchis, souvent avec Robert De Niro.", wp('Martin Scorsese')),
    (21635, CI, 'James Cameron', '1954-08-16', 'en cours', False, 2, True, "Terminator, Titanic, Avatar : deux fois le plus gros succès de l'histoire du cinéma.", wp('James Cameron')),
    (21636, CI, 'Quentin Tarantino', '1963-03-27', 'en cours', False, 2, True, "Ancien employé de vidéoclub ; Pulp Fiction lui vaut la Palme d'or à 31 ans.", wp('Quentin Tarantino')),
    (21637, CI, 'Christopher Nolan', '1970-07-30', 'en cours', False, 2, True, "Cinéaste britannique des récits à tiroirs : The Dark Knight, Inception, Oppenheimer.", wp('Christopher Nolan')),
    (21638, CI, 'Ridley Scott', '1937-11-30', 'en cours', False, 2, True, "Alien, Blade Runner, Gladiator : un style visuel très travaillé.", wp('Ridley Scott')),
    (21639, CI, 'Peter Jackson', '1961-10-31', 'en cours', False, 2, True, "Néo-Zélandais qui porte Le Seigneur des anneaux à l'écran, tourné dans son pays.", wp('Peter Jackson')),
    (21640, CI, 'Frank Capra', '1897-05-18', '1991-09-03', False, 2, True, "Né en Sicile, émigré enfant en Californie : New York-Miami, Mr. Smith au Sénat, La vie est belle.", wp('Frank Capra')),
    (21641, CI, 'Miloš Forman', '1932-02-18', '2018-04-13', False, 2, True, "Tchèque exilé aux États-Unis après 1968 : Vol au-dessus d'un nid de coucou, Amadeus.", wp('Miloš Forman')),
    (21642, CI, 'Jean Cocteau', '1889-07-05', '1963-10-11', False, 3, True, "Poète, dessinateur et cinéaste : La Belle et la Bête, Orphée.", wp('Jean Cocteau')),
    (21643, CI, 'Abel Gance', '1889-10-25', '1981-11-10', False, 2, True, "Pionnier du cinéma muet français, inventeur de l'écran triple pour Napoléon.", wp('Abel Gance')),
    (21644, CI, 'Jacques Demy', '1931-06-05', '1990-10-27', False, 2, True, "Les Parapluies de Cherbourg, Les Demoiselles de Rochefort : des films entièrement chantés.", wp('Jacques Demy')),
    (21645, CI, 'Claude Lelouch', '1937-10-30', 'en cours', False, 2, True, "Un homme et une femme, tourné avec peu de moyens, lui vaut la Palme d'or et l'Oscar.", wp('Claude Lelouch')),
    (21646, CI, 'Louis Malle', '1932-10-30', '1995-11-23', False, 2, True, "Ascenseur pour l'échafaud, Lacombe Lucien, Au revoir les enfants.", wp('Louis Malle')),
    (21647, CI, 'Luc Besson', '1959-03-18', 'en cours', False, 2, True, "Le Grand Bleu, Nikita, Léon, Le Cinquième Élément : le cinéma français à grand spectacle.", wp('Luc Besson')),
    (21648, CI, 'Jean-Pierre Jeunet', '1953-09-03', 'en cours', False, 1, True, "Delicatessen avec Marc Caro, puis Le Fabuleux Destin d'Amélie Poulain.", wp('Jean-Pierre Jeunet')),
    (21649, CI, 'Roger Vadim', '1928-01-26', '2000-02-11', False, 1, True, "Révèle Brigitte Bardot, sa première épouse, dans Et Dieu… créa la femme.", wp('Roger Vadim')),
    (21650, CI, 'Michel Hazanavicius', '1967-03-29', 'en cours', False, 1, True, "OSS 117, puis The Artist, film muet en noir et blanc couronné à Hollywood.", wp('Michel Hazanavicius')),
    # Actrices et acteurs
    (21651, AA, 'Brigitte Bardot', '1934-09-28', '2025-12-28', False, 3, True, "Icône des années 1950 et 1960 ; elle quitte le cinéma en 1973 pour se consacrer à la défense des animaux.", wp('Brigitte Bardot')),
    (21652, AA, 'Catherine Deneuve', '1943-10-22', 'en cours', False, 2, True, "Les Parapluies de Cherbourg, Belle de jour, Le Dernier Métro ; modèle de la Marianne en 1985.", wp('Catherine Deneuve')),
    (21653, AA, 'Gérard Depardieu', '1948-12-27', 'en cours', False, 2, True, "Révélé par Les Valseuses ; Cyrano de Bergerac lui vaut le prix d'interprétation à Cannes.", wp('Gérard Depardieu')),
    (21654, AA, 'Jean Reno', '1948-07-30', 'en cours', False, 1, True, "Né à Casablanca ; Le Grand Bleu, Léon, et Godefroy de Montmirail dans Les Visiteurs.", wp('Jean Reno')),
    (21655, AA, 'Christian Clavier', '1952-05-06', 'en cours', False, 1, True, "De la troupe du Splendid ; Jacquouille dans Les Visiteurs.", wp('Christian Clavier')),
    (21656, AA, 'Omar Sy', '1978-01-20', 'en cours', False, 2, True, "Révélé à la télévision avec Fred Testot ; premier acteur noir à recevoir le César du meilleur acteur, pour Intouchables.", wp('Omar Sy')),
    (21657, AA, 'Audrey Tautou', '1976-08-09', 'en cours', False, 1, True, "Amélie Poulain ; elle joue ensuite Coco Chanel.", wp('Audrey Tautou')),
    (21658, AA, 'Jean Dujardin', '1972-06-19', 'en cours', False, 2, True, "OSS 117 puis The Artist : premier acteur français à recevoir l'Oscar du meilleur acteur.", wp('Jean Dujardin')),
    (21659, AA, 'Robert De Niro', '1943-08-17', 'en cours', False, 2, True, "Acteur fétiche de Scorsese : Taxi Driver, Raging Bull, Les Affranchis ; le jeune Vito Corleone du Parrain II.", wp('Robert De Niro')),
    (21660, AA, 'Al Pacino', '1940-04-25', 'en cours', False, 2, True, "Michael Corleone dans la trilogie du Parrain, puis Scarface.", wp('Al Pacino')),
    (21662, AA, 'Jack Nicholson', '1937-04-22', 'en cours', False, 2, True, "Vol au-dessus d'un nid de coucou, Shining, le Joker de Batman.", wp('Jack Nicholson')),
    (21663, AA, 'Tom Hanks', '1956-07-09', 'en cours', False, 2, True, "Deux Oscars de suite, pour Philadelphia et Forrest Gump ; la voix de Woody dans Toy Story.", wp('Tom Hanks')),
    (21664, AA, 'Judy Garland', '1922-06-10', '1969-06-22', False, 2, True, "Dorothy du Magicien d'Oz à 16 ans : elle y chante Over the Rainbow.", wp('Judy Garland')),
    (21665, AA, 'Gene Kelly', '1912-08-23', '1996-02-02', False, 2, True, "Danseur et chorégraphe ; il danse sous la pluie dans le film qu'il codirige.", wp('Gene Kelly')),
    (21666, AA, 'James Stewart', '1908-05-20', '1997-07-02', False, 2, True, "La vie est belle de Capra ; Fenêtre sur cour et Sueurs froides de Hitchcock.", wp('James Stewart')),
    (21667, AA, 'Jodie Foster', '1962-11-19', 'en cours', False, 2, True, "Enfant star de Taxi Driver ; Oscar pour Le Silence des agneaux.", wp('Jodie Foster')),
    (21668, AA, 'Anthony Hopkins', '1937-12-31', 'en cours', False, 2, True, "Acteur gallois, Hannibal Lecter dans Le Silence des agneaux.", wp('Anthony Hopkins')),
    (21669, AA, 'Christopher Lee', '1922-05-27', '2015-06-07', False, 1, True, "Dracula de la Hammer, Scaramanga chez James Bond, Saroumane dans Le Seigneur des anneaux.", wp('Christopher Lee')),
    (21670, AA, 'Sean Connery', '1930-08-25', '2020-10-31', False, 2, True, "Écossais, premier James Bond au cinéma, dans six films officiels.", wp('Sean Connery')),
    (21671, AA, 'George Lazenby', '1939-09-05', 'en cours', False, 1, True, "Mannequin australien, James Bond le temps d'un seul film.", wp('George Lazenby')),
    (21672, AA, 'Roger Moore', '1927-10-14', '2017-05-23', False, 2, True, "Le Saint à la télévision, puis James Bond dans sept films, record de la série.", wp('Roger Moore')),
    (21673, AA, 'Timothy Dalton', '1946-03-21', 'en cours', False, 1, True, "Acteur gallois venu du théâtre, James Bond plus sombre dans deux films.", wp('Timothy Dalton')),
    (21674, AA, 'Pierce Brosnan', '1953-05-16', 'en cours', False, 1, True, "Irlandais, James Bond dans quatre films de 1995 à 2002.", wp('Pierce Brosnan')),
    (21675, AA, 'Daniel Craig', '1968-03-02', 'en cours', False, 2, True, "James Bond plus brutal et plus fragile, dans cinq films de 2006 à 2021.", wp('Daniel Craig')),
    (21676, AA, 'Sophie Marceau', '1966-11-17', 'en cours', False, 1, True, "Révélée à 13 ans par La Boum ; Elektra King dans Le monde ne suffit pas.", wp('Sophie Marceau')),
    # Studios et entreprises
    (21677, GE, 'Warner Bros.', '1923-04-04', None, False, 2, False, "Studio fondé par quatre frères à Hollywood ; il lance le premier film parlant et les Looney Tunes.", wp('Warner Bros.')),
    (21678, GE, 'Metro-Goldwyn-Mayer', '1924-04-17', None, False, 2, False, "Le plus prestigieux studio de l'âge d'or d'Hollywood, au lion rugissant.", wp('Metro-Goldwyn-Mayer')),
    (21679, GE, 'The Walt Disney Company', '1923-10-16', None, False, 3, False, "Walt et Roy Disney fondent leur studio à Los Angeles ; il devient le premier groupe de divertissement au monde.", wp('The Walt Disney Company')),
    (21680, GE, 'DreamWorks', '1994-10-12', None, False, 1, False, "Studio fondé par Steven Spielberg, Jeffrey Katzenberg et David Geffen ; sa branche d'animation, rivale de Disney et de Pixar, produit Shrek.", wp('DreamWorks Pictures')),
    (21681, GE, 'Marvel Comics', '1939', None, False, 2, False, "Né sous le nom de Timely Comics à New York ; ses super-héros envahissent ensuite le cinéma.", wp('Marvel Comics')),
    (21682, GE, 'DC Comics', '1934', None, False, 2, False, "Éditeur new-yorkais de Superman, Batman et Wonder Woman.", wp('DC Comics')),
    (21683, GE, 'Gaumont', '1895-08-10', None, False, 2, False, "Fondée par Léon Gaumont, la plus ancienne société de cinéma encore en activité.", wp('Gaumont (entreprise)')),
    (21684, GE, 'Mattel', '1945', None, False, 1, False, "Fondée dans un garage de Californie ; elle vend Barbie et les petites voitures Hot Wheels.", wp('Mattel')),
    (21686, GE, 'Pan Am', '1927-03-14', '1991-12-04', False, 2, False, "Grande compagnie aérienne américaine : premiers vols transpacifiques, premier client du Boeing 707 et du 747.", wp('Pan American World Airways')),
    (21687, BC, 'White Star Line', '1845', '1934', False, 1, False, "Compagnie maritime de Liverpool, propriétaire de l'Olympic et du Titanic ; elle fusionne avec la Cunard en 1934.", wp('White Star Line')),
    # Presse
    (21688, GJ, 'Joseph Pulitzer', '1847-04-10', '1911-10-29', False, 2, True, "Patron du New York World ; il lègue sa fortune pour créer une école de journalisme et les prix qui portent son nom.", wp('Joseph Pulitzer')),
    (21689, GJ, 'William Randolph Hearst', '1863-04-29', '1951-08-14', False, 2, True, "Magnat de la presse à sensation, rival de Pulitzer ; il inspire Citizen Kane.", wp('William Randolph Hearst')),
    (21690, GJ, 'Lord Northcliffe', '1865-07-15', '1922-08-14', False, 1, True, "Alfred Harmsworth fonde le Daily Mail, presse populaire à grand tirage, puis achète le Times.", wp('Alfred Harmsworth')),
    (21691, GJ, 'Henry Luce', '1898-04-03', '1967-02-28', False, 1, True, "Fondateur de Time puis du magazine photo Life.", wp('Henry Luce')),
    (21692, GJ, 'Hubert Beuve-Méry', '1902-01-05', '1989-08-06', False, 2, True, "Fondateur et directeur du Monde pendant vingt-cinq ans, sous la signature Sirius.", wp('Hubert Beuve-Méry')),
    (21693, GJ, 'Pierre Lazareff', '1907-05-21', '1972-04-21', False, 1, True, "Patron de France-Soir, qui tire à plus d'un million d'exemplaires ; producteur de Cinq colonnes à la une.", wp('Pierre Lazareff')),
    (21694, GJ, 'Françoise Giroud', '1916-09-21', '2003-01-19', False, 2, True, "Cofondatrice de L'Express, puis secrétaire d'État à la Condition féminine en 1974.", wp('Françoise Giroud')),
    (21695, GJ, 'Jean-Jacques Servan-Schreiber', '1924-02-13', '2006-11-07', False, 1, True, "Fonde L'Express ; auteur du Défi américain.", wp('Jean-Jacques Servan-Schreiber')),
    (21696, GJ, 'Jean Prouvost', '1885-04-24', '1978-10-17', False, 1, True, "Industriel de la laine, patron de Paris-Soir puis de Paris Match.", wp('Jean Prouvost')),
    (21697, GJ, 'Rudolf Augstein', '1923-11-05', '2002-11-07', False, 1, True, "Fondateur du Spiegel ; emprisonné en 1962 pour une enquête sur l'armée, il est libéré sans procès.", wp('Rudolf Augstein')),
    (21698, GJ, 'Edwy Plenel', '1952-08-31', 'en cours', False, 1, True, "Ancien directeur de la rédaction du Monde, cofondateur de Mediapart.", wp('Edwy Plenel')),
    # Bande dessinée et animation
    (21699, DE, 'René Goscinny', '1926-08-14', '1977-11-05', False, 3, True, "Scénariste d'Astérix, de Lucky Luke et du Petit Nicolas ; cofondateur de Pilote.", wp('René Goscinny')),
    (21700, DE, 'Stan Lee', '1922-12-28', '2018-11-12', False, 2, True, "Scénariste et éditeur de Marvel : Spider-Man, les X-Men, les Quatre Fantastiques.", wp('Stan Lee')),
    (21701, DE, 'Bob Kane', '1915-10-24', '1998-11-03', False, 1, True, "Dessinateur new-yorkais qui crée Batman avec Bill Finger.", wp('Bob Kane')),
    (21702, DE, 'Jean Van Hamme', '1939-01-16', 'en cours', False, 1, True, "Scénariste belge à grand succès : Thorgal, XIII, Largo Winch.", wp('Jean Van Hamme')),
    (21703, DE, 'Alan Moore', '1953-11-18', 'en cours', False, 1, True, "Scénariste anglais de Watchmen et de V pour Vendetta.", wp('Alan Moore')),
    (21704, DE, 'Philippe Geluck', '1954-05-07', 'en cours', False, 1, True, "Humoriste belge, père du Chat.", wp('Philippe Geluck')),
    (21705, DE, 'Jean Roba', '1930-07-28', '2006-06-14', False, 1, True, "Dessinateur belge de Boule et Bill.", wp('Jean Roba')),
    (21706, DE, 'Richard F. Outcault', '1863-01-14', '1928-09-25', False, 1, True, "Créateur du Yellow Kid et de Buster Brown, aux débuts de la bande dessinée américaine.", wp('Richard F. Outcault')),
    (21707, DE, 'Louis Forton', '1879-01-14', '1934-02-25', False, 1, True, "Créateur des Pieds Nickelés, trois escrocs lancés dans L'Épatant en 1908.", wp('Louis Forton')),
    (21708, DE, 'Christian Binet', '1947-04-19', 'en cours', False, 1, True, "Auteur des Bidochon, publiés dans Fluide glacial.", wp('Christian Binet')),
    (21709, DE, 'Masashi Kishimoto', '1974-11-08', 'en cours', False, 1, True, "Mangaka de Naruto, l'une des séries les plus vendues au monde.", wp('Masashi Kishimoto')),
    (21710, DE, 'Hajime Isayama', '1986-08-29', 'en cours', False, 1, True, "Mangaka de L'Attaque des Titans, publiée de 2009 à 2021.", wp('Hajime Isayama')),
    (21711, DE, 'Naoko Takeuchi', '1967-03-15', 'en cours', False, 1, True, "Mangaka de Sailor Moon.", wp('Naoko Takeuchi')),
    (21712, DA, 'Matt Groening', '1954-02-15', 'en cours', False, 2, True, "Dessinateur américain, créateur des Simpson et de Futurama.", wp('Matt Groening')),
    (21713, DA, 'Dorothée', '1953-07-14', 'en cours', False, 1, True, "Animatrice de Récré A2 puis du Club Dorothée : elle fait découvrir les dessins animés japonais aux enfants français.", wp('Dorothée (animatrice)')),
    (21714, ST, 'Gene Roddenberry', '1921-08-19', '1991-10-24', False, 1, True, "Ancien pilote et policier de Los Angeles, créateur de Star Trek.", wp('Gene Roddenberry')),
    # Écrivains dont les livres deviennent des films
    (21715, EC, 'Edmond Rostand', '1868-04-01', '1918-12-02', False, 2, True, "Auteur de Cyrano de Bergerac, triomphe de 1897, et de L'Aiglon.", wp('Edmond Rostand')),
    (21716, EC, 'L. Frank Baum', '1856-05-15', '1919-05-06', False, 1, True, "Auteur du Magicien d'Oz (1900), suivi de treize autres livres sur le pays d'Oz.", wp('L. Frank Baum')),
    (21717, EC, 'Lew Wallace', '1827-04-10', '1905-02-15', False, 1, True, "Général de la guerre de Sécession, auteur du roman Ben-Hur.", wp('Lew Wallace')),
    (21718, EC, 'Philip K. Dick', '1928-12-16', '1982-03-02', False, 2, True, "Romancier de science-fiction ; ses livres deviennent Blade Runner, Total Recall, Minority Report.", wp('Philip K. Dick')),
    (21719, EC, 'Mario Puzo', '1920-10-15', '1999-07-02', False, 1, True, "Auteur du roman Le Parrain, qu'il adapte avec Coppola.", wp('Mario Puzo')),
    (21720, EC, 'Joseph Conrad', '1857-12-03', '1924-08-03', False, 2, True, "Marin né en Pologne, devenu grand romancier anglais : Au cœur des ténèbres, Lord Jim.", wp('Joseph Conrad')),
    # Musique
    (21721, MU, 'Jim Morrison', '1943-12-08', '1971-07-03', False, 2, True, "Chanteur et poète des Doors, mort à Paris à 27 ans ; enterré au Père-Lachaise.", wp('Jim Morrison')),
    (21722, MU, 'Kurt Cobain', '1967-02-20', '1994-04-05', False, 2, True, "Chanteur et guitariste de Nirvana, figure du grunge, mort à 27 ans.", wp('Kurt Cobain')),
    (21723, CH, 'Sting', '1951-10-02', 'en cours', False, 1, True, "Chanteur et bassiste de The Police, puis carrière solo.", wp('Sting')),
    (21724, CH, 'Plácido Domingo', '1941-01-21', 'en cours', False, 2, True, "Ténor espagnol, l'un des Trois Ténors avec Pavarotti et Carreras.", wp('Plácido Domingo')),
    (21725, CH, 'José Carreras', '1946-12-05', 'en cours', False, 1, True, "Ténor catalan ; le concert des Trois Ténors à Rome en 1990 célèbre sa guérison d'une leucémie.", wp('José Carreras')),
    (21726, MU, 'Les Trois Ténors', '1990-07-07', None, False, 2, False, "Pavarotti, Domingo et Carreras chantent ensemble aux thermes de Caracalla, la veille de la finale de la Coupe du monde.", wp('Les Trois Ténors')),
    # Vie quotidienne
    (21727, AL, 'Will Keith Kellogg', '1860-04-07', '1951-10-06', False, 1, True, "Il fonde en 1906 l'entreprise des corn flakes, mis au point avec son frère, médecin d'un sanatorium.", wp('Will Keith Kellogg')),
    (21728, GE, 'Hachette', '1826-08-12', None, False, 1, False, "Louis Hachette rachète une librairie à Paris ; l'éditeur scolaire devient un grand groupe de livres et de presse.", wp('Hachette Livre')),
    # Compléments : cocréateurs et chanteurs de groupes
    (21729, DE, 'Steve Ditko', '1927-11-02', '2018-06-29', False, 1, True, "Dessinateur de Marvel, cocréateur de Spider-Man et de Doctor Strange.", wp('Steve Ditko')),
    (21730, DE, 'Bill Finger', '1914-02-08', '1974-01-18', False, 1, True, "Scénariste resté longtemps dans l'ombre, cocréateur de Batman ; DC Comics le crédite officiellement en 2015.", wp('Bill Finger')),
    (21731, MU, 'Roger Waters', '1943-09-06', 'en cours', False, 1, True, "Bassiste et principal parolier de Pink Floyd : The Dark Side of the Moon, The Wall.", wp('Roger Waters')),
    (21732, CH, 'Robert Smith', '1959-04-21', 'en cours', False, 1, True, "Chanteur de The Cure, cheveux en bataille et rouge à lèvres.", wp('Robert Smith (musicien)')),
    (21733, CH, 'Chris Martin', '1977-03-02', 'en cours', False, 1, True, "Chanteur et pianiste de Coldplay.", wp('Chris Martin')),
    (21734, CH, 'Catherine Ringer', '1957-10-18', 'en cours', False, 1, True, "Voix des Rita Mitsouko, avec son compagnon Fred Chichin.", wp('Catherine Ringer')),
    (21735, CH, 'Nicola Sirkis', '1959-06-22', 'en cours', False, 1, True, "Chanteur et fondateur d'Indochine.", wp('Nicola Sirkis')),
    (21736, CH, 'Jean-Louis Aubert', '1955-04-12', 'en cours', False, 1, True, "Chanteur et guitariste de Téléphone, puis carrière solo.", wp('Jean-Louis Aubert')),
]


PAYS_PAR2 = """
21631 US|21632 US|21633 US|21634 US|21635 CA|21636 US|21637 GB|21638 GB|21639 NZ|21640 US|21641 CZ,US|21642 FR|21643 FR|21644 FR|21645 FR
21646 FR|21647 FR|21648 FR|21649 FR|21650 FR|21651 FR|21652 FR|21653 FR|21654 FR|21655 FR|21656 FR|21657 FR|21658 FR|21659 US|21660 US
21662 US|21663 US|21664 US|21665 US|21666 US|21667 US|21668 GB|21669 GB|21670 GB|21671 AU|21672 GB|21673 GB|21674 IE|21675 GB
21676 FR|21677 US|21678 US|21679 US|21680 US|21681 US|21682 US|21683 FR|21684 US|21686 US|21687 GB|21688 US|21689 US|21690 GB
21691 US|21692 FR|21693 FR|21694 FR|21695 FR|21696 FR|21697 DE|21698 FR|21699 FR|21700 US|21701 US|21702 BE|21703 GB|21704 BE|21705 BE
21706 US|21707 FR|21708 FR|21709 JP|21710 JP|21711 JP|21712 US|21713 FR|21714 US|21715 FR|21716 US|21717 US|21718 US|21719 US|21720 GB,PL
21721 US|21722 US|21723 GB|21724 ES|21725 ES|21726 IT|21727 US|21728 FR|21729 US|21730 US|21731 GB|21732 GB|21733 GB|21734 FR|21735 FR|21736 FR
"""
