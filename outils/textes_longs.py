# Textes allongés (environ trois fois plus de mots) des fiches d'importance 4 et 5.
# Ils remplacent le texte du lot dans generer_catalogue.py. Une fiche absente garde son texte.
from textes_longs_a import TEXTES_A
from textes_longs_b import TEXTES_B
from textes_longs_c import TEXTES_C

TEXTES_LONGS = {}
for _partie in (TEXTES_A, TEXTES_B, TEXTES_C):
    assert not set(_partie) & set(TEXTES_LONGS)
    TEXTES_LONGS.update(_partie)
