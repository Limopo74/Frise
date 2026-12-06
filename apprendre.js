'use strict';
/* Apprendre : révision espacée, « À revoir », « Je connais », jeu « Place-la sur la frise »,
   « Au même moment », liens entre fiches, image d'une fiche, pictogrammes des rubriques.
   Les états d'apprentissage et les liens sont rangés à part des fiches :
   ils survivent aux mises à jour du catalogue. */

const JOUR = 86400000;
const INTERVALLES = [1, 3, 7, 21, 60]; // jours entre deux révisions réussies
if (!donnees.appr || typeof donnees.appr !== 'object') donnees.appr = {};
if (!Array.isArray(donnees.liens)) donnees.liens = [];

const etatAppr = (id) => donnees.appr[id] || {};
function majAppr(id, champs) {
  donnees.appr[id] = Object.assign({}, donnees.appr[id], champs);
  const e = donnees.appr[id];
  if (!e.r && !e.k) delete donnees.appr[id];
  sauvegarder();
  majPastille();
}
function aReviser() {
  const maintenant = Date.now();
  return donnees.fiches.filter((f) => { const e = etatAppr(f.id); return e.r && (e.p || 0) <= maintenant; });
}
function attenuation(f) {
  const connue = reglages.sansAttenuer || !etatAppr(f.id).k ? 1 : 0.45;
  // Une fiche choisie qui a des liens : ses fiches liées restent nettes, les autres s'effacent.
  // Le ruban garde sa propre règle (ce qui traverse l'époque de la fiche choisie).
  const lies = liesAuChoix();
  if (!lies.size || f.id === vue.choix || lies.has(f.id) || dansRuban(f)) return connue;
  return connue * 0.4;
}

// Petit point sur l'icône quand des révisions attendent
function majPastille() {
  const bt = document.getElementById('bt-apprendre');
  if (bt) bt.classList.toggle('pastille-on', aReviser().length > 0);
}

/* ---------- Pictogrammes des rubriques ---------- */

// Un pictogramme par rubrique, cherché dans son nom (les rubriques que vous créez en profitent aussi)
const PICTOS = [
  // Techniques
  [/voiture|automobile/i, 'M2.5 11.5V9l1.6-3.2h7.8L13.5 9v2.5M2.5 11.5h11M4.5 13a1 1 0 1 0 0-.01M11.5 13a1 1 0 1 0 0-.01'],
  [/avion|aviation/i, 'M8 1.5c.7 0 1.1.8 1.1 1.8v3.4l4.4 2.5v1.4L9.1 9.3v3l1.5 1.1v1.1L8 13.8l-2.6.7v-1.1l1.5-1.1v-3L2.5 10.6V9.2l4.4-2.5V3.3c0-1 .4-1.8 1.1-1.8Z'],
  [/pirate|corsaire|flibust/i, 'M8 2a5 4.5 0 0 0-3 8.2V12h6v-1.8A5 4.5 0 0 0 8 2ZM6 6.5v1M10 6.5v1M6.5 12v2.5M9.5 12v2.5'],
  [/bateau|croisi|navire|marine/i, 'M2 11h12l-1.8 3H3.8ZM3.5 11V8h9v3M5.5 8V5.5h5V8M8 5.5V2.5'],
  [/chemin de fer|train|\brail/i, 'M4 2h8a1.5 1.5 0 0 1 1.5 1.5V11h-11V3.5A1.5 1.5 0 0 1 4 2ZM2.5 7h11M5 9v.01M11 9v.01M4.5 11 3 14M11.5 11l1.5 3'],
  [/télécom|radio|téléphon/i, 'M8 7.5v7M5 14.5h6M5.2 4.2a4 4 0 0 0 0 5.6M10.8 4.2a4 4 0 0 1 0 5.6M3.1 2.1a7 7 0 0 0 0 9.8M12.9 2.1a7 7 0 0 1 0 9.8'],
  [/énergie|électric/i, 'M9 1.5 3.5 9h4L7 14.5 12.5 7h-4Z'],
  [/agricult|cuisine|aliment/i, 'M8 14.5V5M8 5C6.5 4.5 6 3 6.5 1.5 8 2 8.5 3.5 8 5ZM8 8C6 8 5 6.5 5 5c1.5 0 3 1 3 3ZM8 8c2 0 3-1.5 3-3-1.5 0-3 1-3 3ZM8 11c-2 0-3-1.5-3-3 1.5 0 3 1 3 3ZM8 11c2 0 3-1.5 3-3-1.5 0-3 1-3 3Z'],
  [/exposition/i, 'M7.4 1.5 6 9l-2.5 5.5M8.6 1.5 10 9l2.5 5.5M5.5 9h5M6.6 5.5h2.8M6.5 14.5a1.5 1.5 0 0 1 3 0'],
  [/entreprise|industri|commerce/i, 'M2 5h12v8.5H2ZM6 5V3h4v2M2 9h12'],
  [/ingénieur/i, 'M8 3.5a4.5 4.5 0 1 1 0 9a4.5 4.5 0 1 1 0-9ZM8 6.5a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0-3ZM8 1v2.5M8 12.5V15M1 8h2.5M12.5 8H15M3 3l1.8 1.8M11.2 11.2 13 13M13 3l-1.8 1.8M4.8 11.2 3 13'],
  [/invent/i, 'M6 12.5h4M6.5 14.5h3M6 12.5c0-2-2.5-3-2.5-6a4.5 4.5 0 0 1 9 0c0 3-2.5 4-2.5 6'],
  [/métal|métaux|matériau/i, 'M1.5 12.5 3.5 8h9l2 4.5ZM4.8 8l1.4-3.5h3.6L11.2 8'],
  [/montre|horlog|mesure du temps|calendrier/i, 'M8 4.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7ZM6 5V1.5h4V5M6 11v3.5h4V11M8 6.5V8l1 .8'],
  // Vie quotidienne
  [/animaux|animal/i, 'M4 6.5v.01M6.5 4v.01M9.5 4v.01M12 6.5v.01M8 8c-2.5 0-4 3-4 4.5S6 14 8 13s4 1 4-.5S10.5 8 8 8Z'],
  [/logement|habitat/i, 'M2 7.5 8 2.5l6 5M3.5 6.5v8h9v-8M6.5 14.5v-4h3v4'],
  [/fête|tradition/i, 'M3 14.5 6.5 4l5.5 5.5L3 14.5ZM9 2.5v1.5M12.5 3.5l-1 1M13.5 6.5H12M10.5 1.5l.5.5'],
  [/école|enfance|scolaire/i, 'M2.5 3.5h4.5a1 1 0 0 1 1 1v9a1 1 0 0 0-1-1H2.5ZM13.5 3.5H9a1 1 0 0 0-1 1v9a1 1 0 0 1 1-1h4.5Z'],
  [/^travail/i, 'M2 5.5h12v8H2ZM5.5 5.5V3.5h5v2M2 9h12'],
  [/jouet/i, 'M2.5 2.5h11v11h-11ZM5.5 5.5v.01M10.5 5.5v.01M8 8v.01M5.5 10.5v.01M10.5 10.5v.01'],
  [/hygiène|propreté/i, 'M8 1.5S3.5 7 3.5 10a4.5 4.5 0 0 0 9 0C12.5 7 8 1.5 8 1.5Z'],
  // Sciences
  [/spatial|espace|astronaut/i, 'M8 1.5c2 1.5 3 4 3 7v3H5v-3c0-3 1-5.5 3-7ZM5 9.5l-2 2.5v1.5h2M11 9.5l2 2.5v1.5h-2M8 5.5v.01M7 13.5v1.5M9 13.5v1.5'],
  [/astronom/i, 'M8 4a4 4 0 1 1 0 8a4 4 0 1 1 0-8ZM3.6 9.6c-2.4 1.9-2 3.2.6 2.8 2-.3 5.2-1.7 7.9-3.9 2.6-2.2 2.8-3.7.3-3.5'],
  [/biolog|vivant/i, 'M5 1.5c0 4 6 4 6 6.5s-6 2.5-6 6.5M11 1.5c0 4-6 4-6 6.5s6 2.5 6 6.5M6 4h4M6 12h4'],
  [/chimi/i, 'M6 1.5h4M6.5 1.5v5l-4 7a.7.7 0 0 0 .6 1h9.8a.7.7 0 0 0 .6-1l-4-7v-5M4.5 10h7'],
  [/épidémi|pandémi|maladie/i, 'M8 4.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7ZM8 4.5V2.2M8 11.5v2.3M4.5 8H2.2M11.5 8h2.3M6.8 2h2.4M6.8 14h2.4M2 6.8v2.4M14 6.8v2.4M7 7v.01M9 9.2v.01'],
  [/médecin|santé/i, 'M6 2h4v4h4v4h-4v4H6v-4H2V6h4Z'],
  [/informati|ordinateur|numérique/i, 'M2 3h12v8H2ZM6 14h4M8 11v3'],
  [/mathémati/i, 'M12 3H4l4.5 5L4 13h8'],
  [/physi/i, 'M8 7.5v1M2.4 4.8c.9-1.5 4-.9 7 1.4s4.5 5.3 3.7 6.8-4 .9-7-1.4-4.6-5.3-3.7-6.8ZM13.6 4.8c-.9-1.5-4-.9-7 1.4S2.1 11.5 2.9 13s4 .9 7-1.4 4.6-5.3 3.7-6.8Z'],
  [/savant|scientifi/i, 'M7 2.5a4.5 4.5 0 1 1 0 9a4.5 4.5 0 1 1 0-9ZM10.2 10.2 14 14'],
  [/catastroph/i, 'M1.5 14.5 5.5 7h5l4 7.5ZM5.5 7 7 8.5l1-1 1 1L10.5 7M7 4.5c-.5-1.5.5-2.5 1.5-2s2-.5 2.5-1'],
  [/sciences de la terre|géolog/i, 'M1.5 13.5 6 5l3 5 2-3 3.5 6.5ZM1.5 13.5h13'],
  // Conflits
  [/assassinat|attentat/i, 'M8 2.5a5.5 5.5 0 1 1 0 11a5.5 5.5 0 1 1 0-11ZM8 6a2 2 0 1 1 0 4a2 2 0 1 1 0-4ZM8 1v3M8 12v3M1 8h3M12 8h3'],
  [/résistan/i, 'M8 1.5v13M5.5 4.5h5M4.5 7.5h7'],
  [/guerre|bataille|militaire|armée/i, 'M3 3l10 10M13 3 3 13M2.5 10.5l3 3M13.5 10.5l-3 3'],
  [/secte|sectaire/i, 'M8 2 14.5 13.5h-13ZM5.5 10s1-1.8 2.5-1.8 2.5 1.8 2.5 1.8-1 1.8-2.5 1.8S5.5 10 5.5 10Z'],
  [/procès|justice|tribunal/i, 'M8 2v12.5M5 14.5h6M3 4.5h10M3 4.5 1.5 9h3ZM13 4.5 11.5 9h3ZM1.5 9a1.5 1.5 0 0 0 3 0M11.5 9a1.5 1.5 0 0 0 3 0'],
  // Pouvoir
  [/économi|finance|banque|bourse/i, 'M2 2.5v12h12M4 6l3 3 2-2 4.5 4.5M13.5 8.5v3h-3'],
  [/crise/i, 'M8 2 14.5 13.5h-13ZM8 6.5V10M8 12v.01'],
  [/droit|libert/i, 'M6.5 6.5h3l-.5 8h-2ZM8 6.5C6.5 5 7 3 8 1.5c1 1.5 1.5 3.5 0 5'],
  [/traité|accord|constitution/i, 'M4 2.5h6l2.5 2.5v9H4ZM6 6.5h4.5M6 9h4.5M6 11.5h2.5'],
  [/discours/i, 'M3.5 6h9L11 9H5ZM8 9v5.5M5.5 14.5h5M8 6V3.5M6.5 2h3'],
  [/révolution|indépendance/i, 'M3.5 14.5V2M3.5 2.5h9l-2 3 2 3h-9'],
  [/rois?\b|reine|empereur|empire|dynast|pharaon/i, 'M2.5 12.5h11M2.5 12.5 2 5l3.5 3L8 3.5 10.5 8 14 5l-.5 7.5'],
  [/président|ministre|politique|élection/i, 'M3 7.5h10v7H3ZM6 7.5V3h4v4.5M5 10.5h6'],
  // Repères
  [/france/i, 'M8 1.5l5.6 3.2v6.6L8 14.5l-5.6-3.2V4.7Z'],
  [/ville/i, 'M1.5 14.5h13M2.5 14.5V8h3v6.5M5.5 14.5V4h4v10.5M9.5 14.5V7h4v7.5'],
  [/femme/i, 'M8 2a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7ZM8 9v5.5M5.5 12h5'],
  [/arts du monde|artisanat|archéolog/i, 'M6 1.5h4M6.5 1.5v2C4 5 3.5 8 5 11l1 3.5h4l1-3.5c1.5-3 1-6-1.5-7.5v-2'],
  [/cathédrale|religi|église|temple/i, 'M8 1.5v3M6.5 3h3M4 14.5V8l4-3.5L12 8v6.5M2 14.5h12M7 14.5v-3a1 1 0 0 1 2 0v3'],
  [/afrique|asie|amérique|océanie|orient|europe|monde|région|pays/i, 'M8 1.5a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0-13ZM1.5 8h13M8 1.5c-2 2-2.8 4-2.8 6.5S6 12.5 8 14.5M8 1.5c2 2 2.8 4 2.8 6.5S10 12.5 8 14.5'],
  // Explorations
  [/aventur|alpinis/i, 'M1.5 13.5 6 6l2.5 4 2-3 4 6.5ZM6 6V2.5h2.5L7.8 3.3 8.5 4H6'],
  [/explor|navigat|découvr/i, 'M8 1.5a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0-13ZM10.5 5.5 9 9l-3.5 1.5L7 7Z'],
  // Sport
  [/jeux olympiques|olympisme/i, 'M4 4.2a1.8 1.8 0 1 1 0 3.6a1.8 1.8 0 1 1 0-3.6ZM8 4.2a1.8 1.8 0 1 1 0 3.6a1.8 1.8 0 1 1 0-3.6ZM12 4.2a1.8 1.8 0 1 1 0 3.6a1.8 1.8 0 1 1 0-3.6ZM6 6.7a1.8 1.8 0 1 1 0 3.6a1.8 1.8 0 1 1 0-3.6ZM10 6.7a1.8 1.8 0 1 1 0 3.6a1.8 1.8 0 1 1 0-3.6Z'],
  [/olympie|antiquité/i, 'M8 14c-4 0-6-4-5.5-8M8 14c4 0 6-4 5.5-8M3 8.5l1.5-.5M3.6 11l1.5-.8M13 8.5l-1.5-.5M12.4 11l-1.5-.8M2.5 6 3.5 5M13.5 6l-1-1'],
  [/football|soccer/i, 'M8 1.5a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0-13ZM8 5.5l2.4 1.7-.9 2.8h-3l-.9-2.8ZM8 5.5v-4M10.4 7.2l3.7-1.3M9.5 10l2.2 3.3M6.5 10l-2.2 3.3M5.6 7.2 1.9 5.9'],
  [/basket|handball|volley/i, 'M8 1.5a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0-13ZM1.5 8h13M8 1.5v13M3.4 3.4c2 2 2 7.2 0 9.2M12.6 3.4c-2 2-2 7.2 0 9.2'],
  [/rugby/i, 'M2.5 13.5C1.5 9 7 2.5 13.5 2.5c1 4.5-4.5 11-11 11ZM6 10l4-4M7 8l1 1M8.5 6.5l1 1'],
  [/tennis|badminton/i, 'M10 2a4 4 0 1 1 0 8a4 4 0 1 1 0-8ZM7.2 8.8 2 14M8 2.6v6.8M12 2.6v6.8M6.6 4.5h6.8M6.6 7.5h6.8'],
  [/cyclis|vélo/i, 'M4 8.5a3 3 0 1 1 0 6a3 3 0 1 1 0-6ZM12 8.5a3 3 0 1 1 0 6a3 3 0 1 1 0-6ZM4 11.5 6.5 6h5l.5 5.5M8 11.5 6.5 6M11.5 6 11 4H9.5M5.5 4.5h2'],
  [/mécanique|formule 1|rallye/i, 'M3.5 14.5V2M3.5 2.5h10v7h-10M3.5 6h10M7 2.5v7M10.5 2.5v7'],
  [/stade|arène/i, 'M8 4c3.6 0 6.5 1.8 6.5 4S11.6 12 8 12 1.5 10.2 1.5 8 4.4 4 8 4ZM8 6.5c1.9 0 3.5.7 3.5 1.5S9.9 9.5 8 9.5 4.5 8.8 4.5 8 6.1 6.5 8 6.5Z'],
  [/sporti|athlèt|champion/i, 'M5 1.5l3 5 3-5M8 7.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7Z'],
  // Arts
  [/architect|monument|chantier|bâtiment|château|palais/i, 'M2 14.5h12M3 14.5V7h10v7.5M5.5 14.5V9.5M8 14.5V9.5M10.5 14.5V9.5M2.5 7 8 3l5.5 4'],
  [/bandes? dessinée|manga|comics/i, 'M2 3h12v8H7l-3 3v-3H2Z'],
  [/dessins? animé|animation/i, 'M8 1.5a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0-13ZM5.5 6v1.5M10.5 6v1.5M5 10c1.5 2 4.5 2 6 0'],
  [/dessin|illustrat|graveur/i, 'M11 2l3 3-8.5 8.5L2 14l.5-3.5ZM9.5 3.5l3 3'],
  [/peint|tableau/i, 'M10.5 2.5 13.5 5.5 7 12H4v-3ZM9 4l3 3M4 12l-1.5 2'],
  [/musée|galerie/i, 'M2 3h12v10H2ZM4 11l3-3.5 2 2L10.5 8 12 11M10.5 5.5v.01'],
  [/stylist|couturi/i, 'M5 4a2 2 0 1 1-4 0a2 2 0 1 1 4 0ZM5 12a2 2 0 1 1-4 0a2 2 0 1 1 4 0ZM4.6 5.4 14 12M4.6 10.6 14 4'],
  [/\bmode\b|vêtement|costume/i, 'M8 4.5A1.5 1.5 0 1 1 9.5 6C8.7 6 8 6.5 8 7.5L1.8 12a.8.8 0 0 0 .5 1.5h11.4a.8.8 0 0 0 .5-1.5L8 7.5'],
  [/danse|chorégr|ballet|opéra/i, 'M9 2.5v.01M9 5 7.5 9.5l2 5M7.5 9.5 4 12M9 5l4-2.5M9 5 5 4'],
  [/meuble|mobilier|chaise/i, 'M4.5 1.5v13M4.5 8.5h7.5v6M4.5 11h7.5'],
  [/design|objet/i, 'M5 2.5h6l2 5H3ZM8 7.5v6M5 14.5h6'],
  [/photo/i, 'M2 5h3l1.5-2h3L11 5h3v8.5H2ZM8 6.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0-5Z'],
  [/sculpt|statue/i, 'M8 2a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0-5ZM4 12c0-2.5 2-4 4-4s4 1.5 4 4ZM5 12v2.5h6V12'],
  // Lettres et musique
  [/chanson|chant/i, 'M8 2a2.5 2.5 0 0 1 2.5 2.5v3a2.5 2.5 0 0 1-5 0v-3A2.5 2.5 0 0 1 8 2ZM4 7.5a4 4 0 0 0 8 0M8 11.5v3'],
  [/musici|musique|musica|compos|groupe|orchestr/i, 'M6 12.5V3.5l7-1.5v9M6 12.5a1.8 1.8 0 1 1-1.8-1.8A1.8 1.8 0 0 1 6 12.5ZM13 11a1.8 1.8 0 1 1-1.8-1.8A1.8 1.8 0 0 1 13 11Z'],
  [/james bond|espion/i, 'M2 5v6l5-2V7ZM14 5v6L9 9V7ZM7 7h2v2H7Z'],
  [/film|cinéma/i, 'M2 6.5h12v8H2ZM2 6.5l11.6-3L13.2 2 1.6 5ZM5.6 5.6 5 3.5M9.4 4.6 8.8 2.6'],
  [/série|télévis/i, 'M2 4.5h12v8.5H2ZM5.5 1.5 8 4.5l2.5-3'],
  [/journa|presse|magazine/i, 'M2 3h10v10.5H3.5A1.5 1.5 0 0 1 2 12ZM12 6h2v6a1.5 1.5 0 0 1-3 0M4 5.5h6M4 8h6M4 10.5h4'],
  [/théâtre|pièce|comédie/i, 'M3 3c3-1 7-1 10 0 0 6-2 10.5-5 10.5S3 9 3 3ZM5.5 6.5 7 7M10.5 6.5 9 7M6 10c1 .8 3 .8 4 0'],
  [/philosoph|pensée/i, 'M3 7a5 3.8 0 1 1 10 0a5 3.8 0 0 1-10 0ZM5 12.5a1 1 0 1 1 0 .01M3 14.5v.01'],
  [/écrivain|poète|poésie|auteur/i, 'M13.5 2.5C8 3 4.5 7 3.5 13.5M13.5 2.5c.5 4-2.5 7.5-7 8.5M2.5 14.5l1-1'],
  [/livre|littérat|roman|mythe|épopée|conte|légende/i, 'M8 4v10M8 4C6.5 3 4.5 2.8 2 3v10c2.5-.2 4.5 0 6 1M8 4c1.5-1 3.5-1.2 6-1v10c-2.5-.2-4.5 0-6 1'],
];
const cachePictos = new Map();
function pictoDe(f) {
  if (reglages.sansPictos || !f.r || typeof Path2D === 'undefined') return null;
  if (!cachePictos.has(f.r)) {
    const p = PICTOS.find(([re]) => re.test(f.r));
    cachePictos.set(f.r, p ? new Path2D(p[1]) : null);
  }
  return cachePictos.get(f.r);
}
function dessinerPicto(f, x, base, couleur) {
  const p = pictoDe(f);
  if (!p) return;
  ctx.save();
  ctx.translate(x, base - 11);
  ctx.scale(0.75, 0.75);
  ctx.strokeStyle = couleur; ctx.lineWidth = 1.7; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.stroke(p);
  ctx.restore();
}

/* ---------- Liens entre fiches ---------- */

const TYPES_LIENS = {
  cree: ['auteur de', 'par'],
  courant: ['figure de', 'avec'],
  episode: ['épisode de', 'comprend'],
  fin: ['met fin à', 'se termine par'],
  debut: ['déclenche', 'déclenchée par'],
  conserve: ['conservé dans', 'conserve'],
  bati: ['a fait bâtir', 'bâti sur ordre de'],
  influence: ['a influencé', 'influencé par'],
  maitre: ['maître de', 'élève de'],
  rival: ['rival de', 'rival de'],
  lie: ['lié à', 'lié à'],
};
// Liens du catalogue (liens.js, vérifiés un par un) : affichés comme les vôtres, mais on ne peut pas les retirer
// Type : « auteur de », « figure de » (un courant), « épisode de », « met fin à », « déclenche » (une guerre) ou « lié à » quand il n'est pas précisé
const LIENS_CAT = new Map();
for (const [a, b, t] of (typeof LIENS_CATALOGUE !== 'undefined' ? LIENS_CATALOGUE : [])) {
  const l = { a: 'c' + a, b: 'c' + b, t: t || 'lie', cat: true };
  for (const id of [l.a, l.b]) {
    if (!LIENS_CAT.has(id)) LIENS_CAT.set(id, []);
    LIENS_CAT.get(id).push(l);
  }
}
function liensDe(id) {
  const vos = donnees.liens.filter((l) => l.a === id || l.b === id);
  const deja = (l) => vos.some((v) => (v.a === l.a && v.b === l.b) || (v.a === l.b && v.b === l.a));
  return vos.concat((LIENS_CAT.get(id) || []).filter((l) => !deja(l)));
}
// Fiches liées à la fiche choisie, recalculées seulement quand le choix ou vos liens changent
const AUCUN_LIE = new Set();
let liesCache = { cle: '', lies: AUCUN_LIE };
function liesAuChoix() {
  // Le reste ne s'efface que pendant qu'on lit la fiche ou en mode Liens, jamais après
  if (!vue.choix || vue.couloir || (feuilleType !== 'fiche' && !modeLiens)) return AUCUN_LIE;
  const dernier = donnees.liens[donnees.liens.length - 1];
  const cle = vue.choix + '|' + donnees.liens.length + '|' + (dernier ? dernier.a + dernier.b : '');
  if (liesCache.cle !== cle) {
    liesCache = { cle, lies: new Set(liensDe(vue.choix).map((l) => (l.a === vue.choix ? l.b : l.a))) };
  }
  return liesCache.lies;
}

// Courants de la fiche choisie (elle-même, ou ceux dont elle est une figure) en bandes pâles derrière la frise
function courantsDuChoix() {
  if (!vue.choix || vue.couloir) return [];
  const f = donnees.fiches.find((x) => x.id === vue.choix);
  if (!f) return [];
  const ids = /^Courants? /.test(f.r || '') ? [f.id] : [];
  for (const l of liensDe(f.id)) if (l.t === 'courant' && l.a === f.id) ids.push(l.b);
  return ids.map((id) => donnees.fiches.find((x) => x.id === id)).filter((c) => c && c.b != null && c.b > c.a).slice(0, 3);
}
function dessinerCourants(vertical, debut, fin) {
  const courants = courantsDuChoix();
  if (!courants.length) return;
  const longueur = vertical ? H : W;
  const pol = police(700, 10.5);
  ctx.save();
  ctx.font = pol; ctx.textBaseline = 'alphabetic';
  courants.forEach((c, k) => {
    const p0 = Math.max(-2, X(c.a)), p1 = Math.min(longueur + 2, X(c.b));
    if (p1 <= 0 || p0 >= longueur) return;
    const coul = FAM[c.f].couleur;
    ctx.fillStyle = coul; ctx.globalAlpha = 0.07;
    if (vertical) ctx.fillRect(debut, p0, fin - debut, p1 - p0); else ctx.fillRect(p0, debut, p1 - p0, fin - debut);
    ctx.globalAlpha = 0.45;
    if (vertical) { ctx.fillRect(debut, Math.round(p0), fin - debut, 1); ctx.fillRect(debut, Math.round(p1), fin - debut, 1); }
    else { ctx.fillRect(Math.round(p0), debut, 1, fin - debut); ctx.fillRect(Math.round(p1), debut, 1, fin - debut); }
    // Le nom du courant, au début de la partie visible de sa bande
    const nom = couper(c.n, pol, Math.max(0, p1 - Math.max(p0, 0) - 12));
    if (nom.length < 3) return;
    const w = largeurTexte(nom, pol);
    ctx.globalAlpha = 1;
    let x, y;
    if (vertical) { y = Math.max(p0, 0) + 16 + k * 18; x = fin - w - 10; }
    else { x = Math.max(p0, 0) + 6; y = debut + 14 + k * 18; }
    ctx.fillStyle = couleurs.fond; ctx.fillRect(x - 4, y - 12, w + 8, 16);
    ctx.fillStyle = coul; ctx.fillText(nom, x, y);
  });
  ctx.restore();
}

// Quand une fiche est choisie, un fil la relie aux fiches liées visibles
// Ordre des liens d'une fiche : les plus importants d'abord ; à égalité, les événements avant les personnes, puis l'ordre du temps
function liensOrdonnes(id) {
  return liensDe(id).map((l) => ({ l, autre: donnees.fiches.find((x) => x.id === (l.a === id ? l.b : l.a)) }))
    .filter((o) => o.autre)
    .sort((p, q) => q.autre.i - p.autre.i || (p.autre.p ? 1 : 0) - (q.autre.p ? 1 : 0) || p.autre.a - q.autre.a);
}
const MAX_FILS = 8, MAX_FILS_MODE = 24;
function dessinerLiens(haut, bas) {
  if (!vue.choix || (feuilleType !== 'fiche' && !modeLiens)) return;
  const liens = liensDe(vue.choix);
  if (!liens.length) return;
  const zone = (id) => zonesTouche.find((z) => z.id === id);
  const enMode = !!modeLiens && modeLiens.id === vue.choix;
  const H0 = haut != null ? haut : 0, B0 = Math.min(bas != null ? bas : H, basBarreLiens());
  // Les traits fins du ruban sont bas : on vise leur milieu, pas celui d'un nom
  const cx = (z) => z.x + Math.min(z.w, 60) / 2, cy = (z) => z.y + Math.min(z.h, 26) / 2;
  // Un fil ne va que vers un nom visible : les fiches sorties de l'écran ou cachées sous le ruban sont ignorées
  const visible = (z) => {
    const y = cy(z), x = cx(z);
    if (x < 0 || x > W || y < H0 || y > B0) return false;
    return z.ruban || !zoneVies || y < zoneVies.haut;
  };
  const depart = zone(vue.choix);
  ctx.save();
  ctx.beginPath(); ctx.rect(0, H0, W, B0 - H0); ctx.clip();
  if (enMode) dessinerHorsCadre(H0, B0);
  if (!depart) { ctx.restore(); return; }
  // En mode Liens, une longue période commencée hors de l'écran garde son point de départ au bord
  // En mode Liens, les fils partent et arrivent juste devant les noms, pour ne pas barrer le texte ;
  // une longue période commencée hors de l'écran garde son point de départ au bord
  let x0 = enMode ? depart.x - 4 : cx(depart), y0 = cy(depart);
  if (enMode && depart.x + depart.w > 12 && depart.x < W - 12) x0 = Math.min(Math.max(x0, 10), W - 14);
  if (enMode ? (x0 < 0 || x0 > W || y0 < H0 || y0 > B0) : !visible(depart)) { ctx.restore(); return; }
  const choisie = donnees.fiches.find((f) => f.id === vue.choix);
  const actuel = enMode && modeLiens.i >= 0 ? modeLiens.ordre[modeLiens.i] : null;
  const fils = [];
  for (const { l, autre: fa } of liensOrdonnes(vue.choix)) {
    if (fils.length >= (enMode ? MAX_FILS_MODE : MAX_FILS)) break;
    const autre = zone(fa.id);
    if (!autre || !visible(autre)) continue;
    const x1 = enMode ? autre.x - 4 : cx(autre), y1 = cy(autre);
    // Mode Liens : des arcs qui s'ouvrent vers la gauche, de plus en plus larges avec l'écart
    const q = enMode ? { qx: Math.max(0, Math.min(x0, x1) - 18 - Math.abs(y1 - y0) * 0.18), qy: (y0 + y1) / 2 }
      : { qx: (x0 + x1) / 2 + (y1 - y0) * 0.25, qy: (y0 + y1) / 2 - (x1 - x0) * 0.25 };
    fils.push({ l, id: fa.id, x1, y1, qx: q.qx, qy: q.qy });
  }
  if (!enMode) {
    // Hors du mode Liens : un fil discret, en pointillé
    ctx.strokeStyle = couleurs.encre; ctx.globalAlpha = 0.6; ctx.lineWidth = 1.5; ctx.setLineDash([5, 4]);
    for (const o of fils) { ctx.beginPath(); ctx.moveTo(x0, y0); ctx.quadraticCurveTo(o.qx, o.qy, o.x1, o.y1); ctx.stroke(); }
    ctx.restore();
    return;
  }
  // Mode Liens : fils pleins, couleur de la famille ; pendant le parcours, le lien en cours ressort
  ctx.strokeStyle = FAM[choisie.f].couleur; ctx.lineCap = 'round';
  for (const o of fils) {
    const lui = o.id === actuel;
    ctx.globalAlpha = actuel ? (lui ? 1 : 0.18) : 0.75;
    ctx.lineWidth = lui ? 3 : 1.8;
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.quadraticCurveTo(o.qx, o.qy, o.x1, o.y1); ctx.stroke();
    ctx.beginPath(); ctx.arc(o.x1, o.y1, lui ? 4 : 3, 0, 2 * Math.PI); ctx.fillStyle = ctx.strokeStyle; ctx.fill();
  }
  // Le genre de lien écrit sur le fil, près de la fiche liée (tous s'ils sont peu nombreux, sinon celui du parcours)
  const pol = police(600, 11);
  ctx.font = pol; ctx.textBaseline = 'middle'; ctx.textAlign = 'center';
  for (const o of fils) {
    if (actuel ? o.id !== actuel : fils.length > 6) continue;
    const t = TYPES_LIENS[o.l.t] ? TYPES_LIENS[o.l.t][o.l.a === vue.choix ? 0 : 1] : 'lié à';
    const k = 0.8, u = 1 - k;
    const px = u * u * x0 + 2 * u * k * o.qx + k * k * o.x1, py = u * u * y0 + 2 * u * k * o.qy + k * k * o.y1;
    const w = largeurTexte(t, pol) + 12;
    const bx = Math.min(Math.max(px, w / 2 + 4), W - w / 2 - 4);
    ctx.globalAlpha = 1;
    ctx.fillStyle = couleurs.fond; ctx.strokeStyle = FAM[choisie.f].couleur; ctx.lineWidth = 1;
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(bx - w / 2, py - 9, w, 18, 9); else ctx.rect(bx - w / 2, py - 9, w, 18);
    ctx.fill(); ctx.stroke();
    ctx.fillStyle = couleurs.encre; ctx.fillText(t, bx, py + 0.5);
  }
  ctx.restore();
}

// Mode Liens : les fiches liées hors de l'écran sont comptées au bord, du côté où elles se trouvent
function dessinerHorsCadre(H0, B0) {
  const g = vue.c - vue.s / 2, d = vue.c + vue.s / 2;
  let avant = 0, apres = 0;
  for (const id of modeLiens.ids) {
    const f = donnees.fiches.find((x) => x.id === id);
    if (!f) continue;
    if ((f.b != null ? f.b : f.a) < g) avant++; else if (f.a > d) apres++;
  }
  const pol = police(700, 12);
  ctx.save();
  ctx.font = pol; ctx.textBaseline = 'middle'; ctx.textAlign = 'center';
  const marque = (n, sens) => {
    if (!n) return;
    const t = sens < 0 ? (VERTICAL ? '↑ ' : '← ') + n : n + (VERTICAL ? ' ↓' : ' →');
    const w = largeurTexte(t, pol) + 16;
    let x, y;
    if (VERTICAL) { x = (RUBAN + W - HAUT_VIE) / 2; y = sens < 0 ? H0 + 18 : B0 - 18; }
    else { y = (H0 + B0) / 2; x = sens < 0 ? RUBAN + w / 2 + 10 : W - w / 2 - 6; }
    ctx.fillStyle = couleurs.encre; ctx.globalAlpha = 0.85;
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(x - w / 2, y - 12, w, 24, 12); else ctx.rect(x - w / 2, y - 12, w, 24);
    ctx.fill();
    ctx.globalAlpha = 1; ctx.fillStyle = couleurs.fond; ctx.fillText(t, x, y + 0.5);
  };
  marque(avant, -1); marque(apres, 1);
  ctx.restore();
}

/* ---------- Mode Liens : la fiche se réduit à une barre, la frise ne montre qu'elle et ses fiches liées ---------- */

const barreLiens = document.createElement('div');
barreLiens.id = 'barre-liens';
barreLiens.hidden = true;
barreLiens.setAttribute('role', 'group');
barreLiens.setAttribute('aria-label', 'Liens de la fiche');
barreLiens.innerHTML =
  '<button id="bl-jouer" aria-label="Parcourir les liens"><svg viewBox="0 0 20 20" aria-hidden="true"><path class="lecture" d="M6.5 4.5v11l9-5.5Z"/><path class="pause" d="M7 4.5v11M13 4.5v11"/></svg></button>' +
  '<button id="bl-texte"><b></b><span></span></button>' +
  '<button id="bl-fermer" aria-label="Quitter les liens"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M6 6l8 8M14 6l-8 8"/></svg></button>';
document.body.appendChild(barreLiens);
const PAUSE_LIEN = 2400;

function entrerLiens(f) {
  const autres = liensOrdonnes(f.id).map((o) => o.autre);
  if (!autres.length) return;
  const avantLiens = { c: vue.c, s: vue.s, oy: vue.oy };
  const ordre = autres.slice().sort((p, q) => p.a - q.a || q.i - p.i).map((o) => o.id);
  // Chemin des fiches lues jusqu'ici, fiche de départ comprise : une fiche ouverte depuis les liens permet d'y revenir
  const chemin = pileFiches.concat(f.id).slice(-40);
  fermerFeuille();
  modeLiens = { id: f.id, ids: new Set(ordre), ordre, i: -1, joue: false, tm: 0, chemin };
  vue.choix = f.id; vue.couloir = false; vue.oy = 0;
  document.body.classList.add('mode-liens');
  modeLiens.avant = avantLiens;
  barreLiens.hidden = false;
  majBarreLiens();
  synchroRetour();
  cadrerLiens();
}
// Toute la fiche et ses liens à l'écran (sans les quelques fiches très éloignées : elles sont comptées au bord)
function cadrerLiens() {
  if (!modeLiens) return;
  const liste = [modeLiens.id, ...modeLiens.ordre].map((id) => donnees.fiches.find((x) => x.id === id)).filter(Boolean);
  const p = periodeSelection(liste);
  if (!p) return;
  vue.oy = 0;
  // Puis les familles défilent jusqu'à la fiche choisie, d'où partent les fils
  allerVers((p.debut + p.fin) / 2, Math.max(8, (p.fin - p.debut) * 1.25), () => defilerVersLien(liste[0]));
}
// Une fiche ouverte depuis les liens (appui sur un nom ou sur la barre) : son bouton du haut ramène à la fiche de départ
function ouvrirDepuisLiens(id) {
  const chemin = modeLiens ? modeLiens.chemin : [];
  quitterLiens();
  pileFiches.splice(0, pileFiches.length, ...chemin);
  if (pileFiches[pileFiches.length - 1] === id) pileFiches.pop();
  allerAFiche(id);
}
function quitterLiens() {
  if (!modeLiens) return;
  clearTimeout(modeLiens.tm);
  const avant = modeLiens.avant;
  modeLiens = null;
  // En sortant, la flèche Revenir ramène où l'on était avant les liens
  proposerRetour(avant);
  document.body.classList.remove('mode-liens');
  barreLiens.hidden = true;
  vue.oy = 0;
  synchroRetour();
  demanderDessin();
}
function majBarreLiens() {
  const m = modeLiens;
  if (!m) return;
  const f = donnees.fiches.find((x) => x.id === m.id);
  const b = barreLiens.querySelector('b'), sp = barreLiens.querySelector('#bl-texte span');
  const n = m.ordre.length;
  if (m.i >= 0) {
    const o = donnees.fiches.find((x) => x.id === m.ordre[m.i]);
    const l = liensDe(m.id).find((x) => x.a === o.id || x.b === o.id);
    const t = l && TYPES_LIENS[l.t] ? TYPES_LIENS[l.t][l.a === m.id ? 0 : 1] : 'lié à';
    b.textContent = formatAn(o.a) + ' · ' + o.n;
    sp.textContent = t + ' · ' + (m.i + 1) + ' sur ' + n;
  } else {
    b.textContent = f ? f.n : '';
    sp.textContent = n + (n > 1 ? ' liens' : ' lien');
  }
  barreLiens.classList.toggle('joue', m.joue);
  document.getElementById('bl-jouer').setAttribute('aria-label', m.joue ? 'Arrêter le parcours' : 'Parcourir les liens');
}
// Parcours : un lien après l'autre, dans l'ordre du temps ; la frise ne bouge que si la fiche liée est hors de l'écran
function pasLiens() {
  const m = modeLiens;
  if (!m || !m.joue) return;
  m.i++;
  if (m.i >= m.ordre.length) { m.joue = false; m.i = -1; majBarreLiens(); cadrerLiens(); return; }
  const f = donnees.fiches.find((x) => x.id === m.ordre[m.i]);
  majBarreLiens();
  if (f) amenerLien(f);
  m.tm = setTimeout(pasLiens, PAUSE_LIEN);
}
function amenerLien(f) {
  const g = vue.c - vue.s / 2, d = vue.c + vue.s / 2, marge = vue.s * 0.06;
  const A = f.a, B = f.b != null ? f.b : f.a;
  const signaler = () => { defilerVersLien(f); eclat = { id: f.id, t0: performance.now() }; demanderDessin(); };
  if (B < g + marge || A > d - marge) allerVers(Math.min(Math.max(vue.c, B - vue.s / 2 + marge * 2), A + vue.s / 2 - marge * 2), vue.s, signaler);
  else signaler();
}
// Fait défiler les familles jusqu'au nom de la fiche liée s'il est caché en haut ou en bas
function defilerVersLien(f) {
  dessiner(performance.now());
  const z = zonesTouche.find((x) => x.id === f.id) || placesFiches.get(f.id);
  if (!z) return;
  const oy0 = vue.oy;
  let oy1 = oy0;
  if (VERTICAL) {
    if (z.x < RUBAN + 4 || z.x + z.w > W - HAUT_VIE - 4) oy1 = oy0 + z.x - RUBAN - 30;
  } else {
    const bas = Math.min(H - BANDE - BAS, basBarreLiens());
    if (z.y < HAUT_VIE + 30 || z.y > bas - 30) oy1 = oy0 + z.y - (HAUT_VIE + bas) / 2;
  }
  if (oy1 === oy0) return;
  const t0 = performance.now(), T = mouvementReduit.matches ? 0 : 260;
  const pas = (m) => {
    const q = T ? Math.min(1, (m - t0) / T) : 1;
    vue.oy = oy0 + (oy1 - oy0) * (1 - Math.pow(1 - q, 3));
    borner(); dessiner(m);
    if (q < 1) requestAnimationFrame(pas);
  };
  requestAnimationFrame(pas);
}
document.getElementById('bl-jouer').onclick = () => {
  const m = modeLiens;
  if (!m) return;
  clearTimeout(m.tm);
  m.joue = !m.joue;
  if (m.joue) { if (m.i >= m.ordre.length - 1) m.i = -1; pasLiens(); } else majBarreLiens();
};
// Le texte de la barre rouvre la fiche affichée : la fiche choisie, ou le lien en cours pendant le parcours
document.getElementById('bl-texte').onclick = () => {
  const m = modeLiens;
  if (!m) return;
  ouvrirDepuisLiens(m.i >= 0 ? m.ordre[m.i] : m.id);
};
document.getElementById('bl-fermer').onclick = quitterLiens;

/* ---------- Images des fiches (gardées dans le téléphone) ---------- */

let baseImages = null;
function ouvrirBaseImages() {
  if (baseImages) return baseImages;
  baseImages = new Promise((ok, ko) => {
    if (!window.indexedDB) { ko(new Error('indisponible')); return; }
    const req = indexedDB.open('frise-images', 1);
    req.onupgradeneeded = () => req.result.createObjectStore('images');
    req.onsuccess = () => ok(req.result);
    req.onerror = () => ko(req.error);
  });
  return baseImages;
}
async function lireImage(id) {
  try {
    const db = await ouvrirBaseImages();
    return await new Promise((ok) => {
      const r = db.transaction('images').objectStore('images').get(id);
      r.onsuccess = () => ok(r.result || null); r.onerror = () => ok(null);
    });
  } catch (err) { return null; }
}
async function ecrireImage(id, valeur) {
  const db = await ouvrirBaseImages();
  await new Promise((ok, ko) => {
    const t = db.transaction('images', 'readwrite');
    if (valeur) t.objectStore('images').put(valeur, id); else t.objectStore('images').delete(id);
    t.oncomplete = ok; t.onerror = () => ko(t.error);
  });
}
async function toutesLesImages() {
  try {
    const db = await ouvrirBaseImages();
    return await new Promise((ok) => {
      const res = {}, t = db.transaction('images').objectStore('images').openCursor();
      t.onsuccess = () => { const c = t.result; if (c) { res[c.key] = c.value; c.continue(); } else ok(res); };
      t.onerror = () => ok(res);
    });
  } catch (err) { return {}; }
}
// Réduit la photo (480 px au plus) pour ne pas remplir le téléphone
function reduireImage(fichier) {
  return new Promise((ok, ko) => {
    const url = URL.createObjectURL(fichier);
    const img = new Image();
    img.onload = () => {
      const k = Math.min(1, 480 / Math.max(img.width, img.height));
      const c = document.createElement('canvas');
      c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
      c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
      URL.revokeObjectURL(url);
      ok(c.toDataURL('image/jpeg', 0.78));
    };
    img.onerror = () => { URL.revokeObjectURL(url); ko(new Error('image')); };
    img.src = url;
  });
}

/* ---------- Ajouts dans la fiche ---------- */

function auMemeMoment(f) {
  const A = f.a, B = f.b != null ? f.b : f.a;
  const marge = Math.max(8, (ANNEE_EN_COURS - A) * 0.02);
  const ecart = (o) => (o.a > B ? o.a - B : o.a < A ? A - o.a : 0);
  return donnees.fiches.filter((o) => o.id !== f.id && !o.p && (o.f !== f.f || o.r !== f.r) && ecart(o) <= marge)
    .sort((p, q) => ecart(p) - ecart(q) || q.i - p.i).slice(0, 4);
}

// Par ricochet : les fiches liées aux fiches liées (un seul pas de plus, comme le prototype « relations sur
// plusieurs niveaux », mais sans aller au-delà : passé deux pas, les chemins traversent les grandes fiches carrefour
// et ne disent plus rien). Une fiche carrefour (plus de 15 liens) ne sert pas de passage.
const MAX_PASSAGE = 15;
function parRicochet(f) {
  const directs = liensOrdonnes(f.id).map((o) => o.autre);
  const exclus = new Set([f.id, ...directs.map((d) => d.id)]);
  const vus = new Map();
  for (const m of directs) {
    const sesLiens = liensOrdonnes(m.id);
    if (sesLiens.length > MAX_PASSAGE) continue;
    for (const { autre } of sesLiens) {
      if (exclus.has(autre.id) || vus.has(autre.id)) continue;
      vus.set(autre.id, { x: autre, via: m });
    }
  }
  return [...vus.values()].sort((p, q) => (q.x.f === f.f) - (p.x.f === f.f) || q.x.i - p.x.i || q.via.i - p.via.i || p.x.a - q.x.a).slice(0, 5);
}

function blocFicheApprendre(f, partie) {
  const e = etatAppr(f.id);
  if (partie === 'boutons') {
    return '<button class="bascule" id="fa-revoir" aria-pressed="' + !!e.r + '">À revoir</button>' +
      '<button class="bascule" id="fa-connais" aria-pressed="' + !!e.k + '">Je connais</button>' +
      '<label class="bascule">Image<input type="file" id="fa-image" accept="image/*" hidden></label>';
  }
  const memes = auMemeMoment(f);
  // Liens : les plus importants d'abord ; au-delà de 8, les autres attendent un appui
  const puces = liensOrdonnes(f.id).map(({ l, autre }) => {
      const libelle = TYPES_LIENS[l.t] ? TYPES_LIENS[l.t][l.a === f.id ? 0 : 1] : 'lié à';
      return '<span class="puce lien' + (l.cat ? ' fixe' : '') + '"><button data-va="' + autre.id + '"><span>' + libelle + '</span> <b>' + echapper(autre.n) + '</b></button>' + (l.cat ? '' : '<button class="retirer" data-retirer="' + donnees.liens.indexOf(l) + '" aria-label="Retirer ce lien">×</button>') + '</span>';
    });
  const ricochets = puces.length ? parRicochet(f) : [];
  return '<div id="fa-photo"></div>' +
    '<p class="petit-titre" data-i="lien">Liens' + (puces.length > 8 ? ' <span class="nb-liens">' + puces.length + '</span>' : '') + '</p><div class="puces">' +
    (puces.length ? '<button class="puce voir-liens" id="fa-voir-liens">Voir sur la frise</button>' : '') +
    puces.slice(0, 8).join('') +
    (puces.length > 8 ? '<span class="liens-suite" hidden>' + puces.slice(8).join('') + '</span><button class="puce ajout" id="fa-plus-liens">Voir les ' + (puces.length - 8) + ' autres</button>' : '') +
    '<button class="puce ajout" id="fa-lier">Ajouter un lien</button></div>' +
    (ricochets.length ? '<p class="petit-titre" data-i="lien">Par ricochet</p><div class="puces">' +
      ricochets.map(({ x, via }) => '<button class="puce" data-va="' + x.id + '"><span class="pastille-famille" style="background:' + FAM[x.f].couleur + '"></span><b>' + echapper(x.n) + '</b> <span>par ' + echapper(via.n) + '</span></button>').join('') + '</div>' : '') +
    (memes.length ? '<p class="petit-titre" data-i="horloge">Au même moment</p><div class="puces">' +
      memes.map((o) => '<button class="puce" data-va="' + o.id + '"><span class="pastille-famille" style="background:' + FAM[o.f].couleur + '"></span><b>' + echapper(o.n) + '</b> <span>' + echapper(o.at || formatAn(o.a)) + '</span></button>').join('') + '</div>' : '');
}

function brancherFicheApprendre(f) {
  const voirLiens = document.getElementById('fa-voir-liens');
  if (voirLiens) voirLiens.onclick = () => entrerLiens(f);
  const plus = document.getElementById('fa-plus-liens');
  if (plus) plus.onclick = () => { contenu.querySelector('.liens-suite').hidden = false; plus.remove(); };
  const revoir = document.getElementById('fa-revoir');
  revoir.onclick = () => {
    const on = !etatAppr(f.id).r;
    majAppr(f.id, on ? { r: true, e: 0, p: Date.now(), k: false } : { r: false });
    ouvrirFiche(f.id);
    message(on ? 'Ajoutée à la révision du jour' : 'Retirée de la révision');
  };
  document.getElementById('fa-connais').onclick = () => {
    const on = !etatAppr(f.id).k;
    majAppr(f.id, on ? { k: true, r: false } : { k: false });
    demanderDessin(); ouvrirFiche(f.id);
  };
  document.getElementById('fa-image').onchange = async (ev) => {
    const fichier = ev.target.files[0];
    if (!fichier) return;
    try { await ecrireImage(f.id, await reduireImage(fichier)); ouvrirFiche(f.id); message('Image ajoutée'); }
    catch (err) { message('Cette image n’a pas pu être enregistrée.'); }
  };
  lireImage(f.id).then((src) => {
    const boite = document.getElementById('fa-photo');
    if (!src || !boite || vue.choix !== f.id) return;
    boite.innerHTML = '<img class="photo-fiche" alt="" src="' + src + '"><button class="lien-discret" id="fa-sans-image">Retirer l’image</button>';
    document.getElementById('fa-sans-image').onclick = async () => { await ecrireImage(f.id, null); ouvrirFiche(f.id); };
  });
  document.getElementById('fa-lier').onclick = () => ouvrirChoixLien(f);
  contenu.querySelectorAll('[data-retirer]').forEach((b) => {
    b.onclick = () => { donnees.liens.splice(+b.dataset.retirer, 1); sauvegarder(); demanderDessin(); ouvrirFiche(f.id); };
  });
  contenu.querySelectorAll('.lien [data-va]').forEach((b) => { b.onclick = () => allerAFiche(b.dataset.va); });
}

function ouvrirChoixLien(f) {
  let type = 'influence';
  ouvrirFeuille('lien',
    '<p class="titre-feuille" data-i="lien">Relier « ' + echapper(f.n) + ' » à…</p>' +
    '<div class="ligne" id="l-type">' + Object.entries(TYPES_LIENS).map(([k, v], i) =>
      '<button class="segment" data-t="' + k + '" aria-pressed="' + (i === 0) + '">' + v[0][0].toUpperCase() + v[0].slice(1) + '</button>').join('') + '</div>' +
    '<input id="l-champ" class="champ-lien" type="search" placeholder="Nom d’une autre fiche" autocomplete="off">' +
    '<div id="l-res" class="liste-choix"></div>' +
    '<div class="actions"><button class="bouton discret" id="l-retour">Retour à la fiche</button></div>');
  contenu.querySelectorAll('[data-t]').forEach((b) => {
    b.onclick = () => { type = b.dataset.t; contenu.querySelectorAll('[data-t]').forEach((x) => x.setAttribute('aria-pressed', String(x === b))); };
  });
  const champL = document.getElementById('l-champ'), res = document.getElementById('l-res');
  champL.oninput = () => {
    const q = normaliser(champL.value.trim());
    if (!q) { res.innerHTML = ''; return; }
    res.innerHTML = donnees.fiches.filter((o) => o.id !== f.id && normaliser(o.n).includes(q)).sort((p, r) => r.i - p.i).slice(0, 6)
      .map((o) => '<button data-cible="' + o.id + '"><span class="pastille-famille" style="background:' + FAM[o.f].couleur + '"></span>' + echapper(o.n) + ' <span class="gris">' + echapper(texteDates(o)) + '</span></button>').join('') || '<p class="aide">Rien trouvé</p>';
    res.querySelectorAll('[data-cible]').forEach((b) => {
      b.onclick = () => {
        donnees.liens.push({ a: f.id, b: b.dataset.cible, t: type });
        sauvegarder(); demanderDessin(); ouvrirFiche(f.id);
        message('Lien ajouté');
      };
    });
  };
  document.getElementById('l-retour').onclick = () => ouvrirFiche(f.id);
  setTimeout(() => champL.focus(), 50);
}

/* ---------- Écran Apprendre ---------- */

function ouvrirApprendre() {
  const dues = aReviser();
  const suivies = Object.values(donnees.appr).filter((e) => e.r).length;
  const connues = Object.values(donnees.appr).filter((e) => e.k).length;
  ouvrirFeuille('apprendre',
    '<p class="titre-feuille" data-i="chapeau">Apprendre</p><div class="bloc-appr">' +
    '<section><p class="petit-titre" data-i="cartes">Révision du jour</p>' +
    '<p class="aide">' + (dues.length ? dues.length + ' fiche' + (dues.length > 1 ? 's' : '') + ' à revoir aujourd’hui.' : (suivies ? 'Rien à revoir aujourd’hui. Revenez demain.' : 'Touchez « À revoir » dans une fiche pour la faire revenir ici à intervalles de plus en plus longs.')) + '</p>' +
    '<button class="bouton plein" id="a-reviser"' + (dues.length ? '' : ' disabled') + '>Réviser' + (dues.length > 10 ? ' 10 fiches' : '') + '</button></section>' +
    '<section><p class="petit-titre" data-i="repere">Place-la sur la frise</p>' +
    '<p class="aide">Une fiche est cachée : glissez la frise pour mettre le repère sur sa date. Série de 5.</p>' +
    '<button class="bouton plein" id="a-jeu">Jouer</button></section>' +
    '<p class="aide">' + suivies + ' fiche' + (suivies > 1 ? 's' : '') + ' en révision, ' + connues + ' connue' + (connues > 1 ? 's' : '') + '.</p>' +
    '</div>');
  document.getElementById('a-reviser').onclick = () => demarrerRevision(dues.slice(0, 10));
  document.getElementById('a-jeu').onclick = demarrerJeu;
}

/* Cartes de révision : se souvenir, puis vérifier */
function demarrerRevision(liste) {
  let i = 0, sues = 0;
  const carte = () => {
    const f = liste[i];
    if (!f) {
      ouvrirFeuille('revision', '<p class="titre-feuille" data-i="coche">Révision terminée</p>' +
        '<p class="texte">' + liste.length + ' carte' + (liste.length > 1 ? 's' : '') + ' revue' + (liste.length > 1 ? 's' : '') + ', ' + sues + ' sue' + (sues > 1 ? 's' : '') + '. Les fiches sues reviendront plus tard, les autres demain.</p>' +
        '<div class="actions"><button class="bouton plein" id="r-fin">Fermer</button></div>');
      document.getElementById('r-fin').onclick = fermerFeuille;
      majPastille();
      return;
    }
    const fam = FAM[f.f];
    const question = f.p ? 'Quand a-t-il ou elle vécu ?' : f.b != null ? 'De quand à quand ?' : 'En quelle année ?';
    ouvrirFeuille('revision',
      '<p class="compteur">' + (i + 1) + ' / ' + liste.length + '</p>' +
      '<div class="famille" style="color:' + fam.couleur + '"><span class="carre" style="background:' + fam.couleur + '"></span>' + echapper(fam.nom) + (f.r ? ' · ' + echapper(f.r) : '') + '</div>' +
      '<h2 class="titre-carte">' + echapper(f.n) + '</h2>' +
      '<p class="question">' + question + '</p>' +
      '<div id="r-reponse" hidden><p class="reponse">' + echapper(texteDates(f)) + '</p>' +
      '<p class="aide">' + echapper(epoqueDe(f.a)) + '</p>' +
      (f.t ? '<p class="texte">' + echapper(f.t) + '</p>' : '') + '</div>' +
      '<div class="actions" id="r-actions"><button class="bouton plein" id="r-voir">Voir la réponse</button></div>');
    document.getElementById('r-voir').onclick = () => {
      document.getElementById('r-reponse').hidden = false;
      document.getElementById('r-actions').innerHTML =
        '<button class="bouton plein" id="r-oui">Je savais</button><button class="bouton discret" id="r-non">À revoir encore</button>';
      document.getElementById('r-oui').onclick = () => { reussite(f, true); sues++; i++; carte(); };
      document.getElementById('r-non').onclick = () => { reussite(f, false); i++; carte(); };
    };
  };
  carte();
}

// Fait avancer une fiche dans ses révisions ; 5 réussites de suite : elle devient « connue »
function reussite(f, ok) {
  const e = etatAppr(f.id);
  if (!e.r) return;
  if (ok) {
    const etape = (e.e || 0) + 1;
    if (etape >= INTERVALLES.length) majAppr(f.id, { r: false, k: true, e: etape });
    else majAppr(f.id, { e: etape, p: Date.now() + INTERVALLES[etape - 1] * JOUR });
  } else majAppr(f.id, { e: 0, p: Date.now() + JOUR });
}

/* ---------- Jeu « Place-la sur la frise » ---------- */

const boiteQuiz = document.getElementById('quiz');

// Pendant une question, un appui sur la frise ou sur les années pose le repère à cet endroit
function appuiJeu(x, y) {
  if (!quiz || quiz.reponse || quiz.fini) return false;
  const axe = VERTICAL ? y : x;
  quiz.pos = Math.min(ANNEE_EN_COURS + 0.99, anA(axe));
  demanderDessin();
  return true;
}

function demarrerJeu() {
  const masquees = new Set(reglages.masquees);
  const pool = donnees.fiches.filter((f) => !masquees.has(f.f) && !(f.p && reglages.sansPersonnages) && f.a > -5000 && f.a < ANNEE_EN_COURS);
  const prioritaires = pool.filter((f) => etatAppr(f.id).r);
  const autres = pool.filter((f) => !etatAppr(f.id).r && f.i >= 3);
  const melanger = (t) => t.map((v) => [Math.random(), v]).sort((p, q) => p[0] - q[0]).map((v) => v[1]);
  const liste = melanger(prioritaires).slice(0, 3).concat(melanger(autres)).slice(0, 5);
  if (!liste.length) { message('Pas assez de fiches pour jouer'); return; }
  quiz = { liste: melanger(liste), i: 0, ecarts: [], bien: 0, cible: null, reponse: false };
  fermerFeuille();
  basculerRecherche(false);
  questionJeu();
}

function toleranceJeu(f) { return Math.max(3, Math.round((ANNEE_EN_COURS - f.a) * 0.04)); }

function questionJeu() {
  const f = quiz.liste[quiz.i];
  quiz.cible = f.id; quiz.reponse = false;
  vue.choix = null; vue.couloir = false;
  vue.s = Math.max(vue.s, 300);
  borner();
  // Le repère part du milieu de l'écran ; un appui sur la frise le déplace à cet endroit
  quiz.pos = anA(centreAxe());
  const question = f.p ? 'Quand est né(e)' : f.b != null ? 'Quand commence' : 'Quand a eu lieu';
  boiteQuiz.innerHTML =
    '<p class="compteur">' + (quiz.i + 1) + ' / ' + quiz.liste.length + '</p>' +
    '<p class="q">' + question + ' <b>' + echapper(f.n) + '</b> ?</p>' +
    '<p class="aide">Touchez la frise à l’endroit de la date. Glissez ou pincez pour vous déplacer.</p>' +
    '<div class="ligne"><button class="bouton plein" id="q-ici">C’est ici</button><button class="bouton discret" id="q-stop">Arrêter</button></div>';
  boiteQuiz.hidden = false;
  document.getElementById('q-ici').onclick = validerJeu;
  document.getElementById('q-stop').onclick = arreterJeu;
  demanderDessin();
}

function validerJeu() {
  const f = quiz.liste[quiz.i];
  const choisi = quiz.pos != null ? quiz.pos : anA(centreAxe());
  const ecart = Math.round(Math.abs(choisi - f.a));
  const tol = toleranceJeu(f);
  const verdict = ecart <= tol ? 'Bien placée' : ecart <= tol * 3 ? 'Pas loin' : 'À revoir';
  quiz.ecarts.push(ecart);
  if (ecart <= tol) quiz.bien++;
  if (etatAppr(f.id).r) reussite(f, ecart <= tol);
  quiz.cible = null; quiz.reponse = true; quiz.choisi = choisi;
  vue.choix = f.id;
  vue.c = (choisi + f.a) / 2;
  vue.s = Math.max(vue.s, Math.abs(choisi - f.a) * 1.6);
  borner();
  centrerSur(f, false);
  vue.c = (choisi + f.a) / 2; borner();
  boiteQuiz.innerHTML =
    '<p class="compteur">' + (quiz.i + 1) + ' / ' + quiz.liste.length + '</p>' +
    '<p class="q"><b>' + verdict + '</b> · ' + (ecart === 0 ? 'pile sur la date' : ecart + ' an' + (ecart > 1 ? 's' : '') + ' d’écart') + '</p>' +
    '<p class="aide">' + echapper(f.n) + ' : ' + echapper(texteDates(f)) + ' (' + echapper(epoqueDe(f.a)) + ')</p>' +
    '<div class="ligne"><button class="bouton plein" id="q-suite">' + (quiz.i + 1 < quiz.liste.length ? 'Suivante' : 'Résultat') + '</button>' +
    (etatAppr(f.id).r ? '' : '<button class="bouton discret" id="q-revoir">À revoir</button>') + '</div>';
  document.getElementById('q-suite').onclick = () => { quiz.i++; quiz.i < quiz.liste.length ? questionJeu() : finJeu(); };
  const rv = document.getElementById('q-revoir');
  if (rv) rv.onclick = () => { majAppr(f.id, { r: true, e: 0, p: Date.now() + JOUR, k: false }); rv.remove(); message('Ajoutée à la révision'); };
  demanderDessin();
}

function finJeu() {
  const moyenne = Math.round(quiz.ecarts.reduce((s, e) => s + e, 0) / quiz.ecarts.length);
  boiteQuiz.innerHTML =
    '<p class="q"><b>' + quiz.bien + ' sur ' + quiz.liste.length + '</b> bien placées</p>' +
    '<p class="aide">Écart moyen : ' + moyenne + ' an' + (moyenne > 1 ? 's' : '') + '.</p>' +
    '<div class="ligne"><button class="bouton plein" id="q-encore">Rejouer</button><button class="bouton discret" id="q-stop">Fermer</button></div>';
  document.getElementById('q-encore').onclick = demarrerJeu;
  document.getElementById('q-stop').onclick = arreterJeu;
  quiz.reponse = false; quiz.fini = true;
  demanderDessin();
}

function arreterJeu() {
  quiz = null;
  boiteQuiz.hidden = true;
  demanderDessin();
  synchroRetour();
}

// Repère du jeu : une ligne au milieu de l'axe du temps, avec l'année visée
function dessinerRepereQuiz() {
  if (!quiz || quiz.fini) return;
  const an = quiz.reponse ? quiz.choisi : (quiz.pos != null ? quiz.pos : anA(centreAxe()));
  const p = X(an);
  const txt = formatAn(Math.round(an));
  ctx.save();
  ctx.fillStyle = couleurs.encre;
  ctx.globalAlpha = quiz.reponse ? 0.45 : 0.9;
  ctx.font = police(800, 12);
  const w = largeurTexte(txt, police(800, 12)) + 14;
  if (VERTICAL) {
    ctx.fillRect(RUBAN, Math.round(p) - 1, W - RUBAN, 2);
    rectArrondi(W - w - 8, p - 11, w, 22, 11);
    ctx.fillStyle = couleurs.fond; ctx.fillText(txt, W - w - 1, p + 4);
  } else {
    const bas = H - BANDE - BAS;
    ctx.fillRect(Math.round(p) - 1, HAUT_VIE, 2, bas - HAUT_VIE);
    rectArrondi(p - w / 2, bas - 30, w, 22, 11);
    ctx.fillStyle = couleurs.fond; ctx.fillText(txt, p - w / 2 + 7, bas - 15);
  }
  ctx.restore();
}

/* ---------- Démarrage ---------- */

document.getElementById('bt-apprendre').onclick = () => {
  basculerRecherche(false);
  feuilleType === 'apprendre' ? fermerFeuille() : ouvrirApprendre();
};
majPastille();
demanderDessin();
