# Humoristes : la rubrique n'avait que 12 fiches, toutes d'hommes, de France et des États-Unis.
# Dates vérifiées une à une sur le web (Wikipédia, Britannica, IMDb, L'Encyclopédie canadienne, presse) ;
# quand les sources divergent, c'est écrit dans la fiche. Numéros 22460 et suivants.
from urllib.parse import quote

HU = 'Humoristes'


def rech(terme):
    """Lien vers la recherche Wikipédia en français."""
    return 'u:https://fr.wikipedia.org/w/index.php?search=' + quote(terme)


LOT_HUM = [
    (22460, HU, 'Alphonse Allais', '1854-10-20', '1905-10-28', False, 2, True, "Écrivain de l'absurde et des jeux de mots, figure du cabaret du Chat Noir à Montmartre.", rech('Alphonse Allais')),
    (22461, HU, 'Stan Laurel', '1890-06-16', '1965-02-23', False, 2, True, "Moitié maigre du duo Laurel et Hardy, qui tourne plus de cent films avec Oliver Hardy ; il en écrit une grande partie des gags.", rech('Stan Laurel')),
    (22462, HU, 'Totò', '1898-02-15', '1967-04-15', False, 2, True, "« Le prince du rire » napolitain, vedette de près de cent films italiens.", rech('Totò')),
    (22463, HU, 'Cantinflas', '1911-08-12', '1993-04-20', False, 2, True, "Le grand comique mexicain, roi du baratin ; Passepartout dans Le Tour du monde en quatre-vingts jours (1956).", rech('Cantinflas')),
    (22464, HU, 'Francis Blanche', '1921-07-20', '1974-07-06', False, 1, True, "Complice de Pierre Dac pour le feuilleton radio Signé Furax, roi du canular téléphonique. Certaines sources le font naître le 21 juillet.", rech('Francis Blanche')),
    (22465, HU, 'Benny Hill', '1924-01-21', '1992-04-20', False, 1, True, "Son émission de sketches et de poursuites en accéléré passe à la télévision britannique pendant près de quarante ans et dans plus de cent pays.", rech('Benny Hill')),
    (22466, HU, 'Jerry Lewis', '1926-03-16', '2017-08-20', False, 2, True, "Comique burlesque américain, partenaire de Dean Martin puis réalisateur du Tombeur de ces dames et de Docteur Jerry et Mister Love ; adoré en France.", rech('Jerry Lewis')),
    (22467, HU, 'Sylvie Joly', '1934-10', '2015-09-04', False, 1, True, "Avocate devenue l'une des pionnières du one-woman-show en France. Née le 18 ou le 28 octobre selon les sources.", rech('Sylvie Joly')),
    (22468, HU, 'Yvon Deschamps', '1935-07-31', 'en cours', False, 1, True, "Monologuiste québécois ; son « Les unions, qu'ossa donne ? » (1968) fonde l'humour social au Québec.", rech('Yvon Deschamps')),
    (22469, HU, 'Adel Imam', '1940-05-17', 'en cours', False, 1, True, "Le plus célèbre comédien du monde arabe, vedette du cinéma et du théâtre égyptiens.", rech('Adel Imam')),
    (22470, HU, 'Richard Pryor', '1940-12-01', '2005-12-10', False, 2, True, "Il fait du stand-up un art de raconter sa vie et le racisme aux États-Unis ; premier lauréat du prix Mark Twain de l'humour.", rech('Richard Pryor')),
    (22471, HU, 'Zouc', '1950-04-29', 'en cours', False, 1, True, "Humoriste suisse qui joue seule, en robe noire, les gens ordinaires de son Jura natal.", rech('Zouc')),
    (22472, HU, 'Ken Shimura', '1950-02-20', '2020-03-29', False, 1, True, "Le comique le plus populaire de la télévision japonaise, membre des Drifters ; sa mort du Covid-19 bouleverse le Japon.", rech('Ken Shimura')),
    (22473, HU, 'Rowan Atkinson', '1955-01-06', 'en cours', False, 2, True, "Créateur de Mr Bean, personnage presque muet connu dans le monde entier, et de la Vipère noire.", rech('Rowan Atkinson')),
    (22474, HU, 'Muriel Robin', '1955-08-02', 'en cours', False, 1, True, "Ses sketches, comme « Le Noir » ou « L'Addition », sont devenus des classiques du one-woman-show.", rech('Muriel Robin')),
    (22475, HU, 'Élie Kakou', '1960-01-12', '1999-06-10', False, 1, True, "Né à Nabeul en Tunisie, il crée Madame Sarfati et ses personnages travestis ; mort à 39 ans.", rech('Élie Kakou')),
    (22476, HU, 'Valérie Lemercier', '1964-03-09', 'en cours', False, 1, True, "Humoriste, actrice et réalisatrice : Les Visiteurs, Palais royal !, Aline.", rech('Valérie Lemercier')),
    (22477, HU, 'Gad Elmaleh', '1971-04-19', 'en cours', False, 1, True, "Né à Casablanca, il remplit les salles avec La Vie normale puis tente sa chance en anglais aux États-Unis.", rech('Gad Elmaleh')),
    (22478, HU, 'Florence Foresti', '1973-11-08', 'en cours', False, 1, True, "Révélée à la télévision par ses imitations, elle remplit les grandes salles avec ses spectacles.", rech('Florence Foresti')),
    (22479, HU, 'Jamel Debbouze', '1975-06-18', 'en cours', False, 1, True, "Né à Paris, grandi à Trappes ; il lance le Jamel Comedy Club et le Marrakech du rire.", rech('Jamel Debbouze')),
    (22480, HU, 'Blanche Gardin', '1977-04-03', 'en cours', False, 1, True, "Révélée par le Jamel Comedy Club, humour noir et sans tabou ; Molière de l'humour.", rech('Blanche Gardin')),
    # Moments
    (22481, HU, 'Premier « Saturday Night Live »', '1975-10-11', None, False, 2, False, "Émission de sketches en direct de New York, animée par George Carlin le premier soir ; elle a lancé des générations de comiques.", rech('Saturday Night Live')),
    (22482, HU, 'Premier festival Juste pour rire', '1983-07-14', None, False, 1, False, "À Montréal, d'abord quatre spectacles en français ; il devient le plus grand festival d'humour du monde.", rech('Juste pour rire')),
    (22483, HU, 'Le Jamel Comedy Club', '2006', None, False, 1, False, "Scène de stand-up lancée par Jamel Debbouze à Paris ; elle révèle Fabrice Éboué, Thomas Ngijol, Blanche Gardin et d'autres.", rech('Jamel Comedy Club')),
]


PAYS_HUM = """
22460 FR|22461 GB,US|22462 IT|22463 MX|22464 FR|22465 GB|22466 US|22467 FR|22468 CA|22469 EG|22470 US|22471 CH|22472 JP|22473 GB|22474 FR|22475 TN,FR|22476 FR|22477 MA,FR|22478 FR|22479 FR|22480 FR|22481 US|22482 CA|22483 FR
"""
