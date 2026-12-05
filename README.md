# Frise du temps

Une frise chronologique sans début ni fin, qui se parcourt comme une carte.

- Glisser dans tous les sens pour voyager dans le temps et entre les familles.
- Pincer ou toucher deux fois pour zoomer, du mois jusqu’à 100 000 ans.
- Toucher un nom pour ouvrir sa fiche et voir qui vivait au même moment.
- Temps en bas, les personnes et tout ce qui dure 30 ans ou plus (empires, courants, guerres longues…) sont rangés dans un ruban au-dessus des années (sauf les entreprises, les journaux, les bandes dessinées, les groupes de musique et les modèles de voitures, qui restent dans leur famille), en traits fins de la couleur de leur famille. Toucher un événement allume les vies qui le traversent ; quand une fiche est ouverte, le ruban se place au-dessus d'elle. Tirer la poignée du ruban, ou la toucher, fait passer des traits aux noms. Réglage : Frise › « Vies et longues périodes dans un ruban ».
- Réglages rangés en sections repliables (Écran, Frise, Noms, Gestes, Ma vie, Mes fiches, Application), chacune résumée en une ligne ; « Actualiser l’application » et le numéro de version restent toujours visibles en bas.

Les fiches que vous ajoutez restent dans votre téléphone. Elles ne sont jamais envoyées sur GitHub ni ailleurs. Le bouton « Exporter mes fiches » des réglages crée un fichier de sauvegarde à garder de côté.

Les fiches recherchées et sourcées (automobile, architectes, peintres…) sont dans `catalogue.js`, produit par `outils/generer_catalogue.py` à partir de `outils/fiches_source.py`. À chaque mise à jour, l'application ajoute les nouvelles fiches sans toucher à celles que vous avez créées ou modifiées. Chaque fiche a une sous-catégorie, que l'on peut masquer depuis l'icône des familles. Le choix « Personnages », au même endroit, masque ou réaffiche d'un coup toutes les personnes, quelle que soit leur famille. Au même endroit, les « Thèmes » (Guerre et paix, Lieux et bâtiments, Croyances, Communication, Santé) réunissent des sous-catégories de plusieurs familles : choisir un thème ne masque rien, ses fiches gardent leur couleur et tout le reste passe en pâle. La pastille en haut de l'écran retire le thème. Des liens vérifiés relient aussi des personnes aux fiches qui parlent d'elles (Galilée et le procès de Galilée, Molière et Tartuffe…) : ils apparaissent dans « Liens » de la fiche et en fil sur la frise. Ils sont dans `liens.js`, produit par `outils/liens.py` à partir de `outils/liens_source.py`.

Fichiers : `index.html`, `style.css`, `app.js` (la frise), `catalogue.js` (les fiches recherchées, produites par `outils/`), `sw.js` (usage hors ligne), `manifest.webmanifest` (installation sur l’écran d’accueil).
