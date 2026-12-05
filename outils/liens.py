"""Produit liens.js à partir de outils/liens_source.py : liens vérifiés entre fiches du catalogue."""
import json, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from liens_source import LIENS

racine = os.path.dirname(ICI)
texte = open(os.path.join(racine, 'catalogue.js'), encoding='utf-8').read()
cles = {f['k'] for f in json.loads(texte[texte.index('{'):texte.rindex('}') + 1])['fiches']}
gardes, vus = [], set()
TYPES = ('cree', 'bati', 'courant', 'influence', 'maitre', 'episode', 'fin', 'debut', 'conserve', 'rival', 'lie')
for lien in LIENS:
    a, b = lien[0], lien[1]
    t = lien[2] if len(lien) > 2 else 'lie'
    assert t in TYPES, lien
    if a in cles and b in cles and (a, b) not in vus:
        vus.add((a, b)); gardes.append([a, b] if t == 'lie' else [a, b, t])
absents = len(LIENS) - len(gardes)
with open(os.path.join(racine, 'liens.js'), 'w', encoding='utf-8') as s:
    s.write('// Produit par outils/liens.py : liens vérifiés entre fiches du catalogue (numéros des fiches, puis le type s’il n’est pas « lié à »).\n')
    s.write('const LIENS_CATALOGUE = ' + json.dumps(gardes, separators=(',', ':')) + ';\n')
print(len(gardes), 'liens écrits', '·', absents, 'ignorés (doublon ou fiche absente)' if absents else '')
