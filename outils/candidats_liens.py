"""Propose des liens à relire : une fiche qui cite en toutes lettres le nom d'une personne du catalogue.
Écarte les liens déjà posés (liens_source.py) et ceux déjà refusés (liens_refuses.py).
Usage : python3 outils/candidats_liens.py [--courts]   (affiche une ligne par proposition ; rien n'est ajouté tout seul)"""
import collections, json, os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from liens_source import LIENS
from liens_refuses import REFUSES

texte = open(os.path.join(os.path.dirname(ICI), 'catalogue.js'), encoding='utf-8').read()
F = json.loads(texte[texte.index('{'):texte.rindex('}') + 1])['fiches']
deja = {frozenset(l[:2]) for l in LIENS} | {frozenset(r[:2]) for r in REFUSES}
pers = [f for f in F if f.get('p')]
nb = collections.Counter(f['n'] for f in pers)
# Noms sans ambiguïté : uniques, et soit composés, soit d'au moins 6 lettres
par = {f['n']: f for f in pers if nb[f['n']] == 1 and (' ' in f['n'] or len(f['n']) >= 6)}
rx = re.compile(r'(?<![\w-])(' + '|'.join(sorted(map(re.escape, par), key=len, reverse=True)) + r')(?![\w-])')
n = 0
for f in F:
    if f.get('p'):
        continue
    t = f['n'] + ' ' + f['t']
    for nom in sorted(set(rx.findall(t))):
        p = par[nom]
        if frozenset((p['k'], f['k'])) in deja:
            continue
        i = t.find(nom)
        print(f"({p['k']}, {f['k']}),  # {nom} → {f['n']}  |  …{t[max(0, i - 40):i + len(nom) + 30]}…")
        n += 1

# --courts : la fiche ne cite que le nom de famille (« Disney », « Hitchcock »). Beaucoup d'homonymes : tout relire.
# Noms qui sont aussi des mots ou des lieux courants : jamais proposés.
NOMS_COMMUNS = {'France', 'Paris', 'Louis', 'Charles', 'Tour', 'John', 'Philippe', 'Pierre', 'Petit', 'Paul', 'François',
    'Washington', 'Moore', 'Michel', 'Lewis', 'Victor', 'Davis', 'David', 'Bernard', 'Rouge', 'Bonaparte', 'Woods', 'Roland',
    'Brown', 'Prusse', 'Pierce', 'Arthur', 'Long', 'Auguste', 'Otto', 'Park', 'André', 'César', 'Nouvel', 'Cartier', 'Gandhi',
    'Lang', 'Jones', 'Lion', "d'Espagne", 'Friedrich', 'Morrison', 'Wonder', 'London', 'Berry', 'Cabral', 'Pasteur'}
if '--courts' in sys.argv:
    def court(nom):
        m = nom.split()
        if len(m) < 2 or len(m[-1]) < 4 or re.fullmatch(r"[IVX]+|Ier|\(.*\)|le|la|de|du", m[-1]) or m[-1] in NOMS_COMMUNS:
            return None
        return m[-1]
    nbc = collections.Counter(court(f['n']) for f in pers)
    parc = {court(f['n']): f for f in pers if court(f['n']) and nbc[court(f['n'])] == 1}
    rxc = re.compile(r'(?<![\w-])(' + '|'.join(sorted(map(re.escape, parc), key=len, reverse=True)) + r')(?![\w-])')
    nc = 0
    for f in F:
        if f.get('p'):
            continue
        t = f['n'] + ' ' + f['t']
        for nom in sorted(set(rxc.findall(t))):
            p = parc[nom]
            # Nom complet déjà cité (proposé plus haut), lien connu, ou fiche datée avant sa naissance
            if p['n'] in t or frozenset((p['k'], f['k'])) in deja or f['a'] < p['a'] - 5:
                continue
            i = t.find(nom)
            print(f"({p['k']}, {f['k']}),  # {p['n']} → {f['n']}  |  …{t[max(0, i - 40):i + len(nom) + 30]}…")
            nc += 1
    print(nc, 'propositions par nom court à relire', file=sys.stderr)
print(n, 'propositions à relire', file=sys.stderr)
