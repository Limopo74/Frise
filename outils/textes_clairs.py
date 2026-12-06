# Textes réécrits à la main pour être faciles à lire (phrases de 20 mots au plus, sans parenthèses,
# mots courants, voix active), sans raccourcir les fiches. Numéro → texte.
# Ils passent avant textes_longs.py ; lisibilite.py s'applique ensuite à tous les textes.
# Nouveau lot = nouvelle partie textes_clairs_b.py, _c… ajoutée ci-dessous.
from textes_clairs_a import TEXTES_CLAIRS_A

TEXTES_CLAIRS = {}
for _partie in (TEXTES_CLAIRS_A,):
    assert not set(_partie) & set(TEXTES_CLAIRS)
    TEXTES_CLAIRS.update(_partie)
