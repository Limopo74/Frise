# Frise du temps

Une frise chronologique sans début ni fin, qui se parcourt comme une carte.

- Glisser dans tous les sens pour voyager dans le temps et entre les familles.
- Pincer ou toucher deux fois pour zoomer, du mois jusqu’à 100 000 ans.
- Toucher un nom pour ouvrir sa fiche et voir qui vivait au même moment.
- La frise est verticale par défaut (téléphone en portrait). Réglages : frise horizontale, apparence Auto / Clair / Sombre, actualiser l’application.

Les fiches que vous ajoutez restent dans votre téléphone. Elles ne sont jamais envoyées sur GitHub ni ailleurs. Le bouton « Exporter mes fiches » des réglages crée un fichier de sauvegarde à garder de côté.

Les fiches recherchées et sourcées (automobile, architectes, peintres…) sont dans `catalogue.js`, produit par `outils/generer_catalogue.py` à partir de `outils/fiches_source.py`. À chaque mise à jour, l'application ajoute les nouvelles fiches sans toucher à celles que vous avez créées ou modifiées. Chaque fiche a une sous-catégorie, que l'on peut masquer depuis l'icône des familles.

Fichiers : `index.html`, `style.css`, `app.js` (la frise), `catalogue.js` (les fiches recherchées, produites par `outils/`), `sw.js` (usage hors ligne), `manifest.webmanifest` (installation sur l’écran d’accueil).
