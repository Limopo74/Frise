# Textes allongés (environ trois fois plus de mots) des fiches d'importance 5, 4 puis 3, rubrique par rubrique.
# Ils remplacent le texte du lot dans generer_catalogue.py. Une fiche absente garde son texte.
from textes_longs_a import TEXTES_A
from textes_longs_b import TEXTES_B
from textes_longs_c import TEXTES_C
from textes_longs_d import TEXTES_D
from textes_longs_e import TEXTES_E

TEXTES_LONGS = {}
for _partie in (TEXTES_A, TEXTES_B, TEXTES_C, TEXTES_D, TEXTES_E):
    assert not set(_partie) & set(TEXTES_LONGS)
    TEXTES_LONGS.update(_partie)
