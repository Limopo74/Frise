# Produit catalogue.js à partir de fiches_source.py.
# Usage : python3 outils/generer_catalogue.py
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from fiches_source import FICHES, FAMILLE_DE, REMPLACEES, S  # noqa: E402
from periodes import PERIODES  # noqa: E402
from wiki_verifies import OK as WIKI_OK, CORRECTIONS as WIKI_CORR  # noqa: E402
from urllib.parse import quote, unquote  # noqa: E402

RECHERCHE = 'https://fr.wikipedia.org/w/index.php?search='
WIKI_OK = set(WIKI_OK)


def lien_direct(url):
    """Remplace une recherche Wikipédia par le lien de l'article, quand le titre a été vérifié."""
    if url.startswith(RECHERCHE):
        terme = unquote(url[len(RECHERCHE):])
        if terme in WIKI_OK:
            return 'https://fr.wikipedia.org/wiki/' + quote(terme.replace(' ', '_'), safe="_()',-.")
    return url
from importances import IMPORTANCES  # noqa: E402
from textes_longs import TEXTES_LONGS  # noqa: E402
from textes_clairs import TEXTES_CLAIRS  # noqa: E402
from lisibilite import rendre_lisible  # noqa: E402

MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août',
        'septembre', 'octobre', 'novembre', 'décembre']


def an_texte(y):
    return ('−' + str(-y)) if y < 0 else str(y)


def lire(d, vers=False):
    """Renvoie (valeur numérique, texte affiché)."""
    neg = d.startswith('-')
    parties = d.lstrip('-').split('-')
    y = int(parties[0]) * (-1 if neg else 1)
    if len(parties) == 1:
        return float(y), ('vers ' if vers else '') + an_texte(y)
    mo = int(parties[1])
    if len(parties) == 2:
        return round(y + (mo - 1) / 12 + 0.01, 4), MOIS[mo - 1] + ' ' + an_texte(y)
    j = int(parties[2])
    return round(y + (mo - 1) / 12 + (j - 1) / 365, 4), ('1er' if j == 1 else str(j)) + ' ' + MOIS[mo - 1] + ' ' + an_texte(y)


def main():
    vus = set()
    sortie = []
    for (num, rub, titre, debut, fin, vers, imp, pers, texte, src) in FICHES:
        assert num not in vus, num
        vus.add(num)
        assert rub in FAMILLE_DE, rub
        # Importance revue à l'échelle de toute l'histoire (outils/importances.py)
        imp = IMPORTANCES.get(num, (imp,))[0]
        assert 1 <= imp <= 5
        a, at = lire(debut, vers)
        f = {'k': num, 'r': rub, 'f': FAMILLE_DE[rub], 'n': titre, 'a': a, 'at': at, 'i': imp}
        if fin == 'en cours':
            f['ec'] = 1
        elif fin:
            b, bt = lire(fin)
            assert b >= a, titre
            f['b'], f['bt'] = b, bt
        if pers:
            f['p'] = 1
        # Texte allongé des grandes fiches (outils/textes_longs.py)
        texte = TEXTES_LONGS.get(num, texte)
        # Réécriture à la main pour la lecture facile (outils/textes_clairs.py), puis corrections automatiques
        texte = rendre_lisible(TEXTES_CLAIRS.get(num, texte))
        if texte:
            f['t'] = texte
        if src:
            f['s'] = lien_direct(src[2:]) if src.startswith('u:') else S[src]
            if num in WIKI_CORR and f['s'].startswith(RECHERCHE):
                t = WIKI_CORR[num]
                if t.startswith('http'):
                    f['s'] = t
                else:
                    lang = 'en' if t.startswith('en:') else 'fr'
                    t = t[3:] if lang == 'en' else t
                    f['s'] = f'https://{lang}.wikipedia.org/wiki/' + quote(t.replace(' ', '_'), safe="_()',-.")
        if num in PERIODES:
            lib, d1, d2 = PERIODES[num]
            f['pl'] = lib
            f['pa'], f['pat'] = lire(d1)
            if d2 == 'en cours':
                f['pec'] = 1
            else:
                f['pb'], f['pbt'] = lire(d2)
            assert f.get('pec') or f['pb'] >= f['pa'], titre
        sortie.append(f)
    version = hashlib.sha1(json.dumps(sortie, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:10]
    texte = ('// Fichier produit par outils/generer_catalogue.py : ne pas modifier à la main.\n'
             '// Fiches recherchées et sourcées, ajoutées à la frise à chaque mise à jour.\n'
             'const CATALOGUE = ' + json.dumps({'version': version, 'remplacees': REMPLACEES, 'fiches': sortie},
                                               ensure_ascii=False, separators=(',', ':')) + ';\n')
    chemin = os.path.join(os.path.dirname(__file__), '..', 'catalogue.js')
    with open(chemin, 'w', encoding='utf-8') as fh:
        fh.write(texte)
    assert set(PERIODES) <= vus, set(PERIODES) - vus
    assert set(IMPORTANCES) <= vus, set(IMPORTANCES) - vus
    assert set(TEXTES_LONGS) <= vus, set(TEXTES_LONGS) - vus
    assert set(TEXTES_CLAIRS) <= vus, set(TEXTES_CLAIRS) - vus
    print(len(sortie), 'fiches, version', version)


if __name__ == '__main__':
    main()
