# Corrections automatiques de lisibilité, appliquées à tous les textes de fiches par generer_catalogue.py.
# Règles tirées des guides du projet (Santé publique France 2026, « Rédiger clairement », guide de rédaction administrative) :
# une idée par phrase, ponctuation simple, siècles en chiffres arabes, pas d'abréviation.
# Les réécritures à la main (phrases trop longues, parenthèses) sont dans textes_clairs*.py.
import re

ROMAINS = {'I': 1, 'V': 5, 'X': 10, 'L': 50}


def arabe(romain):
    total, prec = 0, 0
    for c in reversed(romain):
        v = ROMAINS[c]
        total += -v if v < prec else v
        prec = max(prec, v)
    return total


def siecle(m):
    n = arabe(m.group(1))
    suffixe = 'er' if n == 1 else 'e'
    return f'{n}{suffixe}{m.group(2)}'


def point_virgule(texte):
    """« A ; b » devient « A. B » : une idée par phrase."""
    def maj(m):
        suite = m.group(1)
        return '. ' + suite[0].upper() + suite[1:]
    return re.sub(r'\s*;\s+(\S+)', maj, texte)


def rendre_lisible(texte):
    if not texte:
        return texte
    t = texte
    # Siècles et millénaires en chiffres arabes (les noms propres comme Louis XIV ou la Ve République ne changent pas)
    t = re.sub(r'\b([IVXL]+)(?:e|er|ème)(\s+(?:siècles?|millénaires?))', siecle, t)
    t = re.sub(r'\b([IVXL]+)(?:e|er)(\s+et\s+\d+e\s+siècles?)', siecle, t)
    t = re.sub(r'\b([IVXL]+)e(\s+et\s+)(?=[IVXL]+e\s+siècles?)', siecle, t)
    t = re.sub(r'\b([IVXL]+)(?:e|er)(\s+et\s+\d+e\s+siècles?)', siecle, t)
    t = re.sub(r'\b([IVXL]+)(?:e|er)(\s+dynasties?)', siecle, t)
    # « au XIXe. » sans le mot siècle
    t = re.sub(r'\b(au|du|le)\s+([IVXL]{2,})e\b(?=\s*[.,;])', lambda m: m.group(1) + ' ' + str(arabe(m.group(2))) + 'e siècle', t)
    # Abréviations courantes écrites en entier
    t = t.replace('av. J.-C.', 'avant J.-C.').replace('apr. J.-C.', 'après J.-C.')
    # Points-virgules remplacés par des points
    t = point_virgule(t)
    return t


if __name__ == '__main__':
    essais = ["Actif au XIIIe siècle.", "Aux IVe et Ve siècles av. J.-C.", "Mort à Médine ; prophète de l'islam.",
              "Louis XIV et la Ve République.", "Au Ier siècle.", "Entre les XVIe et XVIIe siècles."]
    for e in essais:
        print(e, '→', rendre_lisible(e))
