# Frise du temps : règles pour les sessions qui travaillent sur ce dépôt

Plusieurs sessions modifient ce dépôt en même temps. Ces règles évitent qu'elles s'écrasent.

## L'utilisatrice

- Elle écrit en français et lit les réponses sur son téléphone : réponses courtes, sans jargon.
- Elle veut une interface épurée, rien qui fasse « fait par IA ».
- Elle veut qu'on lui dise franchement quand une idée n'est pas bonne.
- Elle teste l'application en ligne (GitHub Pages) : chaque changement publié doit fonctionner.

## Avant de publier

1. `git fetch --depth=50 origin main` puis `git rebase origin/main`. Ne jamais pousser en force.
2. En cas de conflit sur un fichier produit (`catalogue.js`, `pays.js`, `liens.js`), ne pas le résoudre à la main :
   reprendre la version distante, puis relancer `python3 outils/generer_catalogue.py`, `python3 outils/pays.py`, `python3 outils/liens.py`.
3. Version : augmenter de 0,01 **après** le rebase, aux deux endroits, `VERSION_APPLI` dans `app.js` et `VERSION` dans `sw.js`.
   Si une autre session a déjà pris ce numéro, prendre le suivant.
4. Vérifier `node --check app.js apprendre.js`, puis ouvrir la page dans un navigateur (390 × 844) et vérifier qu'il n'y a pas d'erreur.
5. Message de commit en français, terminé par « ; version X.YY ».

## Fiches du catalogue

- Ne jamais modifier `catalogue.js` à la main : écrire un fichier `outils/lot_*.py`, l'importer dans `outils/fiches_source.py`
  (et ses pays dans `outils/pays.py`), puis lancer les générateurs.
- Numéros : prendre une plage libre (vérifier dans `catalogue.js` et `grep` dans `outils/`), jamais réutiliser un numéro.
- Chaque fiche a une source. Préférer le lien exact d'un article (`fr.wikipedia.org/wiki/…`) à une recherche Wikipédia.
  Les recherches dont le terme est un titre d'article vérifié (`outils/wiki_verifies.py`, liste OK) deviennent des liens directs dans `catalogue.js`.
  `SANS_ARTICLE` et `HOMONYMIE` listent les recherches à corriger dans les lots ; `CORRECTIONS` (même fichier) donne, par numéro de fiche, l'article choisi à la main (« en: » pour un article en anglais, faute d'article en français ; une adresse complète pour une autre source sérieuse, vie-publique ou Sénat par exemple).
- Dates incertaines : `vers` à True, et le dire dans le texte.
- Importance : à l'échelle de toute l'histoire, pas de la rubrique. 5 : tournant de l'histoire du monde (révolution néolithique, Révolution française, premiers pas sur la Lune) ; 4 : grand repère de son siècle ; 3 : marquant dans son domaine. Le premier avion de ligne d'une rubrique n'est pas un 5. Les corrections d'importance se font dans `outils/importances.py`, avec leur raison.
- Avant d'ajouter une personne, vérifier qu'elle n'existe pas déjà sous un autre nom (ex. « Louis-Napoléon Bonaparte » pour Napoléon III).
- Vérifier les dates sur au moins une source sérieuse ; quand les sources divergent, garder la plus courante et le signaler.

## Liens entre fiches

- Source : `outils/liens_source.py`, une ligne par lien `(a, b, type)`, avec un commentaire lisible. `outils/liens.py` produit `liens.js`.
- Types : `cree` (auteur de), `bati` (a fait bâtir), `courant` (figure de), `influence`, `maitre`, `episode` (épisode de), `fin` (met fin à),
  `debut` (déclenche), `conserve` (conservé dans), `rival` (rival de), `lie` (lié à). Un nouveau type s'ajoute dans `outils/liens.py` **et** dans `TYPES_LIENS` (`apprendre.js`).
- `python3 outils/candidats_liens.py` propose des liens (nom complet cité dans une fiche ; `--courts` : nom de famille seul, beaucoup d’homonymes). Rien n'est ajouté tout seul :
  relire chaque proposition. Un refus va dans `outils/liens_refuses.py` avec sa raison, pour ne plus être reproposé.
- Pas de lien qui laisse entendre une responsabilité non établie (commanditaire d'un assassinat, etc.).
- `episode` / `fin` / `debut` : la date de l'événement doit tomber dans celle de la guerre ou de la période.

## Thèmes

- `THEMES` dans `app.js`. Un thème doit réunir des sous-catégories de plusieurs familles (moins d'environ 80 % de ses fiches dans une seule famille).
  Pas de thème qui recopie une famille entière : le filtre des familles le fait déjà.
- Un regroupement qui tient presque entier dans une famille (personnes et ce qu'elles ont fait : Peinture, Musique…) prend `fam: '<famille>'` :
  il s'affiche sous sa famille, dans les sous-catégories, et non avec les thèmes.
- `lies: true` ajoute au thème les fiches reliées à ses fiches (utilisé pour « Procès et accusés »).
