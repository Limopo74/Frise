import urllib.parse, sys
I = {
 'cible': '<circle cx="10" cy="10" r="6.5"/><circle cx="10" cy="10" r="2"/>',
 'crayon': '<path d="M4 16l.6-3.6L13 4l3 3-8.4 8.4Z"/><path d="M11.5 5.5l3 3"/>',
 'revoir': '<path d="M15.6 7.5A6 6 0 1 0 16 11"/><path d="M16 3.5V7.5H12"/>',
 'coche': '<path d="M4 10.5l4 4 8-8.5"/>',
 'image': '<rect x="3" y="4" width="14" height="12" rx="1.5"/><circle cx="7.5" cy="8.5" r="1.3"/><path d="M3.5 14.5 8 10.5l3 3 2-2 3.5 3"/>',
 'lien': '<path d="M8.5 11.5l3-3"/><path d="M9 6l1.5-1.5a3 3 0 0 1 4.2 4.2L13 10.5"/><path d="M11 14l-1.5 1.5a3 3 0 0 1-4.2-4.2L7 9.5"/>',
 'oeil': '<path d="M2 10s3-5.5 8-5.5S18 10 18 10s-3 5.5-8 5.5S2 10 2 10Z"/><circle cx="10" cy="10" r="2.3"/>',
 'oeil-barre': '<path d="M2 10s3-5.5 8-5.5S18 10 18 10s-3 5.5-8 5.5S2 10 2 10Z"/><path d="M3.5 3.5l13 13"/>',
 'plus': '<path d="M10 4.5v11M4.5 10h11"/>',
 'poubelle': '<path d="M4 6h12M8 6V4h4v2M5.5 6l1 10.5h7l1-10.5"/>',
 'exporter': '<path d="M10 3.5v9M6 8.5l4 4 4-4M4 16.5h12"/>',
 'importer': '<path d="M10 12.5v-9M6 7.5l4-4 4 4M4 16.5h12"/>',
 'actualiser': '<path d="M16 10a6 6 0 1 1-1.8-4.3"/><path d="M16 3.5V7h-3.5"/>',
 'defaut': '<path d="M4 10a6 6 0 1 0 1.8-4.3"/><path d="M4 3.5V7h3.5"/>',
 'zoom-moins': '<circle cx="8.5" cy="8.5" r="5.5"/><path d="M12.6 12.6 17 17M6 8.5h5"/>',
 'zoom-plus': '<circle cx="8.5" cy="8.5" r="5.5"/><path d="M12.6 12.6 17 17M6 8.5h5M8.5 6v5"/>',
 'calendrier': '<rect x="3.5" y="4.5" width="13" height="12" rx="1.5"/><path d="M3.5 8.5h13M7 2.5v3M13 2.5v3"/><circle cx="10" cy="12.5" r="1"/>',
 'couches': '<path d="M10 2.5 18 6.5 10 10.5 2 6.5Z"/><path d="M2 10.2 10 14.2 18 10.2"/><path d="M2 13.8 10 17.8 18 13.8"/>',
 'jouer': '<path d="M6.5 4.5 15.5 10l-9 5.5Z"/>',
 'cartes': '<rect x="3" y="6.5" width="11" height="9" rx="1.5"/><path d="M6.5 3.5H17v8.5"/>',
 'retour': '<path d="M12.5 4.5 7 10l5.5 5.5"/>',
 'suite': '<path d="M7.5 4.5 13 10l-5.5 5.5"/>',
 'repere': '<path d="M10 17.5s5-4.6 5-8.8a5 5 0 0 0-10 0c0 4.2 5 8.8 5 8.8Z"/><circle cx="10" cy="8.7" r="1.7"/>',
 'stop': '<rect x="5.5" y="5.5" width="9" height="9" rx="1"/>',
 'chapeau': '<path d="M10 4 18.5 8 10 12 1.5 8Z"/><path d="M5 9.8v3.7c0 1.3 2.2 2.5 5 2.5s5-1.2 5-2.5V9.8"/><path d="M18.5 8v4.5"/>',
 'curseurs': '<path d="M3.5 6.5h13M3.5 13.5h13"/><circle cx="7.5" cy="6.5" r="2"/><circle cx="12.5" cy="13.5" r="2"/>',
 'horloge': '<circle cx="10" cy="10" r="7"/><path d="M10 6v4l2.8 1.8"/>',
 'personnes': '<circle cx="7.5" cy="7" r="2.6"/><path d="M2.5 16.5c.4-3 2.4-4.7 5-4.7s4.6 1.7 5 4.7"/><path d="M12.5 4.6a2.6 2.6 0 0 1 0 5M14 11.9c1.9.4 3.2 2 3.5 4.6"/>',
 'personne': '<circle cx="10" cy="6.5" r="3"/><path d="M4 17c.5-3.4 2.9-5.5 6-5.5s5.5 2.1 6 5.5"/>',
 'deplacer': '<path d="M10 2.5v15M2.5 10h15M7.5 5 10 2.5 12.5 5M7.5 15l2.5 2.5 2.5-2.5M5 7.5 2.5 10 5 12.5M15 7.5l2.5 2.5-2.5 2.5"/>',
 'info': '<circle cx="10" cy="10" r="7"/><path d="M10 9v4.5"/><circle cx="10" cy="6.3" r=".4"/>',
 'etiquette': '<path d="M3 3.5h6.5l7.5 7.5-6 6L3.5 9.5Z"/><circle cx="7" cy="7" r="1"/>',
 'loupe': '<circle cx="8.5" cy="8.5" r="5.5"/><path d="M12.6 12.6 17.5 17.5"/>',
 'fermer': '<path d="M5 5l10 10M15 5 5 15"/>',
}
def url(body):
    svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="none" stroke="black" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + body + '</svg>'
    return 'url("data:image/svg+xml,' + urllib.parse.quote(svg, safe=' =:/"-.,') .replace('"', "'") + '")'
# boutons par identifiant ou sélecteur -> icône
B = {
 '#voir-epoque':'cible', '#modifier':'crayon', '#fa-revoir':'revoir', '#fa-connais':'coche', 'label.bascule:has(#fa-image)':'image',
 '#fa-lier':'plus', '#l-retour':'retour', '#tout':'oeil', '#rien':'oeil-barre', '#f-ok':'coche', '#f-suppr':'poubelle',
 '#r-familles':'couches', '#r-moins':'zoom-moins', '#r-plus':'zoom-plus', '#r-ajd':'calendrier', '#r-export':'exporter',
 'label.bouton:has(#r-import)':'importer', '#r-ex':'poubelle', '#r-remettre':'actualiser', '#r-defaut':'defaut', '#r-maj':'actualiser',
 '#a-reviser':'cartes', '#a-jeu':'jouer', '#r-voir':'oeil', '#r-oui':'coche', '#r-non':'revoir', '#r-fin':'coche',
 '#q-ici':'repere', '#q-stop':'stop', '#q-suite':'suite', '#q-revoir':'revoir', '#q-encore':'revoir',
}
out = ['/* Petites icônes : boutons, titres des fenêtres et des rubriques (généré par outils/icones.py) */']
out.append(':root {\n' + '\n'.join('  --i-%s: %s;' % (k, url(v)) for k, v in I.items()) + '\n}')
sel = ', '.join(s + '::before' for s in B) + ', [data-i]::before'
out.append(sel + ' {\n  content: ""; display: inline-block; flex: none; width: 1.15em; height: 1.15em; margin-right: .4em; vertical-align: -.2em;\n  background: currentColor; -webkit-mask: var(--ico) center / contain no-repeat; mask: var(--ico) center / contain no-repeat;\n}')
out.append(', '.join(s for s in B if not s.startswith('label')) + ' { display: inline-flex; align-items: center; }')
for s, k in B.items(): out.append('%s { --ico: var(--i-%s); }' % (s, k))
for k in I: out.append('[data-i="%s"] { --ico: var(--i-%s); }' % (k, k))
out.append('.titre-feuille[data-i]::before { width: 1em; height: 1em; vertical-align: -.12em; opacity: .85; }')
out.append('.petit-titre[data-i]::before { width: 1.2em; height: 1.2em; margin-right: .35em; vertical-align: -.25em; }')
out.append('/* Loupe dans le champ de recherche */\n#recherche::before { content: ""; position: absolute; left: 10px; top: 50%; width: 14px; height: 14px; transform: translateY(-50%); background: var(--gris); -webkit-mask: var(--i-loupe) center / contain no-repeat; mask: var(--i-loupe) center / contain no-repeat; pointer-events: none; }\n#champ-recherche { padding-left: 30px; }')
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
