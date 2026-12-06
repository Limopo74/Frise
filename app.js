'use strict';

/* ---------- Familles et réglages de base ---------- */

const FAMILLES = [
  { id: 'rep', nom: 'Repères', couleur: '#6B7280' },
  { id: 'pol', nom: 'Pouvoir', couleur: '#2563EB' },
  { id: 'sci', nom: 'Sciences', couleur: '#0D9488' },
  { id: 'tec', nom: 'Techniques', couleur: '#7C6BD6' },
  { id: 'art', nom: 'Arts', couleur: '#DB2777' },
  { id: 'let', nom: 'Lettres et musique', couleur: '#CA8A04' },
  { id: 'exp', nom: 'Explorations', couleur: '#16A34A' },
  { id: 'con', nom: 'Conflits', couleur: '#DC2626' },
  { id: 'quo', nom: 'Vie quotidienne', couleur: '#8B5E3C' },
  { id: 'spo', nom: 'Sport', couleur: '#EA580C' },
];
const FAM = Object.fromEntries(FAMILLES.map((f) => [f.id, f]));
// Couleurs pour daltoniens : choisies pour rester distinctes en deutéranopie et protanopie (palettes Okabe-Ito et Paul Tol)
const COULEURS_DALTONIENS = { rep: '#5A5A5A', pol: '#0077BB', sci: '#2299CC', tec: '#009E73', art: '#CC79A7', let: '#BB8811', exp: '#228833', con: '#CC3311', quo: '#7A5195', spo: '#EE6677' };
for (const f of FAMILLES) f.couleur0 = f.couleur;

/* Thèmes : des sous-catégories de plusieurs familles réunies. Choisir un thème ne masque rien :
   ses fiches gardent la couleur de leur famille, tout le reste passe en pâle.
   Un thème avec « fam » tient presque entier dans une seule famille : c'est un regroupement,
   proposé sous cette famille et non avec les thèmes transversaux. */
const THEMES = [
  { id: 'guerre', nom: 'Guerre et paix', rubs: ['Guerres', 'Batailles et grands événements de guerre', 'Grands traités', 'Révolutions', 'Assassinats politiques', 'Avions militaires', 'Résistantes et résistants', "Espions et affaires d'espionnage"] },
  { id: 'lieux', nom: 'Lieux et bâtiments', rubs: ['Architectes', "Courants d'architecture", 'Monuments et chantiers', 'Cathédrales et édifices religieux', 'Grands musées', 'Jardins célèbres', 'Grands stades', 'Fondation des villes', 'Expositions universelles'] },
  { id: 'croyances', nom: 'Croyances', rubs: ['Grandes religions', 'Cathédrales et édifices religieux', 'Dérives sectaires', 'Fêtes et traditions', 'Mythes et épopées'] },
  { id: 'communication', nom: 'Communication', rubs: ['Grands journaux', 'Télécommunications', 'Informatique', 'Grands discours'] },
  { id: 'sante', nom: 'Santé', rubs: ['Grandes épidémies', 'Médecine', 'Hygiène', 'Alimentation'] },
  // Procès : les procès et seulement les personnes reliées à l'un d'eux (accusés, avocats), pas tous les écrivains ou tous les rois
  { id: 'proces', nom: 'Procès et accusés', rubs: ['Procès célèbres'], lies: true },
  // Regroupements : des personnes et ce qu'elles ont fait, dans une même famille
  { id: 'peinture', fam: 'art', nom: 'Peintres et courants', rubs: ['Peintres', 'Courants de peinture', "Chefs-d'œuvre de la peinture"] },
  { id: 'mode', fam: 'art', nom: 'Stylistes et mode', rubs: ['Stylistes', 'Courants de mode'] },
  { id: 'bd', fam: 'art', nom: 'Dessinateurs et BD', rubs: ['Dessinateurs', 'Bandes dessinées'] },
  { id: 'sculpture', fam: 'art', nom: 'Sculpteurs et sculptures', rubs: ['Sculpteurs', "Chefs-d'œuvre de la sculpture"] },
  { id: 'musique', fam: 'let', nom: 'Musique', rubs: ['Compositeurs', 'Chanteuses et chanteurs', 'Musiciens et groupes', 'Courants musicaux', 'Opéras et ballets', "Chefs-d'œuvre de la musique", 'Grandes chansons françaises', 'Grandes chansons du monde'] },
  { id: 'livres', fam: 'let', nom: 'Écrivains et livres', rubs: ['Écrivains', 'Poètes', 'Grands livres', 'Pièces de théâtre'] },
  { id: 'inventions', fam: 'tec', nom: 'Inventeurs et inventions', rubs: ['Inventeurs', 'Ingénieurs', 'Inventions'] },
  { id: 'voitures', fam: 'tec', nom: 'Voitures', rubs: ['Automobile', 'Belles voitures', 'Sports mécaniques'] },
];
const themeActif = () => THEMES.find((t) => t.id === donnees.reglages.themeFiches) || null;
// Fiches reliées aux fiches d'un thème marqué « lies » (calculées une fois par thème)
const liesTheme = new Map();
function dansTheme(t, f) {
  if (t.rubs.includes(f.r)) return true;
  if (!t.lies || typeof liensDe !== 'function') return false;
  if (!liesTheme.has(t.id)) {
    const ids = new Set();
    for (const x of donnees.fiches) if (t.rubs.includes(x.r)) for (const l of liensDe(x.id)) ids.add(l.a === x.id ? l.b : l.a);
    liesTheme.set(t.id, ids);
  }
  return liesTheme.get(t.id).has(f.id);
}
function alphaTheme(f) {
  if (modeLiens) return 1;
  const t = themeActif();
  return !t || dansTheme(t, f) ? 1 : 0.12;
}
const CLE = 'frise-du-temps-v1';
const VERSION_APPLI = '3.91 du 6 décembre 2026';
const MIN_AN = -100000;
const MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
const MOIS_COURT = ['janv.', 'févr.', 'mars', 'avril', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'];
const ANNEE_EN_COURS = new Date().getFullYear();

/* ---------- Dates ---------- */

function formatAn(y) {
  const r = Math.floor(y + 1e-9);
  return r < 0 ? '−' + (-r).toLocaleString('fr-FR') : String(r);
}

// Lit « 1815 », « -3300 », « 6/1815 », « 18/06/1815 », « vers 1450 ».
function lireDate(texte) {
  if (texte == null) return null;
  let s = String(texte).trim().toLowerCase().replace(/[−–]/g, '-').replace(/\s+/g, ' ');
  if (!s) return null;
  let vers = false;
  if (/^(vers|v\.|~|env\.?|environ)\s*/.test(s)) { vers = true; s = s.replace(/^(vers|v\.|~|env\.?|environ)\s*/, ''); }
  // « aujourd'hui » : ce qui dure encore s'arrête à l'année en cours
  if (/^aujourd['’ ]?hui$/.test(s)) return { a: ANNEE_EN_COURS, texte: 'aujourd’hui', vers: false, ec: true };
  // Dates écrites en toutes lettres, comme dans les fiches : « 1er octobre 1908 », « mai 1927 »
  let m = s.match(/^(?:(1er|\d{1,2}) )?([a-zéû.]+) (-?\d{1,6})$/);
  if (m) {
    const mo = MOIS.indexOf(m[2]) >= 0 ? MOIS.indexOf(m[2]) : MOIS_COURT.indexOf(m[2]);
    if (mo >= 0) s = (m[1] ? (m[1] === '1er' ? 1 : +m[1]) + '/' : '') + (mo + 1) + '/' + m[3];
  }
  s = s.replace(/\s/g, '');
  if ((m = s.match(/^(-?\d{1,6})$/))) {
    const y = +m[1];
    return { a: y, texte: (vers ? 'vers ' : '') + formatAn(y), vers };
  }
  if ((m = s.match(/^(\d{1,2})[/.](-?\d{1,6})$/))) {
    const mo = +m[1], y = +m[2];
    if (mo < 1 || mo > 12) return null;
    return { a: y + (mo - 1) / 12 + 0.01, texte: (vers ? 'vers ' : '') + MOIS[mo - 1] + ' ' + formatAn(y), vers };
  }
  if ((m = s.match(/^(\d{1,2})[/.](\d{1,2})[/.](-?\d{1,6})$/))) {
    const d = +m[1], mo = +m[2], y = +m[3];
    if (mo < 1 || mo > 12 || d < 1 || d > 31) return null;
    return { a: y + (mo - 1) / 12 + (d - 1) / 365, texte: (vers ? 'vers ' : '') + (d === 1 ? '1er' : d) + ' ' + MOIS[mo - 1] + ' ' + formatAn(y), vers };
  }
  return null;
}

// Durée lisible entre deux valeurs d'années ; « precis » : les deux dates sont au jour près
function dateDuTexte(txt) {
  const m = /^(1er|\d{1,2}) (\S+) (−?\d+)$/.exec(txt || '');
  if (!m || MOIS.indexOf(m[2]) < 0) return null;
  const d = new Date(0);
  d.setUTCFullYear(+m[3].replace('−', '-'), MOIS.indexOf(m[2]), m[1] === '1er' ? 1 : +m[1]);
  return d.getTime();
}
function texteDuree(a, b, precis, ta, tb) {
  const d = b - a;
  if (precis) {
    const da = dateDuTexte(ta), db = dateDuTexte(tb);
    const n = da != null && db != null ? Math.round((db - da) / 86400000) + 1 : Math.round(d * 365) + 1;
    if (n < 60) return n + (n > 1 ? ' jours' : ' jour');
  }
  const m = Math.round(d * 12);
  if (d < 1.95 && m >= 1) return m + ' mois';
  const y = Math.round(d);
  return y <= 1 ? '1 an' : y + ' ans';
}
const auJour = (txt) => /^(1er|\d{1,2}) /.test(txt || '');

function texteDates(f) {
  const d = f.at || formatAn(f.a);
  if (f.b == null) return d;
  const fin = f.bt || formatAn(f.b);
  return /\s/.test(d) || /\s/.test(fin) ? d + ' – ' + fin : d + '–' + fin;
}

/* ---------- Données enregistrées dans le téléphone ---------- */

function charger() {
  try {
    const brut = localStorage.getItem(CLE);
    if (brut) {
      const d = JSON.parse(brut);
      if (d && Array.isArray(d.fiches)) {
        // Réglages ou vue absents (ancienne version, enregistrement coupé) : valeurs de départ
        if (!d.reglages || typeof d.reglages !== 'object') d.reglages = {};
        if (!Array.isArray(d.reglages.masquees)) d.reglages.masquees = [];
        if (!d.vue || typeof d.vue !== 'object' || !isFinite(d.vue.c) || !(d.vue.s > 0)) d.vue = { c: 1560, s: 300, oy: 0 };
        return d;
      }
    }
  } catch (err) { /* stockage indisponible ou abîmé : on repart du catalogue */ }
  return {
    fiches: [],
    // Au départ, les noms des familles restent écrits : on apprend vite quelle couleur est quelle famille
    reglages: { naissance: '', nomsToujours: true, masquees: [], rubMasquees: [] },
    vue: { c: 1560, s: 300, oy: 0 },
  };
}

let donnees = charger();
if (!donnees.reglages.rubMasquees) donnees.reglages.rubMasquees = [];
if (!Array.isArray(donnees.reglages.epinglees)) donnees.reglages.epinglees = [];
// Le ruban des vies s'ouvre réduit à sa poignée : la frise garde sa place, on le tire pour lire les vies
donnees.reglages.partVies = 0;
// Les fiches d'exemple de la première version sont retirées : il ne reste que le catalogue et vos fiches
donnees.fiches = donnees.fiches.filter((f) => !(f.ex && !f.k && /^ex\d/.test(String(f.id))));

// Fiches du catalogue (catalogue.js) : ajoutées ou mises à jour à chaque nouvelle version,
// sans toucher aux fiches créées ou modifiées dans le téléphone.
function depuisCatalogue(c) {
  return {
    id: 'c' + c.k, k: c.k, n: c.n, f: c.f, r: c.r, a: c.a, at: c.at,
    b: c.ec ? ANNEE_EN_COURS : (c.b == null ? null : c.b), bt: c.ec ? 'aujourd’hui' : (c.bt || ''), ec: !!c.ec,
    pl: c.pl || '', pa: c.pa, pat: c.pat || '', pb: c.pec ? ANNEE_EN_COURS : c.pb, pbt: c.pec ? 'aujourd’hui' : (c.pbt || ''), pec: !!c.pec,
    i: c.i, p: !!c.p, t: c.t || '', s: c.s || '', ex: true,
  };
}
// Le téléphone ne garde que vos fiches et les fiches du catalogue que vous avez modifiées :
// le reste est relu dans catalogue.js à chaque ouverture, ce qui laisse de la place en mémoire.
function versStockage() {
  return JSON.stringify({ ...donnees, format: 2, fiches: donnees.fiches.filter((f) => !f.k || f.perso) });
}
function ecrire() { donnees.format = 2; localStorage.setItem(CLE, versStockage()); }
function synchroniserCatalogue() {
  if (typeof CATALOGUE !== 'undefined' && !donnees.reglages.sansCatalogue) {
    const remplacees = new Set(CATALOGUE.remplacees || []);
    const garder = donnees.fiches.filter((f) => (!f.k || f.perso) && !(f.ex && !f.k && remplacees.has(f.n)));
    const parId = new Map(garder.map((f) => [f.id, f]));
    const supprimees = new Set(donnees.supprimees || []);
    const liste = [];
    for (const c of CATALOGUE.fiches) {
      const id = 'c' + c.k;
      if (supprimees.has(id)) continue;
      // Une fiche modifiée dans le téléphone garde vos modifications
      const perso = parId.get(id);
      liste.push(perso || depuisCatalogue(c));
      if (perso) parId.delete(id);
    }
    // Vos fiches, et les fiches modifiées que le catalogue a retirées
    donnees.fiches = liste.concat(garder.filter((f) => parId.has(f.id)));
  }
  // Les fiches « en cours » s'arrêtent toujours à l'année actuelle
  for (const f of donnees.fiches) { if (f.ec) f.b = ANNEE_EN_COURS; if (f.pec) f.pb = ANNEE_EN_COURS; }
  const version = typeof CATALOGUE === 'undefined' ? donnees.catalogue : CATALOGUE.version;
  if (donnees.catalogue !== version || donnees.format !== 2) {
    donnees.catalogue = version;
    try { ecrire(); } catch (err) { /* enregistré plus tard */ }
  }
}
synchroniserCatalogue();

// Version du catalogue d'une fiche que l'on a modifiée dans le téléphone
function ficheOrigine(f) {
  if (!f || !f.k || !f.perso || typeof CATALOGUE === 'undefined') return null;
  return CATALOGUE.fiches.find((c) => c.k === f.k) || null;
}
function nbFichesCatalogue() { return donnees.fiches.filter((f) => f.k).length; }

let attenteSauvegarde = 0;
function sauvegarder() {
  clearTimeout(attenteSauvegarde);
  attenteSauvegarde = setTimeout(() => {
    try { ecrire(); }
    catch (err) { message('Enregistrement impossible : la mémoire du navigateur est pleine.'); }
  }, 250);
}
if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {});

/* ---------- État de la vue ---------- */

const vue = {
  c: donnees.vue.c, s: donnees.vue.s, oy: donnees.vue.oy || 0, oyV: 0,
  choix: null, couloir: false, alphaNoms: 0, nomsJusqua: 0,
};
const reglages = donnees.reglages;
// Familles rangées chacune dans sa bande : bascule faite une seule fois, le réglage reste libre ensuite
if (!reglages.separeesV1) { reglages.melange = false; reglages.separeesV1 = true; }

// Apparence : auto (suit le téléphone), clair ou sombre
function appliquerTheme() {
  const t = reglages.theme === 'clair' || reglages.theme === 'sombre' ? reglages.theme : '';
  if (t) document.documentElement.dataset.theme = t; else delete document.documentElement.dataset.theme;
  const meta = document.querySelector('meta[name="theme-color"]');
  if (meta) meta.content = getComputedStyle(document.documentElement).getPropertyValue('--bande').trim() || '#16171A';
}
appliquerTheme();
function appliquerPalette() {
  for (const f of FAMILLES) f.couleur = reglages.palette === 'daltonien' ? COULEURS_DALTONIENS[f.id] : f.couleur0;
}
appliquerPalette();
// Confort de lecture : fort contraste, gaucher, moins d'animations
function appliquerConfort() {
  const cl = document.body.classList;
  cl.toggle('contraste', !!reglages.contraste);
  cl.toggle('gaucher', !!reglages.gaucher);
  cl.toggle('calme', !!reglages.calme);
}
appliquerConfort();

const toile = document.getElementById('frise');
const ctx = toile.getContext('2d');
let W = 0, H = 0, DPR = 1, BANDE = 40, HAUT_VIE = 0, oyMax = 0;
let couleurs = {};
let zonesTouche = [];
// Place de chaque nom posé dans les couloirs, même hors de l'écran (frise couchée) : sert à y faire défiler
let placesFiches = new Map();
let dessinPrevu = false;
// Mode Liens (apprendre.js) : { id, ids, ordre, i, joue } quand la frise ne montre qu'une fiche et ses liens
let modeLiens = null;
// Flèche Revenir (plus bas, avant le guide)
const btRevenir = document.getElementById('bt-revenir');
let retourVue = null, attenteRevenir = 0;

function lireCouleurs() {
  // Lu sur body : le fort contraste y change les couleurs
  const st = getComputedStyle(document.body);
  const v = (n) => st.getPropertyValue(n).trim();
  couleurs = { fond: v('--fond'), encre: v('--encre'), gris: v('--gris'), trait: v('--trait'), bande: v('--bande'), bandeEncre: v('--bande-encre'), doux: v('--doux') };
}

// Sens de la frise :
//  « vertical »   : le temps descend, règle des années à gauche
//  « bas »        : téléphone en portrait, bande des années en bas, boutons sous la bande (par défaut)
//  « horizontal » : téléphone en paysage, boutons dans la bande des années
const iconesEl = document.getElementById('icones');
//  « auto »       : suit le téléphone, temps toujours en bas (« bas » tenu droit, « horizontal » couché) — par défaut
const SENS = ['auto', 'vertical', 'bas', 'horizontal'];
if (!SENS.includes(reglages.sens)) reglages.sens = reglages.horizontale ? 'horizontal' : 'auto';
delete reglages.horizontale;
// « Auto » devient le mode de départ : bascule faite une seule fois, ensuite le choix des réglages est respecté
if (!reglages.sensDepart3) { reglages.sens = 'auto'; reglages.sensDepart3 = true; }
// Sens réellement affiché : en « auto », il dépend de la façon dont le téléphone est tenu
function sensAffiche() {
  if (reglages.sens !== 'auto') return reglages.sens;
  return window.innerWidth > window.innerHeight ? 'horizontal' : 'bas';
}
let VERTICAL = sensAffiche() === 'vertical';
let RUBAN = 0, hautIcones = 0, VOIE = 150, RESERVE = 0, BAS = 0;
// Années en haut (téléphone droit, au choix) : la bande des années et des époques monte, les boutons descendent sous le pouce
let ANNEES_HAUT = false, HAUT_T = 0;
const epH = () => (reglages.sansEpoques ? 0 : HAUT_EPOQUES);
// Haut de la bande des années, haut et bas de la partie où sont les noms (dans la toile)
const yBande = () => (ANNEES_HAUT ? 0 : H - BANDE - BAS);
const zHaut = () => HAUT_T + HAUT_VIE;
const zBas = () => (ANNEES_HAUT ? H : H - BANDE - BAS);

function appliquerSens() {
  const sens = sensAffiche();
  VERTICAL = sens === 'vertical';
  document.body.classList.toggle('vertical', VERTICAL);
  document.body.classList.toggle('bas', sens === 'bas');
  ANNEES_HAUT = sens === 'bas' && reglages.annees === 'haut';
  HAUT_T = ANNEES_HAUT ? BANDE + epH() : 0;
  document.body.classList.toggle('haut', ANNEES_HAUT);
  const boite = iconesEl.getBoundingClientRect();
  RUBAN = VERTICAL ? boite.width / ECH : 0;
  hautIcones = VERTICAL ? boite.height / ECH : 0;
  // Temps en bas : les boutons sont en haut, la toile commence en dessous ; en bas, seule la barre de gestes
  BAS = sens === 'bas' && !ANNEES_HAUT ? sondeBas.offsetHeight / ECH : 0;
  if (Math.abs(toile.clientHeight / ECH - H) > 1 || Math.abs(toile.getBoundingClientRect().top - toileHaut) > 1) { redimensionner(); return; }
  // La frise se termine avant les icônes, pour que l'année en cours reste visible
  RESERVE = VERTICAL ? hautIcones + 4 : sens === 'bas' ? 20 : boite.width / ECH + 12;
  VOIE = Math.max(130, Math.min(190, (W - RUBAN - 24) / 2));
  demanderDessin();
}

// Taille du texte : toute la frise est dessinée un peu plus petite ou plus grande
let ECH = 1, toileHaut = 0;
// Hauteur de la barre de gestes du téléphone, pour que la bande des années reste au-dessus
const sondeBas = document.createElement('div');
sondeBas.id = 'sonde-bas';
document.body.appendChild(sondeBas);
function redimensionner() {
  ECH = { petit: 0.88, grand: 1.2 }[reglages.taille] || 1;
  document.documentElement.style.setProperty('--ech', ECH);
  DPR = Math.min(window.devicePixelRatio || 1, 3);
  // Taille réelle de la toile, la même que celle où sont posés les boutons
  // (la hauteur de la fenêtre change avec la barre d'adresse et le clavier)
  const lw = toile.clientWidth || window.innerWidth, lh = toile.clientHeight || window.innerHeight;
  W = lw / ECH; H = lh / ECH;
  toileHaut = toile.getBoundingClientRect().top;
  yBoutonsZoom = undefined;
  toile.width = Math.round(lw * DPR); toile.height = Math.round(lh * DPR);
  ctx.setTransform(DPR * ECH, 0, 0, DPR * ECH, 0, 0);
  lireCouleurs();
  appliquerSens();
}

const MARGE = 12;
const longueurUtile = () => (VERTICAL ? H : W) - 2 * MARGE - RESERVE;
const centreAxe = () => MARGE + longueurUtile() / 2;
const X = (an) => MARGE + (an - (vue.c - vue.s / 2)) / vue.s * longueurUtile();
const anA = (px) => vue.c - vue.s / 2 + (px - MARGE) / longueurUtile() * vue.s;

const ZOOM_MIN = 0.6, ZOOM_MAX = 130000;
function borner() {
  vue.s = Math.max(ZOOM_MIN, Math.min(ZOOM_MAX, vue.s));
  // La frise s'arrête à la fin de l'année en cours : rien à montrer au-delà
  vue.c = Math.max(MIN_AN, Math.min(ANNEE_EN_COURS + 1 - vue.s / 2, vue.c));
  vue.oy = Math.max(0, Math.min(oyMax, vue.oy));
}
// Importance choisie dans le panneau des familles : rien en dessous, quel que soit le zoom
function impChoisie() {
  const n = +reglages.impMin;
  return n >= 2 && n <= 5 ? n : 1;
}
function importanceMini() {
  const s = vue.s;
  const base = s > 4000 ? 5 : s > 800 ? 4 : s > 150 ? 3 : s > 30 ? 2 : 1;
  const ecart = reglages.densite === 'plus' ? -1 : reglages.densite === 'moins' ? 1 : 0;
  return Math.max(impChoisie(), Math.min(5, base + ecart));
}
const ECART_PAR_IMPORTANCE = [0, 30, 150, 800, 4000, 1e9];
function nomNiveau() {
  const s = vue.s;
  return s <= 2 ? 'Mois' : s <= 20 ? 'Année' : s <= 200 ? 'Décennie' : s <= 2000 ? 'Siècle' : s <= 20000 ? 'Millénaire' : 'Préhistoire';
}

/* ---------- Dessin ---------- */

const largeurs = new Map();
function largeurTexte(txt, police) {
  const k = police + '|' + txt;
  let w = largeurs.get(k);
  if (w == null) { ctx.font = police; w = ctx.measureText(txt).width; largeurs.set(k, w); }
  return w;
}
function police(poids, taille) { if (reglages.contraste) poids = Math.min(900, poids + 100); return poids + ' ' + taille + 'px system-ui, -apple-system, "Segoe UI", Roboto, sans-serif'; }

function demanderDessin() {
  if (dessinPrevu) return;
  dessinPrevu = true;
  requestAnimationFrame(dessiner);
}

// Siècles et millénaires en chiffres romains, décennies en « années 20 »
function romain(n) {
  let r = '';
  for (const [v, l] of [[1000, 'M'], [900, 'CM'], [500, 'D'], [400, 'CD'], [100, 'C'], [90, 'XC'], [50, 'L'], [40, 'XL'], [10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I']]) while (n >= v) { r += l; n -= v; }
  return r;
}
const ordinal = (n) => romain(n) + (n === 1 ? 'er' : 'e');
// Unité nommée sous une graduation : pas de 10 à 50 ans → la décennie, de 100 à 500 → le siècle…
const unite = (p) => (p < 10 ? 1 : p < 100 ? 10 : p < 1000 ? 100 : p < 10000 ? 1000 : p);
// Nom de la tranche qui commence en t et dure p ans (court : pour la bande du temps)
function nomTranche(t, p, court) {
  if (p === 10 && t >= 1000) return (court ? 'années ' : 'Années ') + (t >= 1910 && t < 2000 ? t % 100 : t);
  if (p === 100 || p === 1000) {
    const rang = t >= 0 ? t / p + 1 : -t / p;
    // court = 2 : la règle étroite du mode vertical, sans « s. » pour les siècles
    const mot = p === 100 ? (court === 2 ? '' : court ? ' s.' : ' siècle') : (court ? ' mill.' : ' millénaire');
    return ordinal(rang) + mot + (t < 0 ? (court ? ' av.' : ' av. J.-C.') : '');
  }
  return '';
}

function graduations() {
  const pas = [1 / 12, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000];
  const nbMax = Math.max(4, Math.floor(longueurUtile() / (VERTICAL ? 58 : 95)));
  const p = pas.find((v) => vue.s / v <= (v < 1 ? nbMax * 1.6 : nbMax)) || 50000;
  const debut = vue.c - vue.s / 2, liste = [];
  for (let t = Math.ceil(debut / p) * p; t <= debut + vue.s; t += p) {
    let n;
    if (p < 1) {
      const m = ((Math.round((t - Math.floor(t + 1e-6)) * 12) % 12) + 12) % 12;
      n = m === 0 ? formatAn(Math.round(t)) : MOIS_COURT[m];
    } else n = formatAn(Math.round(t));
    // k sert à alterner les bandes de temps : il ne change pas quand on glisse
    liste.push({ x: X(t), x2: X(t + p), k: Math.round(t / p), n, t: Math.round(t * 12) / 12, p, sous: nomTranche(Math.round(t), unite(p), true) });
  }
  return liste;
}

// Nombre de liens du nom choisi (pastille du haut « N liens · Nom »)
let nbLiensMemo = { id: null, n: 0, nb: -1 };
function nbLiensChoix() {
  if (!vue.choix || typeof liensOrdonnes !== 'function') return 0;
  const n = (donnees.liens || []).length;
  if (nbLiensMemo.id !== vue.choix || nbLiensMemo.n !== n) nbLiensMemo = { id: vue.choix, n, nb: liensOrdonnes(vue.choix).length };
  return nbLiensMemo.nb;
}

function dessiner(maintenant) {
  dessinerFrise(maintenant);
  dessinerBords(maintenant || performance.now());
  dessinerEclat(maintenant || performance.now());
  apresDessin();
}

// Arrivée d'un trajet vers une fiche liée : un cadre s'élargit et s'efface autour de son nom
let eclat = null;
const DUREE_ECLAT = 900;
function dessinerEclat(m) {
  if (!eclat) return;
  const k = (m - eclat.t0) / DUREE_ECLAT;
  if (k >= 1) { eclat = null; return; }
  const z = zonesTouche.find((x) => x.id === eclat.id);
  const f = z && donnees.fiches.find((x) => x.id === eclat.id);
  if (f) {
    const g = 3 + 9 * (1 - Math.pow(1 - k, 3));
    ctx.save();
    ctx.globalAlpha = 0.9 * (1 - k);
    ctx.strokeStyle = FAM[f.f].couleur;
    ctx.lineWidth = 2;
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(z.x - g, z.y - g, z.w + 2 * g, z.h + 2 * g, 4 + g); else ctx.rect(z.x - g, z.y - g, z.w + 2 * g, z.h + 2 * g);
    ctx.stroke();
    ctx.restore();
  }
  requestAnimationFrame(demanderDessin);
}

/* ---------- Bords : on voit quand on ne peut pas aller plus loin ---------- */

// Moment où chaque bord a été atteint : passé, aujourd'hui, première et dernière famille
const butees = { passe: -1e9, present: -1e9, haut: -1e9, bas: -1e9 };
const DUREE_BUTEE = 450;
let zoneBords = null, barreJusqua = 0, oyVu = 0;
function buter(cote) { butees[cote] = performance.now(); demanderDessin(); }
// Comme borner(), mais un bord s'éclaire si le déplacement voulait aller au-delà
// (seuils en pixels, pour qu'un doigt qui tremble n'allume rien)
function bornerEnSignalant(seuilAxe, seuilTravers) {
  const c = vue.c, oy = vue.oy;
  borner();
  const px = (vue.c - c) / vue.s * longueurUtile();
  if (px > seuilAxe) buter('passe'); else if (px < -seuilAxe) buter('present');
  if (oyMax > 0) { if (oy - vue.oy > seuilTravers) buter('bas'); else if (vue.oy - oy > seuilTravers) buter('haut'); }
  return { axe: Math.abs(px) > 0.01, travers: Math.abs(oy - vue.oy) > 0.01 };
}
// Rectangle du bord et sens du dégradé (du bord vers l'intérieur)
function rectBord(cote, z, L) {
  const fin = MARGE + longueurUtile();
  if (!z.vertical) return {
    passe: [0, z.h, L, z.b - z.h, 0, 0, L, 0],
    present: [fin - L, z.h, L, z.b - z.h, fin, 0, fin - L, 0],
    haut: [0, z.h, fin, L, 0, z.h, 0, z.h + L],
    bas: [0, z.b - L, fin, L, 0, z.b, 0, z.b - L],
  }[cote];
  return {
    passe: [z.g, 0, z.d - z.g, L, 0, 0, 0, L],
    present: [z.g, fin - L, z.d - z.g, L, 0, fin, 0, fin - L],
    haut: [z.g, 0, L, fin, z.g, 0, z.g + L, 0],
    bas: [z.d - L, 0, L, fin, z.d, 0, z.d - L, 0],
  }[cote];
}
// Barre de position entre les familles : où l'on est, sur quelle longueur
function rectBarre(z) {
  // Temps en bas : le rail des familles, à gauche, montre déjà où l'on est
  if (!z || oyMax <= 0 || !z.vertical) return null;
  const long = z.vertical ? z.d - z.g : z.b - z.h;
  const pouce = Math.max(28, long * long / (long + oyMax));
  const pos = (long - pouce) * Math.min(1, vue.oy / oyMax);
  return z.vertical ? { x: z.g + pos, y: 3, w: pouce, h: 3 } : { x: W - 6, y: z.h + pos, w: 3, h: pouce };
}
function dessinerBords(t) {
  const z = zoneBords;
  if (!z) return;
  let encore = false;
  ctx.save();
  for (const cote in butees) {
    const age = t - butees[cote];
    if (age < 0 || age > DUREE_BUTEE) continue;
    encore = true;
    const a = 1 - age / DUREE_BUTEE;
    const [x, y, w, h, ex, ey, ix, iy] = rectBord(cote, z, 26);
    const g = ctx.createLinearGradient(ex, ey, ix, iy);
    g.addColorStop(0, couleurs.encre); g.addColorStop(1, 'transparent');
    ctx.fillStyle = g; ctx.globalAlpha = 0.2 * a;
    ctx.fillRect(x, y, w, h);
    // Trait net sur le bord même
    ctx.globalAlpha = 0.55 * a; ctx.fillStyle = couleurs.encre;
    const [lx, ly, lw, lh] = rectBord(cote, z, 2);
    ctx.fillRect(lx, ly, lw, lh);
  }
  // La barre apparaît quand on passe d'une famille à l'autre, puis s'efface
  if (vue.oy !== oyVu) { oyVu = vue.oy; barreJusqua = t + 1200; }
  const r = t < barreJusqua && rectBarre(z);
  if (r) {
    ctx.globalAlpha = 0.45 * Math.min(1, (barreJusqua - t) / 300);
    ctx.fillStyle = couleurs.encre;
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(r.x, r.y, r.w, r.h, 1.5); else ctx.rect(r.x, r.y, r.w, r.h);
    ctx.fill();
    encore = true;
  }
  ctx.restore();
  if (encore) demanderDessin();
}
// Toucher la barre pendant qu'elle est visible ramène à la première famille
function toucheBarre(x, y) {
  const z = zoneBords;
  if (!z || performance.now() > barreJusqua - 150 || performance.now() - elanVu < 200 || !rectBarre(z)) return false;
  return z.vertical ? y < 26 && x > z.g && x < z.d : x > W - 28 && y > z.h && y < z.b;
}
let animHaut = 0;
function remonter() {
  cancelAnimationFrame(animHaut);
  const oy0 = vue.oy, t0 = performance.now();
  const pas = (m) => {
    const k = calme() ? 1 : Math.min(1, (m - t0) / 320);
    vue.oy = oy0 * Math.pow(1 - k, 3);
    dessiner(m);
    if (k < 1) animHaut = requestAnimationFrame(pas); else memoriserVue();
  };
  animHaut = requestAnimationFrame(pas);
}
/* ---------- Rail des familles : où l'on est, et une famille seule d'un appui ---------- */

let zonesRail = null;
const LARGEUR_RAIL = 22;
// Gaucher : le rail passe sur le bord droit
const surRail = (x) => (reglages.gaucher ? x >= W - LARGEUR_RAIL : x <= LARGEUR_RAIL);
function dessinerRail(sections, courante, haut, bas) {
  zonesRail = null;
  const L = bas - haut;
  if (reglages.melange || modeLiens || L < 150) return;
  const MINI = 12, GAP = 2;
  const taille = new Map(sections.map((sc) => [sc.fam.id, sc.bas - sc.haut]));
  const total = sections.reduce((t, sc) => t + sc.bas - sc.haut, 0) || 1;
  const libre = L - FAMILLES.length * (MINI + GAP);
  const masquees = new Set(reglages.masquees);
  zonesRail = [];
  let yy = haut;
  ctx.save();
  for (const fam of FAMILLES) {
    const h = MINI + Math.max(0, libre) * (taille.get(fam.id) || 0) / total;
    const ici = fam === courante, cachee = masquees.has(fam.id);
    ctx.fillStyle = fam.couleur;
    ctx.globalAlpha = cachee ? 0.22 : ici ? 1 : 0.7;
    const lr = ici ? 7 : 4;
    ctx.fillRect(reglages.gaucher ? W - lr : 0, yy + GAP / 2, lr, h);
    zonesRail.push({ id: fam.id, haut: yy, bas: yy + h + GAP });
    yy += h + GAP;
  }
  ctx.restore();
}
function appuiRail(x, y) {
  if (!zonesRail || VERTICAL || !surRail(x)) return false;
  const z = zonesRail.find((q) => y >= q.haut && y < q.bas);
  if (!z) return false;
  familleSeule(z.id);
  return true;
}
// Un appui : cette famille seule. Le même appui encore : on retrouve ce qu'on avait avant.
// Les familles épinglées restent affichées : l'épingle garde une famille quoi qu'on fasse.
function familleSeule(id) {
  const epi = epingleesActives();
  const gardees = (x) => FAMILLES.filter((f) => f.id !== x && !epi.includes(f.id)).map((f) => f.id);
  // Masquées exactement comme « cette famille seule » (épinglées mises à part)
  const estSeule = (x, m) => { const g = gardees(x); return g.length > 0 && m.length === g.length && g.every((y) => m.includes(y)); };
  const actuelle = FAMILLES.map((f) => f.id).find((x) => estSeule(x, reglages.masquees)) || null;
  if (actuelle === id) {
    reglages.masquees = (reglages.avantSeule || []).filter((x) => FAM[x]);
    if (estSeule(id, reglages.masquees)) reglages.masquees = [];
    delete reglages.avantSeule;
    message('Toutes les familles');
  } else {
    if (!actuelle) reglages.avantSeule = reglages.masquees.slice();
    reglages.masquees = gardees(id);
    // Si toutes ses sous-catégories étaient masquées, rien n'apparaîtrait
    const rubs = new Set(donnees.fiches.filter((f) => f.f === id && f.r).map((f) => f.r));
    if (rubs.size && [...rubs].every((r) => reglages.rubMasquees.includes(r))) reglages.rubMasquees = reglages.rubMasquees.filter((r) => !rubs.has(r));
    // Le bandeau du haut dit déjà ce qui est affiché : le message dit seulement comment revenir
    message('Touchez encore la couleur pour tout revoir');
  }
  vue.oy = 0;
  sauvegarder(); demanderDessin();
  // Une famille seule : la frise montre sa période ; tout revoir : on retrouve la vue d'avant
  if (actuelle === id) { if (vueAvantSeule) allerVers(vueAvantSeule.c, vueAvantSeule.s); vueAvantSeule = null; }
  else { const avant = { c: vue.c, s: vue.s }; if (cadrerSelection(id) && !actuelle) vueAvantSeule = avant; }
}

/* ---------- Cadrage : après un choix de familles, la frise montre la période des fiches gardées ---------- */

let vueAvantSeule = null, animCadre = 0;
// Fiches gardées par les filtres, toutes importances et toutes dates
function fichesSelection() {
  const masquees = new Set(reglages.masquees), rubMasquees = new Set(reglages.rubMasquees);
  const t = themeActif();
  return donnees.fiches.filter((f) => FAM[f.f] && !masquees.has(f.f) && !(f.p && reglages.sansPersonnages) && !(f.r && rubMasquees.has(f.r)) && f.i >= impChoisie() && (!t || dansTheme(t, f)));
}
// Période où se trouvent 80 % des fiches : quelques fiches très anciennes n'écrasent pas le reste
function periodeSelection(liste) {
  if (!liste.length) return null;
  const debuts = liste.map((f) => f.a).sort((p, q) => p - q);
  const fins = liste.map((f) => f.b != null ? f.b : f.a).sort((p, q) => p - q);
  const n = liste.length, coupe = n >= 10 ? Math.floor(n * 0.1) : 0;
  const debut = debuts[coupe], fin = Math.min(fins[n - 1 - coupe], ANNEE_EN_COURS + 1);
  return fin > debut ? { debut, fin } : { debut: debut - 5, fin: debut + 5 };
}
// Renvoie vrai si la frise a bougé
// seule : cadrer sur cette famille seulement (les familles épinglées ne comptent pas)
function cadrerSelection(seule) {
  const liste = fichesSelection().filter((f) => !seule || f.f === seule);
  const p = periodeSelection(liste);
  if (!p) return false;
  const c = (p.debut + p.fin) / 2;
  let s = Math.max(10, (p.fin - p.debut) * 1.12);
  // Plus la vue est large, moins on montre de fiches (seules les plus importantes) :
  // on resserre un peu tant que trop peu de noms apparaîtraient hors du ruban des vies
  const couloirs = liste.filter((f) => !dansRuban(f));
  const voulu = Math.min(8, couloirs.length), sVue = vue.s;
  for (let k = 0; k < 12 && s > 10; k++) {
    vue.s = s;
    const iMin = importanceMini();
    const n = couloirs.filter((f) => f.i >= iMin && f.a >= c - s / 2 && f.a <= c + s / 2).length;
    if (n >= voulu) break;
    s *= 0.8;
  }
  vue.s = sVue;
  // Déjà bien cadré : la plupart des fiches à l'écran, sans être perdues dans une vue trop large
  const g = vue.c - vue.s / 2, d = vue.c + vue.s / 2;
  const aLEcran = liste.filter((f) => f.a >= g && f.a <= d).length;
  if (aLEcran >= liste.length * 0.7 && vue.s <= s * 2) { montrerTheme(); return false; }
  allerVers(c, s, montrerTheme);
  return true;
}
function allerVers(c1, s1, apres, sansRetour) {
  if (!sansRetour) noterSaut(c1, s1);
  cancelAnimationFrame(animCadre); cancelAnimationFrame(animZoom);
  ancre = null;
  const s0 = vue.s, c0 = vue.c, t0 = performance.now();
  const duree = calme() ? 0 : 420;
  const pas = (m) => {
    const k = duree ? Math.min(1, (m - t0) / duree) : 1, e = 1 - Math.pow(1 - k, 3);
    vue.s = Math.exp(Math.log(s0) + (Math.log(Math.max(0.6, s1)) - Math.log(s0)) * e);
    vue.c = c0 + (c1 - c0) * e;
    borner();
    dessiner(m);
    if (k < 1) animCadre = requestAnimationFrame(pas); else { if (apres) apres(); memoriserVue(); }
  };
  animCadre = requestAnimationFrame(pas);
}
// Un thème pâlit le reste sans le masquer : si aucune de ses fiches n'est à l'écran, on descend jusqu'à la première
function montrerTheme() {
  const t = themeActif();
  if (!t || VERTICAL) return;
  const parId = new Map(donnees.fiches.map((f) => [f.id, f]));
  const visible = () => zonesTouche.some((z) => !z.ruban && z.x + z.w > 0 && z.x < W && z.y + z.h > zHaut() && z.y < zBas() - 20 && parId.has(z.id) && dansTheme(t, parId.get(z.id)));
  const depart = vue.oy;
  dessiner(performance.now());
  for (let oy = 0; !visible(); oy += H / 3) {
    if (oy > oyMax) { vue.oy = depart; break; }
    vue.oy = oy; borner(); dessiner(performance.now());
  }
  demanderDessin();
}
// Panneau des familles : on retient le choix à l'ouverture, on cadre une seule fois à la fermeture
const signatureFiltres = () => JSON.stringify([reglages.masquees.slice().sort(), reglages.rubMasquees.slice().sort(), !!reglages.sansPersonnages, reglages.themeFiches || '', impChoisie()]);
let filtresALOuverture = null;
function apresPanneauFamilles() {
  const avant = filtresALOuverture;
  filtresALOuverture = null;
  if (avant == null || avant === signatureFiltres()) return;
  // Tout réaffiché, sans thème : rien à cadrer
  if (!reglages.masquees.length && !reglages.rubMasquees.length && !reglages.sansPersonnages && !themeActif()) return;
  vueAvantSeule = null;
  if (!themeActif()) vue.oy = 0;
  cadrerSelection();
}

/* ---------- Familles épinglées : gardées au-dessus du ruban, quoi qu'on fasse défiler ---------- */

const MAX_EPINGLEES = 3;
// Familles épinglées (sans les sous-catégories ni les thèmes) : temps en bas et familles séparées seulement
const epingleesActives = () => VERTICAL || reglages.melange ? [] : reglages.epinglees.filter((x) => FAM[x]);
const estEpinglee = (id) => !VERTICAL && !reglages.melange && !modeLiens && reglages.epinglees.includes(id);
// Une épingle est une famille (son id), une sous-catégorie (« r:Peintres ») ou un thème (« t:guerre »)
function infoEpingle(cle) {
  if (FAM[cle]) return { id: cle, nom: FAM[cle].nom, couleur: FAM[cle].couleur, famId: cle, test: (f) => f.f === cle };
  if (cle.startsWith('r:')) {
    const r = cle.slice(2), f0 = donnees.fiches.find((f) => f.r === r);
    if (!f0 || !FAM[f0.f]) return null;
    return { id: cle, nom: r, couleur: FAM[f0.f].couleur, famId: f0.f, rub: r, test: (f) => f.r === r };
  }
  if (cle.startsWith('t:')) {
    const t = THEMES.find((x) => x.id === cle.slice(2));
    if (!t) return null;
    // Un regroupement garde la couleur de sa famille ; un thème transversal prend l'encre
    return { id: cle, nom: t.nom, couleur: t.fam && FAM[t.fam] ? FAM[t.fam].couleur : null, famId: t.fam || null, theme: t, test: (f) => dansTheme(t, f) };
  }
  return null;
}
// Épingles dessinées dans la bande du bas, dans l'ordre où elles ont été posées
const epinglesDessin = () => VERTICAL || reglages.melange || modeLiens ? [] : reglages.epinglees.map(infoEpingle).filter(Boolean);
// Ce qu'une épingle doit voir : sa famille, sa sous-catégorie, ou les sous-catégories et familles du thème
function reafficherPour(info) {
  const dedans = donnees.fiches.filter(info.test);
  const rubs = new Set(dedans.map((f) => f.r)), fams = new Set(dedans.map((f) => f.f));
  reglages.rubMasquees = reglages.rubMasquees.filter((r) => !rubs.has(r));
  reglages.masquees = reglages.masquees.filter((id) => !fams.has(id));
}
function basculerEpingle(cle) {
  const info = infoEpingle(cle);
  if (!info) return;
  if (reglages.epinglees.includes(cle)) {
    reglages.epinglees = reglages.epinglees.filter((x) => x !== cle);
    message(info.nom + ' : épingle retirée');
  } else if (reglages.epinglees.length >= MAX_EPINGLEES) {
    message(MAX_EPINGLEES + ' épingles au plus : retirez-en une');
    return false;
  } else {
    reglages.epinglees = reglages.epinglees.concat(cle);
    // Épinglée mais masquée, elle n'apparaîtrait pas : on la réaffiche
    reglages.melange = false;
    reafficherPour(info);
    message(VERTICAL ? info.nom + ' épinglée · visible avec le temps en bas' : info.nom + ' épinglée en bas');
  }
  sauvegarder(); demanderDessin();
  return true;
}
// Noms des familles dessinés (pastilles) : un appui long y épingle ou libère la famille
let zonesNomsFam = [], zonesPoints = [], zonesVides = [];
// Fiches posées dans la bande des épingles : le ruban des vies ne les redessine pas
let prisesEpingles = new Set();

function dessinerFrise(maintenant) {
  dessinPrevu = false;
  majRepere();
  const t = maintenant || performance.now();
  const viseAlpha = reglages.nomsToujours || t < vue.nomsJusqua ? 1 : 0;
  vue.alphaNoms += (viseAlpha - vue.alphaNoms) * 0.18;
  if (Math.abs(viseAlpha - vue.alphaNoms) > 0.01) demanderDessin(); else vue.alphaNoms = viseAlpha;

  const naissance = /^-?\d{1,4}$/.test(reglages.naissance) ? +reglages.naissance : null;
  HAUT_VIE = naissance != null ? 18 : 0;
  if (VERTICAL) { placerBoutonsZoom(null); dessinerVertical(naissance); dessinerRepereQuiz(); return; }
  const EP = epH();
  // Espacement des lignes de noms : serré, normal ou aéré
  const PAS = { serre: 21, aere: 30 }[reglages.espacement] || 24;
  HAUT_T = ANNEES_HAUT ? BANDE + EP : 0;
  const basBande = yBande(), hautZone = HAUT_T + HAUT_VIE, basZone = ANNEES_HAUT ? H : basBande - EP;

  ctx.fillStyle = couleurs.fond;
  ctx.fillRect(0, 0, W, H);

  const grads = graduations();
  dessinerBandesTemps(grads, false, 0, W, hautZone, basZone);
  dessinerCourants(false, hautZone, basZone);

  const choisie = vue.choix ? donnees.fiches.find((f) => f.id === vue.choix) : null;
  let corA = 0, corB = 0;
  if ((vue.couloir || modeLiens) && choisie) {
    corA = finT(choisie) != null ? choisie.a : choisie.a - 0.5;
    corB = finT(choisie) != null ? finT(choisie) : choisie.a + 0.5;
    const x0 = Math.max(-2, X(corA)), x1 = Math.min(W + 2, X(corB));
    ctx.fillStyle = FAM[choisie.f].couleur + '1F';
    ctx.fillRect(x0, hautZone, Math.max(3, x1 - x0), basZone - hautZone);
    ctx.fillStyle = FAM[choisie.f].couleur;
    ctx.fillRect(x0, hautZone, 1, basZone - hautZone);
    ctx.fillRect(Math.max(x0 + 2, x1 - 1), hautZone, 1, basZone - hautZone);
  }

  // Couloirs des familles : on range les fiches visibles en lignes sans chevauchement
  const iMin = importanceMini();
  // Une fiche ouverte monte du bas : le ruban se pose au-dessus d'elle, pour garder les vies en vue
  const basRuban = Math.max(hautZone + 140, Math.min(basZone, basFeuille(), basBarreLiens()));
  // Au-dessus d'une feuille, la place est comptée : le ruban en prend au moins les trois cinquièmes
  // Seulement pour ce qui parle de personnes (fiche, résumé d'une période, lien) : le guide, les familles ou Apprendre gardent le ruban tel quel
  const avecVies = feuilleType === 'fiche' || feuilleType === 'periode' || feuilleType === 'lien';
  const part = avecVies && basRuban < basZone && niveauFeuille !== 'reduit' ? Math.max(0.6, partVies()) : partVies();
  const hautVies = rubanActif() ? Math.max(POIGNEE_VIES, Math.round((basRuban - hautZone) * part)) : 0;
  const basCouloirs = basRuban - hautVies;
  const rubMasquees = new Set(reglages.rubMasquees);
  zonesTouche = [];
  placesFiches = new Map();
  zonesNomsFam = [];
  zonesPoints = [];
  zonesVides = [];
  const style = reglages.etiquette || 'trait';
  const pad = style === 'trait' ? 0 : 6;
  // Range les fiches d'une famille en lignes sans chevauchement, à partir de y ;
  // dessine (et rend touchables) celles qui tombent entre haut et bas. Rend le nombre de lignes.
  // Comme une carte : au-delà de « limite » lignes, les fiches les moins importantes perdent leur nom
  // et deviennent des points sur une ligne fine ; un appui sur cette ligne zoome.
  const poserFamille = (visibles, y, haut, bas, dessin, limite = Infinity) => {
    const lignes = [], points = [];
    const lies = liesAuChoix();
    const rang = (f) => (f.id === vue.choix ? 9 : lies.has(f.id) ? 8 : f.i);
    const ordre = limite < Infinity ? visibles.slice().sort((p, q) => rang(q) - rang(p) || p.a - q.a) : visibles;
    for (const f of ordre) {
      const coul = FAM[f.f].couleur;
      const x0 = X(f.a);
      const barre = finT(f) != null && X(finT(f)) - x0 > 4;
      const xs = barre ? Math.max(-4, x0) : x0 - 3;
      const lb = barre ? Math.min(W + 4, X(finT(f))) - xs : 0;
      const pol = police(f.i >= 5 ? 700 : f.i >= 4 ? 600 : 500, 12);
      const dv = datesVie(f);
      const dw = dv ? largeurTexte(dv, POLICE_DATES) + 6 : 0;
      const pk = pictoDe(f) ? LARGEUR_PICTO : 0;
      // Drapeaux seulement quand on est assez près (une vingtaine d'années à l'écran) : sinon ils encombrent
      const dr = vue.s <= 20 || f.id === vue.choix ? drapeauxDe(f) : '';
      const nomAff = dr ? f.n + ' ' + dr : f.n;
      const tw = largeurTexte(nomAff, pol) + pk;
      // Position du nom par rapport au début de la fiche
      let tx = barre ? Math.max(0, 8 - xs) + pad : (style === 'trait' ? 0 : 9);
      let dansBarre = false;
      if (style === 'plein' && barre) {
        if (tx + tw + dw + 6 <= lb) dansBarre = true; else tx = lb + 6;
      }
      // Près du bord droit, le nom d'un point passe à gauche du point
      // S'il ne tient pas non plus à gauche, il se cale contre le bord droit de l'écran au lieu d'être coupé
      if (!barre && xs + tx + tw + dw + 10 > W) {
        const long = tw + dw + 6 + pad;
        tx = xs - long >= 2 ? -long : Math.max(2, W - 8 - long) - xs;
      }
      // Nom d'une barre qui dépasse à droite : il recule pour rester entier
      if (barre && !dansBarre && xs + tx + tw + dw + 8 > W) tx = Math.max(2, W - 8 - tw - dw) - xs;
      const debutPris = xs + Math.min(0, tx - pad);
      const fin = xs + Math.max(lb, tx + tw + dw + 10 + pad);
      // Première ligne où la place est libre (intervalles déjà pris par ligne)
      // Un nom qui devrait être déplacé loin de sa date (date hors de l'écran) reste un point
      if (limite < Infinity && !barre && (x0 < 0 || x0 > W - RESERVE - MARGE) && f.id !== vue.choix) { points.push(f); continue; }
      let r = lignes.findIndex((pris) => pris.every(([d, e]) => e + 4 < debutPris || fin + 4 < d));
      if (r < 0) {
        if (lignes.length >= limite) { points.push(f); continue; }
        lignes.push([]); r = lignes.length - 1;
      }
      lignes[r].push([debutPris, fin]);
      const yy = y + r * PAS;
      const dedans = !vue.couloir || !choisie || ((finT(f) != null ? finT(f) : f.a) >= corA && f.a <= corB);
      ctx.globalAlpha = (dedans ? 1 : 0.18) * attenuation(f) * alphaTheme(f);
      // Dans le bloc épinglé, seulement les lignes entières : pas de noms coupés à mi-hauteur
      const vu = dessin === 'entier' ? yy >= haut && yy + 20 <= bas : yy > haut - PAS && yy < bas + 4;
      if (dessin && vu) {
        const tX = xs + tx;
        let encreNom = couleurs.encre, encreDates = couleurs.gris, base = yy + 11;
        if (style === 'trait') {
          ctx.fillStyle = coul;
          if (barre) ctx.fillRect(xs, yy + 15, lb, 3);
          else ctx.fillRect(x0 - 3, yy + 13, 6, 6);
        } else if (style === 'teinte') {
          const g = Math.min(barre ? xs : x0 - 4, tX - pad), d = Math.max(barre ? xs + lb : x0 + 4, tX + tw + dw + pad);
          ctx.fillStyle = coul + '26';
          rectArrondi(g, yy - 3, d - g, 22, 5);
          ctx.fillStyle = coul;
          if (barre) ctx.fillRect(xs, yy + 16, lb, 3);
          else ctx.fillRect(x0 - 3, yy + 5, 6, 6);
          base = yy + 12;
        } else {
          ctx.fillStyle = coul;
          if (barre) rectArrondi(xs, yy - 1, Math.max(4, lb), 19, 4);
          else { ctx.beginPath(); ctx.arc(x0, yy + 8, 4.5, 0, Math.PI * 2); ctx.fill(); }
          base = yy + 12;
          if (dansBarre) { encreNom = '#FFFFFF'; encreDates = 'rgba(255,255,255,.82)'; }
        }
        if (pk) dessinerPicto(f, tX, base, dansBarre ? '#FFFFFF' : coul);
        ctx.fillStyle = encreNom;
        ctx.font = pol;
        ctx.fillText(nomAff, tX + pk, base);
        if (dv) { ctx.fillStyle = encreDates; ctx.font = POLICE_DATES; ctx.fillText(dv, tX + tw + 6, base); }
        if (f.id === vue.choix) { ctx.fillStyle = dansBarre ? '#FFFFFF' : coul; ctx.fillRect(tX, base + 2, tw, 2); }
      }
      ctx.globalAlpha = 1;
      if (dessin) placesFiches.set(f.id, { x: debutPris - 6, y: yy - 4, w: fin - debutPris + 4, h: 26 });
      if (dessin && vu && yy < bas - 4) { const zy = Math.max(haut, yy - 4); zonesTouche.push({ x: debutPris - 6, y: zy, w: fin - debutPris + 4, h: Math.min(yy + 22, bas) - zy, id: f.id }); }
    }
    if (!points.length) return lignes.length;
    // Ligne des points : les fiches sans nom, à leur date
    const yp = y + lignes.length * PAS + 2;
    const vuP = dessin === 'entier' ? yp >= haut && yp + 10 <= bas : yp > haut - 12 && yp < bas;
    if (dessin && vuP) {
      ctx.globalAlpha = 0.55;
      for (const f of points) {
        ctx.fillStyle = FAM[f.f].couleur;
        const x0 = X(f.a), x1 = finT(f) != null ? X(finT(f)) : x0;
        if (x1 - x0 > 4) ctx.fillRect(Math.max(-4, x0), yp + 3, Math.min(W + 4, x1) - Math.max(-4, x0), 2);
        ctx.beginPath(); ctx.arc(x0, yp + 4, 2.5, 0, Math.PI * 2); ctx.fill();
      }
      // Un point seul ne dit rien : « +N » annonce les noms qui n'ont pas trouvé de place (un appui zoome)
      const xg = Math.min(...points.map((f) => X(f.a))), xd = Math.max(...points.map((f) => X(finT(f) != null ? finT(f) : f.a)));
      const t = '+' + points.length;
      ctx.globalAlpha = 1; ctx.font = police(600, 10.5); ctx.fillStyle = couleurs.gris;
      const tw = largeurTexte(t, police(600, 10.5));
      ctx.fillText(t, xd + 6 + tw < W - 4 ? Math.max(16, xd + 6) : Math.max(16, xg - 6 - tw), yp + 8);
      ctx.globalAlpha = 1;
      zonesPoints.push({ y: Math.max(haut, yp - 6), h: 20, x0: Math.min(...points.map((f) => X(f.a))) - 12, x1: Math.max(...points.map((f) => X(finT(f) != null ? finT(f) : f.a))) + 12 });
    }
    return lignes.length + 0.5;
  };

  const groupes = groupesVisibles(iMin, (f) => X(finT(f) != null ? finT(f) : f.a) > -10 && X(f.a) < W + 10);
  // Lignes de noms par famille : ce qui tient à l'écran, partagé entre les familles qui ont des fiches
  const lignesEcran = Math.max(3, Math.floor((basCouloirs - hautZone - 30) / PAS));
  const nbAvec = Math.max(1, groupes.filter((g) => g.fiches.length).length);
  const lignesBase = { moins: 2, plus: 5 }[reglages.densite] || 3;
  // Mode Liens : toutes les fiches liées gardent leur nom
  const limite = modeLiens ? Infinity : nbAvec === 1 ? lignesEcran : Math.max(lignesBase, Math.floor(lignesEcran / nbAvec));
  // Épingles (familles, sous-catégories, thèmes) : leur hauteur se mesure d'abord, elles se posent juste au-dessus du ruban.
  // Une fiche ne s'affiche qu'une fois : prise par la première épingle qui la veut, elle quitte les couloirs qui défilent.
  // Elles ne prennent jamais plus de la moitié de la place des couloirs.
  // Une sous-catégorie ou un thème épinglé garde aussi ses vies (peintres, écrivains…) : elles quittent alors le ruban.
  const prises = new Set(), famillesEp = new Set();
  const toutes = groupes.flatMap((g) => g.fiches);
  const epis = epinglesDessin();
  const fichesEtVies = epis.some((e) => !FAM[e.id]) ? toutes.concat(groupesVisibles(iMin, (f) => X(finT(f) != null ? finT(f) : f.a) > -10 && X(f.a) < W + 10, true).flatMap((g) => g.fiches)) : toutes;
  const epinglees = epis.map((e) => {
    const fiches = (FAM[e.id] ? toutes : fichesEtVies).filter((f) => !prises.has(f.id) && e.test(f)).sort((p, q) => p.a - q.a);
    for (const f of fiches) prises.add(f.id);
    if (FAM[e.id]) famillesEp.add(e.id);
    return { fam: e, fiches, n: poserFamille(fiches, 0, 0, 0, false, limite) };
  });
  prisesEpingles = prises;
  // Chacune garde sa hauteur si tout tient ; sinon la place se partage, sans qu'une famille en cache une autre
  const placeEp = Math.round((basCouloirs - hautZone) * 0.5) - 8;
  let resteEp = placeEp, aPartager = epinglees.slice().sort((p, q) => p.n - q.n);
  for (const g of epinglees) g.h = Math.max(1, g.n) * PAS + 26;
  while (aPartager.length) {
    const part = resteEp / aPartager.length;
    const g = aPartager.shift();
    if (g.h > part) { g.h = Math.max(48, Math.floor(part)); for (const o of aPartager) o.h = Math.max(48, Math.floor(part)); break; }
    resteEp -= g.h;
  }
  const hautEpingle = epinglees.length ? 8 + epinglees.reduce((t, g) => t + g.h, 0) : 0;
  const basDefile = basCouloirs - hautEpingle;

  const nomsFamilles = [];
  const sections = [];
  let y = hautZone + 24 - vue.oy;
  ctx.save();
  ctx.beginPath(); ctx.rect(0, hautZone, W, basDefile - hautZone); ctx.clip();
  ctx.textBaseline = 'alphabetic';
  for (const { fam, fiches: tout } of groupes) {
    if (fam && famillesEp.has(fam.id)) continue;
    const visibles = prises.size ? tout.filter((f) => !prises.has(f.id)) : tout;
    const yDebut = y;
    if (fam) nomsFamilles.push({ fam, y: y - 18 });
    const n = poserFamille(visibles, y, hautZone, basDefile, true, limite);
    // Une famille sans fiche à ce niveau ne prend presque pas de place
    if (n) y += n * PAS + 26; else if (fam) nomsFamilles.pop();
    if (fam && n) sections.push({ fam, haut: yDebut - 24, bas: y - 24 });
  }
  // Famille en haut de l'écran : son nom y reste accroché, poussé par la suivante qui arrive
  const iCourante = sections.reduce((k, sc, i) => (sc.haut <= hautZone + 24 ? i : k), 0);
  const courante = sections[iCourante] ? sections[iCourante].fam : null;
  let yAccroche = null;
  if (courante) {
    const n = nomsFamilles.find((x) => x.fam === courante);
    yAccroche = Math.max(hautZone + 4, n ? n.y : hautZone + 4);
    const suivante = sections[iCourante + 1] && nomsFamilles.find((x) => x.fam === sections[iCourante + 1].fam);
    if (suivante) yAccroche = Math.min(yAccroche, suivante.y - 20);
  }
  const pastille = (fam, yn, epi) => {
    const w = largeurTexte(fam.nom, police(700, 11)) + 14;
    ctx.fillStyle = couleurs.fond;
    ctx.beginPath(); ctx.roundRect ? ctx.roundRect(12, yn, w, 16, 8) : ctx.rect(12, yn, w, 16); ctx.fill();
    ctx.fillStyle = fam.couleur || couleurs.encre;
    ctx.fillText(fam.nom, 19, yn + 12);
    zonesNomsFam.push({ id: fam.id, x: 12, y: yn - 4, w, h: 24, epingle: !!epi });
  };
  ctx.font = police(700, 11);
  // Noms des autres familles : visibles en défilant, ou toujours si l'option est choisie
  if (vue.alphaNoms > 0.01) {
    ctx.globalAlpha = vue.alphaNoms;
    for (const { fam, y: yn } of nomsFamilles) {
      if (fam === courante || yn < hautZone - 16 || yn > basDefile) continue;
      pastille(fam, yn);
    }
    ctx.globalAlpha = 1;
  }
  if (courante && yAccroche > hautZone - 16) pastille(courante, yAccroche);
  ctx.restore();

  // Bloc des familles épinglées : fixe en hauteur, il suit le temps comme le reste
  if (hautEpingle) {
    ctx.save();
    ctx.beginPath(); ctx.rect(0, basDefile, W, hautEpingle); ctx.clip();
    ctx.fillStyle = couleurs.fond; ctx.fillRect(0, basDefile, W, hautEpingle);
    ctx.textBaseline = 'alphabetic';
    let haut = basDefile + 8;
    const nomsEp = [];
    for (const g of epinglees) {
      nomsEp.push({ fam: g.fam, y: haut + 6 });
      ctx.save();
      ctx.beginPath(); ctx.rect(0, haut, W, g.h - 2); ctx.clip();
      poserFamille(g.fiches, haut + 24, haut, haut + g.h - 2, 'entier', limite);
      // Rien à montrer : la bande dit pourquoi, au lieu de rester vide
      if (!g.n) {
        const rubs = g.fam.rub ? [g.fam.rub] : g.fam.famId && FAM[g.fam.id] ? rubsDeFamille(g.fam.famId) : [];
        const cachees = rubs.some((r) => rubMasquees.has(r));
        const txt = cachees ? 'Sous-catégories masquées · toucher pour les afficher' : 'Rien à cette époque';
        ctx.font = police(500, 12);
        ctx.fillStyle = couleurs.gris;
        ctx.fillText(txt, 19, haut + 36);
        if (cachees) zonesVides.push({ id: g.fam.famId, x: 0, y: haut + 20, w: largeurTexte(txt, police(500, 12)) + 38, h: 24 });
      }
      ctx.restore();
      haut += g.h;
    }
    ctx.font = police(700, 11);
    for (const { fam, y: yn } of nomsEp) {
      if (yn > basCouloirs) continue;
      pastille(fam, yn, true);
      // Petit trait plein devant le nom : épinglée
      ctx.fillStyle = fam.couleur || couleurs.encre; ctx.fillRect(4, yn + 3, 4, 10);
    }
    ctx.restore();
    ctx.fillStyle = couleurs.encre; ctx.globalAlpha = 0.16; ctx.fillRect(0, basDefile, W, 1); ctx.globalAlpha = 1;
  }
  dessinerRail(sections, courante, hautZone, basDefile);
  if (hautVies) dessinerRubanVies(basCouloirs, basRuban, iMin, choisie);
  else { zoneVies = null; placerBoutonsZoom(null); }
  // Après le ruban, pour relier aussi une vie du ruban à ses œuvres dans les couloirs
  dessinerLiens(hautZone, basRuban);
  oyMax = Math.max(0, (y + vue.oy) - basDefile + 10);
  if (vue.oy > oyMax) { vue.oy = oyMax; demanderDessin(); }
  zoneBords = { vertical: false, h: hautZone, b: basDefile };

  // Bande de votre vie, épinglée en haut
  if (naissance != null) {
    const yv = HAUT_T;
    ctx.fillStyle = couleurs.doux; ctx.fillRect(0, yv, W, HAUT_VIE);
    const x0 = Math.max(0, X(naissance)), x1 = Math.min(W, X(ANNEE_EN_COURS));
    if (x1 > x0) { ctx.fillStyle = couleurs.encre; ctx.fillRect(x0, yv + 7, x1 - x0, 4); }
    ctx.font = police(700, 10);
    for (let a = 0; naissance + a <= ANNEE_EN_COURS; a += 10) {
      const x = X(naissance + a);
      if (x < 2 || x > W - 40) continue;
      const txt = a ? a + ' ans' : 'naissance';
      const w = largeurTexte(txt, police(700, 10));
      ctx.fillStyle = couleurs.doux; ctx.fillRect(x - 1, yv + 2, w + 8, 14);
      ctx.fillStyle = couleurs.encre; ctx.fillText(txt, x + 3, yv + 13);
    }
  }

  if (EP) dessinerEpoques(false, ANNEES_HAUT ? BANDE : basZone, EP);

  // Bande du temps, en bas (ou en haut, au choix) ; les petits traits des dates touchent la frise
  const yTrait = ANNEES_HAUT ? basBande + BANDE - 8 : basBande, dyT = ANNEES_HAUT ? -5 : 0;
  ctx.fillStyle = couleurs.bande;
  ctx.fillRect(0, basBande, W, BANDE + BAS);
  const xAnnee = X(ANNEE_EN_COURS + 0.5);
  const anneeVisible = xAnnee > 70 && xAnnee < W - 10;
  ctx.fillStyle = couleurs.encre; ctx.globalAlpha = 0.3;
  ctx.fillRect(Math.round(X(ANNEE_EN_COURS + 1)), hautZone, 1, (ANNEES_HAUT ? H : basBande) - hautZone);
  ctx.globalAlpha = 1;
  ctx.fillStyle = couleurs.bandeEncre;
  ctx.font = police(600, 12.5);
  ctx.textAlign = 'center';
  // Sous les années, le nom de la décennie, du siècle ou du millénaire
  const avecSous = grads.some((g) => g.sous);
  const yNom = basBande + (avecSous ? 21 : 27) + dyT;
  for (const g of grads) {
    if (g.x < 84 || g.x > W - RESERVE - 14) continue;
    if (anneeVisible && Math.abs(g.x - xAnnee) < 44) continue;
    ctx.fillRect(Math.round(g.x), yTrait, 1, 8);
    ctx.fillText(g.n, g.x, yNom);
  }
  if (avecSous) {
    ctx.font = police(600, 10);
    ctx.globalAlpha = 0.55;
    for (const g of grads) {
      if (!g.sous || g.x < 84 || g.x > W - RESERVE - 14) continue;
      if (anneeVisible && Math.abs(g.x - xAnnee) < 44) continue;
      ctx.fillText(g.sous, g.x, basBande + 33 + dyT);
    }
    ctx.globalAlpha = 1;
  }
  if (anneeVisible && vue.s > 2) {
    ctx.font = police(800, 12.5);
    ctx.fillRect(Math.round(xAnnee), yTrait, 1, 8);
    ctx.fillText(String(ANNEE_EN_COURS), xAnnee, yNom);
  }
  ctx.textAlign = 'left';
  if (!rechercheOuverte) {
    // Période affichée, toujours visible ; un appui montre sa place dans le temps entier
    const periode = formatAn(anA(MARGE)) + '–' + formatAn(Math.min(anA(MARGE + longueurUtile()), ANNEE_EN_COURS));
    const polP = largeurTexte(periode, police(700, 11)) <= 72 ? police(700, 11) : police(700, 9.5);
    if (largeurTexte(periode, polP) <= 72) {
      ctx.font = polP; ctx.globalAlpha = 0.95;
      ctx.fillText(periode, 10, basBande + 18);
      ctx.font = police(700, 10); ctx.globalAlpha = 0.55;
      ctx.fillText(nomNiveau(), 10, basBande + 31);
    } else {
      ctx.globalAlpha = 0.6; ctx.font = police(700, 10.5);
      ctx.fillText(nomNiveau(), 10, basBande + 26);
    }
    ctx.globalAlpha = 1;
  }
  dessinerRepereQuiz();
}

// Haut de la feuille ouverte (fiche, familles…), dans la toile ; sans feuille : tout en bas
function basFeuille() {
  const el = document.getElementById('feuille');
  if (!el || !el.classList.contains('ouvert') || el.classList.contains('fenetre')) return Infinity;
  return (el.getBoundingClientRect().top - toileHaut) / ECH;
}
// Haut de la barre du mode Liens, dans la toile : les noms ne passent pas dessous
function basBarreLiens() {
  const el = document.getElementById('barre-liens');
  if (!modeLiens || !el || el.hidden) return Infinity;
  return (el.getBoundingClientRect().top - toileHaut) / ECH - 6;
}
// Pendant que la feuille monte ou descend, la frise suit
function suivreFeuille() {
  const t0 = performance.now();
  const pas = (m) => { dessiner(m); if (m - t0 < 450) requestAnimationFrame(pas); };
  requestAnimationFrame(pas);
}

// Le ruban : poignée, puis les périodes par famille, puis les vies
function dessinerRubanVies(haut, bas, iMin, choisie) {
  const PH = POIGNEE_VIES;
  zoneVies = { haut, bas, ph: PH };
  const masquees = new Set(reglages.masquees), rubMasquees = new Set(reglages.rubMasquees);
  // Assez de hauteur : un nom par ligne ; sinon des traits fins, et un cran de plus de fiches
  const nomme = partVies() >= 0.5 && bas - haut - PH >= 150;
  const seuil = nomme ? iMin : Math.max(impChoisie(), iMin - 1);
  const vus = donnees.fiches.filter((f) => FAM[f.f] && dansRuban(f) && !prisesEpingles.has(f.id) && !masquees.has(f.f) && !(f.r && rubMasquees.has(f.r)) &&
    !(f.p && reglages.sansPersonnages) && (f.i >= seuil || f.id === vue.choix || liesAuChoix().has(f.id)) && X(f.b != null ? f.b : f.a) > -10 && X(f.a) < W + 10 && !(quiz && quiz.cible === f.id));
  // La fiche choisie et ses fiches liées en haut du ruban, puis tout le reste par date de naissance :
  // l'importance décide seulement de qui apparaît
  const lies = liesAuChoix();
  const enAvant = (f) => f.id === vue.choix || lies.has(f.id);
  const parDate = (p, q) => (q.id === vue.choix) - (p.id === vue.choix) || p.a - q.a || q.i - p.i;
  // Une fiche choisie allume ce qui la traverse
  const ca = choisie ? choisie.a : null, cb = choisie ? (choisie.b != null ? choisie.b : choisie.a) : null;
  const allume = (f) => ca == null || lies.has(f.id) || (f.a <= cb && (f.b != null ? f.b : f.a) >= ca);
  const allumes = [];
  ctx.fillStyle = couleurs.fond;
  ctx.fillRect(0, haut, W, bas - haut);
  ctx.save();
  ctx.beginPath(); ctx.rect(0, haut + PH, W, bas - haut - PH); ctx.clip();
  ctx.textBaseline = 'alphabetic';
  const pas = nomme ? 20 : 5;
  const debutContenu = haut + PH + 6;
  let y = debutContenu - vue.oyV;
  // Les vies et périodes liées à la fiche choisie passent avant les deux groupes
  const reste = vus.filter((f) => !enAvant(f));
  // Les périodes se rangent par famille, dans l'ordre du rail, pour que la guerre d'Irak reste avec les Conflits
  // Les périodes passent avant les vies : moins nombreuses, elles ne se perdent pas sous des dizaines de noms
  const groupesRuban = [['', vus.filter(enAvant).sort(parDate)]]
    .concat(FAMILLES.map((fa) => [fa.nom, reste.filter((f) => !f.p && f.f === fa.id).sort(parDate), fa.couleur]))
    .concat([['Vies', reste.filter((f) => f.p).sort(parDate)]]);
  for (const [titre, liste, coulTitre] of groupesRuban) {
    if (!liste.length) continue;
    if (nomme && titre) {
      ctx.globalAlpha = 1; ctx.fillStyle = coulTitre || couleurs.gris; ctx.font = police(700, 10.5);
      ctx.fillText(titre, 10, y + 10);
      y += 18;
    }
    const lignes = [];
    for (const f of liste) {
      const x0 = X(f.a), x1 = X(f.b != null ? f.b : f.a);
      const xs = Math.max(-4, x0), xe = Math.min(W + 4, Math.max(x1, x0 + 3));
      let debut = xs, fin = xe, tx = 0, nomAff = '', pol = '', tw = 0, dv = '', dw = 0;
      if (nomme) {
        pol = police(f.i >= 5 ? 700 : f.i >= 4 ? 600 : 500, 11.5);
        const dr = drapeauxDe(f);
        nomAff = dr ? f.n + ' ' + dr : f.n;
        tw = largeurTexte(nomAff, pol);
        dv = datesVie(f); dw = dv ? largeurTexte(dv, POLICE_DATES) + 6 : 0;
        // Le nom reste à l'écran quand le début du trait en sort
        tx = Math.max(xs, 6);
        if (tx + tw + dw > W - 6) tx = Math.max(6, W - 6 - tw - dw);
        debut = Math.min(xs, tx); fin = Math.max(xe, tx + tw + dw + 8);
      }
      // Avec les noms, une vie par ligne pour lire de haut en bas ; en traits fins, on remplit les lignes
      let r = nomme ? -1 : lignes.findIndex((e) => e + 3 < debut);
      if (r < 0) { lignes.push(fin); r = lignes.length - 1; } else lignes[r] = fin;
      const yy = y + r * pas;
      if (yy < haut + PH - pas || yy > bas + 2) continue;
      const on = allume(f);
      if (on && ca != null && f.id !== vue.choix) allumes.push({ f, yy });
      ctx.globalAlpha = (on ? 1 : 0.2) * attenuation(f) * alphaTheme(f);
      ctx.fillStyle = FAM[f.f].couleur;
      if (nomme) {
        ctx.fillRect(xs, yy + 14, xe - xs, 2.5);
        ctx.fillStyle = couleurs.encre; ctx.font = pol;
        ctx.fillText(nomAff, tx, yy + 11);
        if (dv) { ctx.fillStyle = couleurs.gris; ctx.font = POLICE_DATES; ctx.fillText(dv, tx + tw + 6, yy + 11); }
        if (f.id === vue.choix) { ctx.fillStyle = FAM[f.f].couleur; ctx.fillRect(tx, yy + 13, tw, 2); }
        zonesTouche.push({ x: debut - 4, y: yy - 3, w: fin - debut + 6, h: pas, id: f.id, ruban: true });
      } else {
        ctx.fillRect(xs, yy, xe - xs, f.id === vue.choix ? 4 : 3);
        zonesTouche.push({ x: xs, y: yy - 1, w: xe - xs, h: pas, id: f.id, ruban: true });
      }
    }
    y += lignes.length * pas + (nomme ? 8 : 7);
  }
  ctx.globalAlpha = 1;
  oyVMax = Math.max(0, y + vue.oyV - debutContenu - (bas - debutContenu) + 6);
  if (vue.oyV > oyVMax) { vue.oyV = oyVMax; demanderDessin(); }
  // Traits fins et fiche choisie : un repère, et les noms les plus importants de ce qui la traverse
  if (!nomme && ca != null) {
    const coul = FAM[choisie.f].couleur;
    const xa = X(ca), xb = X(cb);
    ctx.fillStyle = coul;
    if (xb - xa < 3) ctx.fillRect(Math.round(xa) - 1, haut + PH, 2, bas - haut - PH);
    else { ctx.globalAlpha = 0.1; ctx.fillRect(xa, haut + PH, xb - xa, bas - haut - PH); ctx.globalAlpha = 1; }
    const tete = allumes.slice().sort((p, q) => lies.has(q.f.id) - lies.has(p.f.id) || q.f.i - p.f.i || p.f.a - q.f.a).slice(0, 5);
    // Les boutons de zoom occupent le bord droit : les noms se placent à côté du repère, du côté où ils tiennent
    const large = Math.max(40, ...tete.map(({ f }) => largeurTexte(f.n, police(600, 11.5)))) + 12;
    const droite = Math.max(xb, 0) + 8, gauche = Math.min(xa, W - 62) - 8;
    let aGauche = xa > W / 2, xl = aGauche ? gauche : droite;
    if (!aGauche && droite + large > W - 62) { aGauche = gauche - large > 0; xl = aGauche ? gauche : 8; }
    else if (aGauche && gauche - large < 0) { aGauche = droite + large > W - 62; xl = aGauche ? gauche : droite; }
    if (aGauche && xl - large < 0) { aGauche = false; xl = 8; }
    ctx.textAlign = aGauche ? 'right' : 'left';
    ctx.font = police(600, 11.5);
    let yl = debutContenu + 2;
    for (const { f } of tete) {
      const w = largeurTexte(f.n, police(600, 11.5));
      const g = aGauche ? xl - w - 4 : xl - 4;
      ctx.fillStyle = couleurs.fond; ctx.fillRect(g, yl - 1, w + 8, 16);
      ctx.fillStyle = FAM[f.f].couleur; ctx.fillText(f.n, xl, yl + 11);
      zonesTouche.push({ x: g, y: yl - 1, w: w + 8, h: 16, id: f.id, ruban: true });
      yl += 16;
    }
    if (allumes.length > tete.length) {
      const t = '+ ' + (allumes.length - tete.length);
      const w = largeurTexte(t, police(500, 11));
      ctx.font = police(500, 11);
      ctx.fillStyle = couleurs.fond; ctx.fillRect(aGauche ? xl - w - 4 : xl - 4, yl - 1, w + 8, 16);
      ctx.fillStyle = couleurs.gris; ctx.fillText(t, xl, yl + 11);
    }
    ctx.textAlign = 'left';
  }
  ctx.restore();
  // Poignée : on la tire pour agrandir le ruban, un appui passe des traits aux noms
  ctx.fillStyle = couleurs.fond; ctx.fillRect(0, haut, W, PH);
  ctx.fillStyle = couleurs.encre; ctx.globalAlpha = 0.16; ctx.fillRect(0, haut, W, 1);
  ctx.globalAlpha = 0.45; ctx.fillStyle = couleurs.gris;
  // La poignée se met au milieu de la place laissée entre le titre et les boutons
  ctx.font = police(700, 10.5);
  const titreVies = 'Vies et périodes · ' + vus.length.toLocaleString('fr-FR');
  const largTitre = largeurTexte(titreVies, ctx.font), gaucher = !!reglages.gaucher;
  const boite = document.body.classList.contains('zoom-ruban') ? document.getElementById('zoom').getBoundingClientRect() : null;
  const avecBoite = boite && boite.width;
  // Gaucher : les boutons à gauche, le titre à droite
  const gaucheLibre = gaucher ? (avecBoite ? boite.right / ECH + 8 : 0) : 10 + largTitre + 8;
  const droiteLibre = gaucher ? W - 10 - largTitre - 8 : avecBoite ? boite.left / ECH - 8 : W;
  // Pas assez de place (petit écran, tous les boutons) : la poignée se fait plus courte
  const libre = droiteLibre - gaucheLibre;
  const lp = Math.max(16, Math.min(36, libre - 8));
  if (libre >= 20) rectArrondi((gaucheLibre + droiteLibre) / 2 - lp / 2, haut + 7, lp, 4, 2);
  ctx.globalAlpha = 1;
  ctx.fillStyle = couleurs.gris;
  ctx.fillText(titreVies, gaucher ? W - 10 - largTitre : 10, haut + PH / 2 + 8);
  placerBoutonsZoom(haut + PH / 2 + 1);
}
// Les boutons se rangent à droite de la ligne « Vies et périodes » : ils ne cachent plus de noms sur la frise
let yBoutonsZoom = null;
function placerBoutonsZoom(y) {
  if (y === yBoutonsZoom) return;
  yBoutonsZoom = y;
  const zoom = document.getElementById('zoom');
  document.body.classList.toggle('zoom-ruban', y !== null);
  // La boîte des boutons est agrandie par « zoom » (taille du texte) : sa position l'est aussi, on la divise d'avance
  zoom.style.top = y === null ? '' : ((toileHaut + y * ECH) / ECH) + 'px';
}
// Zone touchée ; dans le ruban, les traits sont fins : on prend le plus proche
function zoneSous(x, y) {
  const z = zonesTouche.find((q) => x >= q.x && x <= q.x + q.w && y >= q.y && y <= q.y + q.h);
  if (z || !zoneVies || y < zoneVies.haut + zoneVies.ph || y > zoneVies.bas) return z;
  let mieux = null, d0 = 9;
  for (const q of zonesTouche) {
    if (!q.ruban || x < q.x - 8 || x > q.x + q.w + 8) continue;
    const d = Math.abs(y - (q.y + q.h / 2));
    if (d < d0) { d0 = d; mieux = q; }
  }
  return mieux;
}
const dansZoneVies = (y) => !VERTICAL && zoneVies && y >= zoneVies.haut && y <= zoneVies.bas;

// Repères du temps : une bande grisée sur deux et des lignes bien visibles,
// sans couleur, car les couleurs sont réservées aux familles
function dessinerBandesTemps(grads, vertical, a0, a1, b0, b1) {
  const debut = grads.length ? grads[0] : null;
  ctx.fillStyle = couleurs.encre;
  ctx.globalAlpha = reglages.sansBandes ? 0 : 0.035;
  // La bande qui précède la première graduation
  if (debut && Math.abs(debut.k) % 2 === 1) {
    const l = debut.x2 - debut.x, p0 = debut.x - l;
    if (vertical) ctx.fillRect(a0, p0, a1 - a0, l); else ctx.fillRect(p0, b0, l, b1 - b0);
  }
  for (const g of grads) {
    if (Math.abs(g.k) % 2 !== 0) continue;
    const l = g.x2 - g.x;
    if (vertical) ctx.fillRect(a0, g.x, a1 - a0, l); else ctx.fillRect(g.x, b0, l, b1 - b0);
  }
  ctx.globalAlpha = 0.14;
  for (const g of grads) {
    if (vertical) ctx.fillRect(a0, Math.round(g.x), a1 - a0, 1); else ctx.fillRect(Math.round(g.x), b0, 1, b1 - b0);
  }
  ctx.globalAlpha = 1;
}

// Grandes époques (repères de l'histoire de France et d'Europe), en bande le long du temps.
// Vue large : les grandes périodes ; en zoomant : des périodes plus fines.
const HAUT_EPOQUES = 18;
const FIN_EPOQUES = ANNEE_EN_COURS + 1;
const EPOQUES_LARGES = [
  { n: 'Préhistoire', a: -100000, b: -3300 },
  { n: 'Antiquité', a: -3300, b: 476 },
  { n: 'Moyen Âge', a: 476, b: 1492 },
  { n: 'Temps modernes', a: 1492, b: 1789 },
  { n: 'Époque contemporaine', a: 1789, b: FIN_EPOQUES },
];
const EPOQUES_FINES = [
  { n: 'Préhistoire', a: -100000, b: -3300 },
  { n: 'Premières civilisations', a: -3300, b: -800 },
  { n: 'Grèce antique', a: -800, b: -146 },
  { n: 'Rome', a: -146, b: 476 },
  { n: 'Haut Moyen Âge', a: 476, b: 1000 },
  { n: 'Moyen Âge central', a: 1000, b: 1300 },
  { n: 'Bas Moyen Âge', a: 1300, b: 1492 },
  { n: 'Renaissance', a: 1492, b: 1610 },
  { n: 'Grand Siècle', a: 1610, b: 1715 },
  { n: 'Lumières', a: 1715, b: 1789 },
  { n: 'Révolution et Empire', a: 1789, b: 1815 },
  { n: 'Siècle industriel', a: 1815, b: 1914 },
  { n: 'Guerres mondiales', a: 1914, b: 1945 },
  { n: 'Trente Glorieuses', a: 1945, b: 1975 },
  { n: 'Monde actuel', a: 1975, b: FIN_EPOQUES },
];
function epoqueDe(an) {
  return (EPOQUES_FINES.find((e) => an >= e.a && an < e.b) || {}).n || '';
}
function dessinerEpoques(vertical, debut, ep) {
  const liste = vue.s > 900 ? EPOQUES_LARGES : EPOQUES_FINES;
  const fin = vertical ? H : W;
  const pol = police(700, 10);
  ctx.font = pol;
  ctx.textBaseline = 'middle';
  liste.forEach((e, k) => {
    const p0 = Math.max(-2, X(e.a)), p1 = Math.min(fin + 2, X(e.b));
    if (p1 <= 0 || p0 >= fin || p1 - p0 < 1) return;
    ctx.fillStyle = couleurs.doux;
    ctx.globalAlpha = k % 2 ? 1 : 0.55;
    if (vertical) ctx.fillRect(debut, p0, ep, p1 - p0); else ctx.fillRect(p0, debut, p1 - p0, ep);
    ctx.globalAlpha = 1;
    ctx.fillStyle = couleurs.gris;
    if (vertical) ctx.fillRect(debut, Math.round(p0), ep, 1); else ctx.fillRect(Math.round(p0), debut, 1, ep);
    // Le nom se place au milieu de la partie visible, s'il tient
    const nom = couper(e.n, pol, p1 - p0 - 10);
    if (nom.length < 3) return;
    const m = (Math.max(0, p0) + Math.min(fin, p1)) / 2;
    const w = largeurTexte(nom, pol);
    const c = Math.max(p0 + 5 + w / 2, Math.min(p1 - 5 - w / 2, m));
    ctx.fillStyle = couleurs.gris;
    ctx.textAlign = 'center';
    if (vertical) {
      ctx.save(); ctx.translate(debut + ep / 2, c); ctx.rotate(-Math.PI / 2); ctx.fillText(nom, 0, 1); ctx.restore();
    } else ctx.fillText(nom, c, debut + ep / 2 + 1);
  });
  ctx.textAlign = 'left';
  ctx.textBaseline = 'alphabetic';
}

// Fonctions d'apprentissage : remplacées par apprendre.js une fois chargé
let quiz = null;
const LARGEUR_PICTO = 15;
function attenuation() { return 1; }
function pictoDe() { return null; }
function dessinerPicto() {}
function dessinerLiens() {}
const SANS_LIENS = new Set();
function liesAuChoix() { return SANS_LIENS; }
function dessinerCourants() {}
function dessinerRepereQuiz() {}
function blocFicheApprendre() { return ''; }
function brancherFicheApprendre() {}

/* ---------- Ruban des vies et des longues périodes ----------
   Temps en bas : les personnes et ce qui dure un an ou plus quittent les couloirs des familles
   pour un ruban au-dessus des années, en traits fins de la couleur de leur famille.
   On le tire par sa poignée : assez haut, les traits deviennent des noms. */
// Au-dessus du ruban, seulement des points : ce qui dure un an ou plus (guerre, procès, règne…) passe dans le ruban,
// ce qui dure moins d'un an devient un point à sa date de début, ses dates restant écrites à côté du nom
const DUREE_LONGUE = 1;
// Assez haute pour porter les boutons calendrier, Revenir, − et +, rangés à sa droite
const POIGNEE_VIES = 38;
let zoneVies = null, oyVMax = 0;
// En mode Liens, tout reste dans les familles : la fiche et ses liens se lisent en noms
function rubanActif() { return !VERTICAL && !reglages.sansRuban && !modeLiens; }
// Entreprises, journaux, séries, groupes et modèles de voitures : ce qui dure sans être une période de l'histoire ;
// ils restent dans leur famille
// Point ou barre : une barre seulement quand la durée est l'information (guerre, empire, courant, crise, épidémie,
// règne, migration, personne). Les choses et les créations (entreprises, journaux, groupes, BD, séries, voitures,
// avions, paquebots, édifices, chantiers, œuvres, livres) sont un point à leur date de début, terminées ou en cours ;
// leur durée reste écrite dans la fiche.
const RUBRIQUES_POINT = new Set(['Grandes entreprises', 'Grands journaux', 'Bandes dessinées', 'Musiciens et groupes',
  'Automobile', 'Dessins animés japonais', 'Dessins animés', 'Séries télévisées', 'Avions civils', 'Avions militaires',
  'Bateaux de croisière', 'Cathédrales et édifices religieux', 'Monuments et chantiers', 'Châteaux célèbres',
  'Chefs-d\'œuvre de la peinture', 'Chefs-d\'œuvre de la sculpture', 'Grands livres', 'Mythes et épopées', 'Grands stades',
  'Montres célèbres', 'Grands musées', 'Jardins célèbres', 'Meubles iconiques', 'Objets design']);
// Événements à garder en barre dans ces rubriques (affaire, voyage, arrêt) et choses isolées dans d'autres rubriques
const BARRE_GARDEE = new Set([681, 1241, 1240, 1047, 1010]);
const POINT_SEUL = new Set([4324, 8721, 19227, 19044, 9608]); // Minitel, station Mir, Transsibérien, forage de Kola, Qingming
function enPoint(f) {
  if (f.p || f.b == null || f.b <= f.a) return false;
  if (f.b - f.a < DUREE_LONGUE) return true;
  if (f.k && BARRE_GARDEE.has(f.k)) return false;
  return RUBRIQUES_POINT.has(f.r) || (f.k && POINT_SEUL.has(f.k)) || (!!f.ec && /^Création /.test(f.n));
}
function finT(f) { return enPoint(f) ? null : f.b; }
const HORS_RUBAN = new Set(['Grandes entreprises', 'Grands journaux', 'Bandes dessinées', 'Musiciens et groupes', 'Automobile']);
function estLongue(f) { return !f.p && !enPoint(f) && f.b != null && f.b - f.a >= DUREE_LONGUE && !HORS_RUBAN.has(f.r); }
function dansRuban(f) { return rubanActif() && (f.p || estLongue(f)); }
// Part de la hauteur donnée au ruban ; une très petite part ne laisse que la poignée
const NIVEAUX_VIES = [0, 0.3, 0.7];
// Le ruban glisse jusqu'à son niveau
function caleVies(cible) {
  const p0 = partVies(), t0 = performance.now();
  const pas = (m) => {
    const k = calme() ? 1 : Math.min(1, (m - t0) / 180), e = 1 - Math.pow(1 - k, 3);
    reglages.partVies = p0 + (cible - p0) * e;
    dessiner(m);
    if (k < 1) requestAnimationFrame(pas); else { reglages.partVies = cible; sauvegarder(); demanderDessin(); }
  };
  requestAnimationFrame(pas);
}
function partVies() { return typeof reglages.partVies === 'number' ? Math.max(0, Math.min(0.85, reglages.partVies)) : 0; }

// Fiches à dessiner : une liste par famille, ou une seule liste si les familles sont mêlées
// Sous-catégories d'une famille, d'après ses fiches
function rubsDeFamille(id) {
  return [...new Set(donnees.fiches.filter((f) => f.f === id && f.r).map((f) => f.r))];
}
// Réaffiche les sous-catégories masquées d'une famille épinglée restée vide
function afficherRubsDe(id) {
  const rubs = new Set(rubsDeFamille(id));
  reglages.rubMasquees = reglages.rubMasquees.filter((r) => !rubs.has(r));
  sauvegarder(); demanderDessin();
  message(FAM[id].nom + ' : sous-catégories affichées');
}
// seulesVies : les fiches du ruban (vies, longues périodes) au lieu de celles des couloirs
function groupesVisibles(iMin, dansVue, seulesVies) {
  const masquees = new Set(reglages.masquees);
  const rubMasquees = new Set(reglages.rubMasquees);
  // Mode Liens : seulement la fiche et ses fiches liées, quels que soient les filtres
  const garde = modeLiens ? (f) => FAM[f.f] && (f.id === modeLiens.id || modeLiens.ids.has(f.id)) && dansVue(f)
    : (f) => FAM[f.f] && !masquees.has(f.f) && !(f.p && reglages.sansPersonnages) && !!dansRuban(f) === !!seulesVies && !(f.r && rubMasquees.has(f.r)) && (f.i >= iMin || f.id === vue.choix || liesAuChoix().has(f.id)) && dansVue(f) && !(quiz && quiz.cible === f.id);
  const parDate = (p, q) => p.a - q.a;
  // Mode Liens : la fiche et ses fiches liées se rangent ensemble, dans l'ordre du temps, sans les écarts des familles ;
  // chacune garde sa date et sa couleur, les fils restent courts. En sortant, tout reprend sa place.
  if (modeLiens) return [{ fam: null, fiches: donnees.fiches.filter(garde).sort(parDate) }];
  if (reglages.melange) return [{ fam: null, fiches: donnees.fiches.filter(garde).sort(parDate) }];
  return FAMILLES.filter((fam) => modeLiens || !masquees.has(fam.id))
    .map((fam) => ({ fam, fiches: donnees.fiches.filter((f) => f.f === fam.id && garde(f)).sort(parDate) }));
}
function rectArrondi(x, y, w, h, r) {
  ctx.beginPath();
  if (ctx.roundRect) ctx.roundRect(x, y, w, h, r); else ctx.rect(x, y, w, h);
  ctx.fill();
}

// Pays : choisi dans la fiche, sinon celui du catalogue (pays.js). Drapeaux en émoji.
function paysDe(f) {
  if (typeof f.pays === 'string') return f.pays;
  return (typeof PAYS_CATALOGUE !== 'undefined' && f.k && PAYS_CATALOGUE[f.k]) || '';
}
const drapeau = (code) => String.fromCodePoint(...code.split('').map((c) => 0x1F1E6 + c.charCodeAt(0) - 65));
function drapeauxDe(f) {
  if (reglages.sansDrapeaux) return '';
  const p = paysDe(f);
  return p ? p.split(',').map(drapeau).join('') : '';
}
// Deux petites cartes à droite du titre (carte.js) : le pays sur son continent, le continent sur le monde
const NOMS_CONTINENTS = { EU: 'Europe', AF: 'Afrique', AA: 'Asie', AN: 'Amérique du Nord', AS: 'Amérique du Sud', OC: 'Océanie' };
// Cadre de chaque continent en coordonnées de carte.js (x = longitude + 180, y = 84 − latitude)
const CADRES = { EU: [155, 12, 70, 40], AF: [160, 45, 76, 76], AA: [205, 22, 126, 76], AN: [12, 8, 120, 72], AS: [94, 70, 54, 70], OC: [290, 82, 72, 52] };
function carteFiche(f, couleur) {
  const p = paysDe(f);
  if (!p || reglages.sansCarte || typeof CARTE === 'undefined') return '';
  const codes = p.split(',');
  const contDe = (c) => (c === 'EU' ? 'EU' : CARTE.pays[c]);
  const conts = [...new Set(codes.map(contDe).filter(Boolean))];
  if (!conts.length) return '';
  const k0 = conts[0];
  const ici = codes.filter((c) => contDe(c) === k0 && c !== 'EU');
  // Points des pays (l'Océanie passe la ligne de changement de date : on la recolle à droite)
  const pts = ici.filter((c) => CARTE.points[c]).map((c) => { const [x, y] = CARTE.points[c]; return [k0 === 'OC' && x < 100 ? x + 360 : x, y, c]; });
  const petit = (c) => !CARTE.formes[c] || !CARTE.formes[c][k0] || CARTE.formes[c][k0].length < 160;
  let [x0, y0, w, h] = CADRES[k0];
  for (const [x, y] of pts.filter(([, , c]) => petit(c))) { // un pays hors du cadre (Russie, Hawaï…) l'agrandit
    const xa = Math.min(x0, x - 6), ya = Math.min(y0, y - 6);
    w = Math.max(x0 + w, x + 6) - xa; h = Math.max(y0 + h, y + 6) - ya; x0 = xa; y0 = ya;
  }
  const r = Math.max(w, h) / 28;
  let terres = '', choisis = '';
  for (const [code, parts] of Object.entries(CARTE.formes)) {
    for (const [k, d] of Object.entries(parts)) {
      const dd = k0 === 'OC' && k === 'OC' ? d.replace(/(\d+(?:\.\d+)?) (\d+(?:\.\d+)?)/g, (m, a, b) => (+a < 100 ? +a + 360 : a) + ' ' + b) : d;
      if (ici.includes(code) && k === k0) choisis += '<path d="' + dd + '" class="pays-on" style="fill:' + couleur + '"/>';
      else terres += '<path d="' + dd + '" class="' + (k === k0 ? 'terre-on' : 'terre') + '"' + (k === k0 ? ' style="fill:' + couleur + '"' : '') + '/>';
    }
  }
  // Point seulement pour les pays trop petits pour se voir
  const petits = pts.filter(([, , c]) => petit(c));
  const ronds = petits.map(([x, y]) => '<circle cx="' + x + '" cy="' + y + '" r="' + r.toFixed(2) + '" style="fill:' + couleur + '"/>').join('');
  const nomPays = nomsPays(f) || NOMS_CONTINENTS[k0];
  const continent = '<svg class="carte-continent" viewBox="' + [x0, y0, w, h].join(' ') + '" role="img" aria-label="' + echapper(nomPays) + ' sur la carte : ' + NOMS_CONTINENTS[k0] + '">' + terres + choisis + ronds + '</svg>';
  const fond = {};
  for (const parts of Object.values(CARTE.formes)) for (const [k, d] of Object.entries(parts)) fond[k] = (fond[k] || '') + d;
  const monde = '<svg class="carte-monde" viewBox="0 0 360 ' + CARTE.h + '" role="img" aria-label="' + conts.map((k) => NOMS_CONTINENTS[k]).join(', ') + ' sur la carte du monde">' +
    Object.entries(fond).map(([k, d]) => '<path d="' + d + '" class="' + (conts.includes(k) ? 'cont-on' : 'cont') + '"' + (conts.includes(k) ? ' style="fill:' + couleur + ';stroke:' + couleur + '"' : '') + '/>').join('') + '</svg>';
  return '<div class="cartes-fiche">' + continent + monde + '</div>';
}
function nomsPays(f) {
  const p = paysDe(f);
  if (!p || typeof PAYS_NOMS === 'undefined') return '';
  return p.split(',').map((c) => drapeau(c) + ' ' + (PAYS_NOMS[c] || c)).join(', ');
}

// Pour une personne : années de naissance et de mort, écrites à droite du nom
const POLICE_DATES = police(500, 11);
// Seuil de zoom (décennie et plus près) où les dates s'affichent aussi à côté des événements
const ZOOM_DATES = 200;
// « 10 janvier 1929 » → « janv. 1929 » ; « 1886 » reste « 1886 »
function moisAn(txt, y) {
  const m = /(janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre) (−?-?[\d\s ]+)/.exec(txt || '');
  if (m) return MOIS_COURT[MOIS.indexOf(m[1])] + ' ' + formatAn(y);
  return (/^vers /.test(txt || '') ? 'vers ' : '') + formatAn(y);
}
function datesVie(f) {
  if (reglages.sansDates) return '';
  if (!f.p) {
    if (vue.s > ZOOM_DATES) return '';
    const d = moisAn(f.at, f.a);
    if (f.b == null) return d;
    const fin = f.ec ? '' : moisAn(f.bt, f.b);
    return fin === d ? d : d + ' – ' + fin;
  }
  if (f.b == null) return '';
  // Une personne encore en vie n'a pas de date de mort : « 1946– »
  const texte = f.ec ? formatAn(f.a) + '–' : formatAn(f.a) + '–' + formatAn(f.b);
  return reglages.ages ? texte + ' · ' + ageDe(f) + ' ans' : texte;
}
// Âge à la mort, ou âge actuel pour une personne en vie
function ageDe(f) {
  return Math.max(0, Math.floor((f.ec ? ANNEE_EN_COURS : f.b) - f.a));
}

// Raccourcit un nom trop long pour sa colonne
const coupes = new Map();
function couper(txt, pol, max) {
  if (largeurTexte(txt, pol) <= max) return txt;
  const k = pol + '|' + max + '|' + txt;
  let r = coupes.get(k);
  if (r == null) {
    let n = txt.length;
    while (n > 1 && largeurTexte(txt.slice(0, n).trimEnd() + '…', pol) > max) n--;
    r = txt.slice(0, n).trimEnd() + '…';
    coupes.set(k, r);
  }
  return r;
}

/* Frise verticale : le temps descend, la règle des années est à gauche,
   les familles sont des colonnes côte à côte qu'on fait défiler sur le côté. */
function dessinerVertical(naissance) {
  const EP = reglages.sansEpoques ? 0 : HAUT_EPOQUES;
  const gauche = RUBAN + EP, droite = W - HAUT_VIE;

  ctx.fillStyle = couleurs.fond;
  ctx.fillRect(0, 0, W, H);

  const grads = graduations();
  dessinerBandesTemps(grads, true, gauche, droite, 0, H);
  dessinerCourants(true, gauche, droite);
  ctx.fillStyle = couleurs.encre; ctx.globalAlpha = 0.3;
  ctx.fillRect(gauche, Math.round(X(ANNEE_EN_COURS + 1)), droite - gauche, 1);
  ctx.globalAlpha = 1;

  const choisie = vue.choix ? donnees.fiches.find((f) => f.id === vue.choix) : null;
  let corA = 0, corB = 0;
  if ((vue.couloir || modeLiens) && choisie) {
    corA = finT(choisie) != null ? choisie.a : choisie.a - 0.5;
    corB = finT(choisie) != null ? finT(choisie) : choisie.a + 0.5;
    const y0 = Math.max(-2, X(corA)), y1 = Math.min(H + 2, X(corB));
    ctx.fillStyle = FAM[choisie.f].couleur + '1F';
    ctx.fillRect(gauche, y0, droite - gauche, Math.max(3, y1 - y0));
    ctx.fillStyle = FAM[choisie.f].couleur;
    ctx.fillRect(gauche, y0, droite - gauche, 1);
    ctx.fillRect(gauche, Math.max(y0 + 2, y1 - 1), droite - gauche, 1);
  }

  const iMin = importanceMini();
  zonesTouche = [];
  const nomsFamilles = [];
  let x = gauche + 14 - vue.oy;
  ctx.save();
  ctx.beginPath(); ctx.rect(gauche, 0, droite - gauche, H); ctx.clip();
  ctx.textBaseline = 'alphabetic';
  const style = reglages.etiquette || 'trait';
  const extra = style === 'trait' ? 0 : 10;
  for (const { fam, fiches: visibles } of groupesVisibles(iMin, (f) => X(finT(f) != null ? finT(f) : f.a) > -10 && X(f.a) < H + 10)) {
    const voies = [];
    if (fam) nomsFamilles.push({ fam, x });
    for (const f of visibles) {
      const coul = FAM[f.f].couleur;
      const y0 = X(f.a);
      const barre = finT(f) != null && X(finT(f)) - y0 > 4;
      const ys = barre ? Math.max(-4, y0) : y0;
      const ye = barre ? Math.min(H + 4, X(finT(f))) : y0;
      const pol = police(f.i >= 5 ? 700 : f.i >= 4 ? 600 : 500, 12);
      // Les dates vont à droite du nom ; si la colonne est trop étroite, juste dessous
      const dv = datesVie(f);
      const dw = dv ? largeurTexte(dv, POLICE_DATES) + 6 : 0;
      const place = VOIE - 22 - extra;
      const pk = pictoDe(f) ? LARGEUR_PICTO : 0;
      const dr = drapeauxDe(f);
      const dw2 = dr ? largeurTexte(' ' + dr, pol) : 0;
      const dessous = dv && largeurTexte(f.n, pol) + pk + dw2 + dw > place;
      const nom = couper(f.n, pol, (dessous || !dv ? place : place - dw) - pk - dw2) + (dr ? ' ' + dr : '');
      const tw = largeurTexte(nom, pol) + pk;
      const hautNom = dessous ? 31 : 18;
      // Le nom d'une durée reste lisible en haut de l'écran tant que la barre est visible
      const ly = barre ? Math.min(Math.max(ys, 6), Math.max(ys, ye - hautNom + 2)) : y0 - 8;
      const debutPris = Math.min(ys, ly), fin = Math.max(ye, ly + hautNom);
      let r = voies.findIndex((e) => e + 4 < debutPris);
      if (r < 0) { voies.push(fin); r = voies.length - 1; } else voies[r] = fin;
      const xx = x + r * VOIE;
      const dedans = !vue.couloir || !choisie || ((finT(f) != null ? finT(f) : f.a) >= corA && f.a <= corB);
      ctx.globalAlpha = (dedans ? 1 : 0.18) * attenuation(f) * alphaTheme(f);
      if (xx > gauche - VOIE && xx < droite + 4) {
        const tX = xx + 10 + (extra ? 5 : 0);
        let encreNom = couleurs.encre;
        ctx.fillStyle = coul;
        if (style === 'plein') {
          if (barre) rectArrondi(xx - 1.5, ys, 6, ye - ys, 3);
          else { ctx.beginPath(); ctx.arc(xx + 1.5, y0, 4.5, 0, Math.PI * 2); ctx.fill(); }
          ctx.fillStyle = coul;
          rectArrondi(tX - 5, ly - 1, tw + 10, 18, 4);
          encreNom = '#FFFFFF';
        } else {
          if (barre) ctx.fillRect(xx, ys, 3, ye - ys);
          else ctx.fillRect(xx - 1.5, y0 - 3, 6, 6);
          if (style === 'teinte') {
            ctx.fillStyle = coul + '26';
            rectArrondi(tX - 5, ly - 1, (dessous ? Math.max(tw, dw - 6) : tw + dw) + 10, hautNom, 5);
          }
        }
        if (pk) dessinerPicto(f, tX, ly + 12, style === 'plein' ? '#FFFFFF' : coul);
        ctx.fillStyle = encreNom;
        ctx.font = pol;
        ctx.fillText(nom, tX + pk, ly + 12);
        if (dv) {
          ctx.fillStyle = couleurs.gris; ctx.font = POLICE_DATES;
          const decalage = style === 'plein' ? 11 : 6;
          if (dessous) ctx.fillText(dv, tX, ly + 27); else ctx.fillText(dv, tX + tw + decalage, ly + 12);
        }
        if (f.id === vue.choix) { ctx.fillStyle = style === 'plein' ? '#FFFFFF' : coul; ctx.fillRect(tX, ly + 14, tw, 2); }
      }
      ctx.globalAlpha = 1;
      zonesTouche.push({ x: xx - 8, y: debutPris - 4, w: tw + (dessous ? 0 : dw) + 28 + extra, h: fin - debutPris + 8, id: f.id });
    }
    if (voies.length) x += voies.length * VOIE + 10; else if (fam) nomsFamilles.pop();
  }
  if (vue.alphaNoms > 0.01) {
    ctx.globalAlpha = vue.alphaNoms;
    const pol = police(700, 11);
    ctx.font = pol;
    for (const { fam, x: xn } of nomsFamilles) {
      if (xn < gauche - 160 || xn > droite) continue;
      const w = largeurTexte(fam.nom, pol) + 14;
      ctx.fillStyle = couleurs.fond;
      ctx.beginPath(); ctx.roundRect ? ctx.roundRect(xn - 4, 8, w, 18, 9) : ctx.rect(xn - 4, 8, w, 18); ctx.fill();
      ctx.fillStyle = fam.couleur;
      ctx.fillText(fam.nom, xn + 3, 21);
    }
    ctx.globalAlpha = 1;
  }
  dessinerLiens();
  ctx.restore();
  oyMax = Math.max(0, (x + vue.oy) - droite + 10);
  if (vue.oy > oyMax) { vue.oy = oyMax; demanderDessin(); }
  zoneBords = { vertical: true, g: gauche, d: droite };

  // Bande de votre vie, épinglée à droite
  if (naissance != null) {
    ctx.fillStyle = couleurs.doux; ctx.fillRect(droite, 0, HAUT_VIE, H);
    const y0 = Math.max(0, X(naissance)), y1 = Math.min(H, X(ANNEE_EN_COURS));
    if (y1 > y0) { ctx.fillStyle = couleurs.encre; ctx.fillRect(droite + 7, y0, 4, y1 - y0); }
    const pol = police(700, 10);
    ctx.font = pol;
    for (let a = 0; naissance + a <= ANNEE_EN_COURS; a += 10) {
      const y = X(naissance + a);
      if (y < 40 || y > H - 2) continue;
      const txt = a ? a + ' ans' : 'naissance';
      const w = largeurTexte(txt, pol);
      ctx.save();
      ctx.translate(droite + 13, y);
      ctx.rotate(-Math.PI / 2);
      ctx.fillStyle = couleurs.doux; ctx.fillRect(-1, -11, w + 8, 14);
      ctx.fillStyle = couleurs.encre; ctx.fillText(txt, 3, 0);
      ctx.restore();
    }
  }

  if (EP) dessinerEpoques(true, RUBAN, EP);

  // Règle des années, toujours à gauche ; les icônes sont posées en bas de la règle
  ctx.fillStyle = couleurs.bande;
  ctx.fillRect(0, 0, RUBAN, H);
  ctx.fillStyle = couleurs.bandeEncre;
  ctx.font = police(600, 11.5);
  ctx.textAlign = 'right';
  const yAnnee = X(ANNEE_EN_COURS + 0.5);
  const anneeVisible = yAnnee > 38 && yAnnee < H - hautIcones + 2 && vue.s > 2;
  for (const g of grads) {
    if (g.x < 38 || g.x > H - hautIcones - 10) continue;
    if (anneeVisible && Math.abs(g.x - yAnnee) < 22) continue;
    ctx.fillRect(RUBAN - 7, Math.round(g.x), 7, 1);
    ctx.fillText(g.n, RUBAN - 11, g.x + 4);
    const sous = g.sous && nomTranche(Math.round(g.t), unite(g.p), 2);
    if (sous && largeurTexte(sous, police(600, 9)) <= RUBAN - 14) {
      ctx.font = police(600, 9); ctx.globalAlpha = 0.55;
      ctx.fillText(sous, RUBAN - 11, g.x + 15);
      ctx.font = police(600, 11.5); ctx.globalAlpha = 1;
    }
  }
  if (anneeVisible) {
    ctx.font = police(800, 11.5);
    ctx.fillRect(RUBAN - 7, Math.round(yAnnee), 7, 1);
    ctx.fillText(String(ANNEE_EN_COURS), RUBAN - 11, yAnnee + 4);
  }
  ctx.textAlign = 'center';
  ctx.globalAlpha = 0.6;
  ctx.font = police(700, 10);
  ctx.fillText(nomNiveau(), RUBAN / 2, 22);
  ctx.globalAlpha = 1;
  ctx.textAlign = 'left';
}

/* ---------- Gestes : glisser, élan, pincer, toucher deux fois ---------- */

const pointeurs = new Map();
let geste = null, aBouge = false, trace = [], animElan = 0, dernierAppui = { t: 0, x: 0, y: 0 };

function montrerNoms() { vue.nomsJusqua = performance.now() + 1300; demanderDessin(); setTimeout(demanderDessin, 1350); }

// Ancre du zoom : un nom qui garde sa hauteur pendant que la frise range ses lignes autrement
let ancre = null;
const milieuTravers = () => (VERTICAL ? (RUBAN + W - HAUT_VIE) / 2 : (zHaut() + zBas()) / 2);
const traversDe = (z) => (VERTICAL ? z.x : z.y);
function plusProche(axe, travers) {
  let mieux = null, d0 = Infinity;
  for (const z of zonesTouche) {
    if (z.ruban) continue;
    const a0 = VERTICAL ? z.y : z.x, a1 = a0 + (VERTICAL ? z.h : z.w);
    const t = VERTICAL ? z.x + 20 : z.y + z.h / 2;
    const d = (axe < a0 ? a0 - axe : axe > a1 ? axe - a1 : 0) + Math.abs(t - travers) * 2;
    if (d < d0) { d0 = d; mieux = z; }
  }
  return mieux;
}
function poserAncre(axe, travers, preferChoix) {
  const z = (preferChoix && vue.choix && zonesTouche.find((x) => x.id === vue.choix && !x.ruban)) || plusProche(axe, travers);
  ancre = z ? { id: z.id, t: traversDe(z), axe } : null;
}
function tenirAncre(maintenant) {
  if (!ancre) return;
  const z = zonesTouche.find((x) => x.id === ancre.id && !x.ruban);
  if (!z) {
    // Le nom a disparu en dézoomant : on suit son voisin le plus proche, sans faire sauter la frise
    const autre = plusProche(ancre.axe, ancre.t);
    ancre = autre ? { id: autre.id, t: traversDe(autre), axe: ancre.axe } : null;
    return;
  }
  const d = traversDe(z) - ancre.t;
  if (Math.abs(d) < 0.5) return;
  vue.oy += d; borner();
  dessiner(maintenant);
}
// Position sur l'axe du temps du nom choisi s'il est à l'écran, sinon le milieu
function axeDuChoix() {
  const z = vue.choix && zonesTouche.find((x) => x.id === vue.choix);
  if (!z) return centreAxe();
  return Math.max(MARGE, Math.min(MARGE + longueurUtile(), VERTICAL ? z.y + 4 : z.x + 6));
}

function zoomerEn(px, facteur) {
  poserAncre(px, milieuTravers(), true);
  const ym = anA(px);
  vue.s *= facteur;
  borner();
  vue.c = ym - (px - MARGE) / longueurUtile() * vue.s + vue.s / 2;
  borner();
  const m = performance.now();
  dessiner(m); tenirAncre(m); ancre = null;
  memoriserVue();
}

toile.addEventListener('pointerdown', (e) => {
  if (pointeurs.size === 0 && toucheBarre(e.clientX / ECH, (e.clientY - toileHaut) / ECH)) { e.preventDefault(); remonter(); return; }
  if (pointeurs.size === 0) arretElan = performance.now() - elanVu < 100;
  cancelAnimationFrame(animElan);
  // Le deuxième appui d'un double appui laisse finir le zoom lancé par le premier (sinon il s'arrête à mi-course)
  const suiteDouble = performance.now() - dernierAppui.t < 320 && Math.hypot(e.clientX / ECH - dernierAppui.x, (e.clientY - toileHaut) / ECH - dernierAppui.y) < 40;
  if (typeof animZoom !== 'undefined' && !suiteDouble) cancelAnimationFrame(animZoom);
  if (typeof animVisee !== 'undefined') cancelAnimationFrame(animVisee);
  if (typeof finTrajet !== 'undefined') finTrajet(false);
  toile.setPointerCapture(e.pointerId);
  pointeurs.set(e.pointerId, { x: (e.clientX / ECH), y: ((e.clientY - toileHaut) / ECH) });
  clearTimeout(minuterieLong);
  appuiLongFait = false;
  if (pointeurs.size === 1) {
    aBouge = false;
    const yP = (e.clientY - toileHaut) / ECH;
    geste = { mode: 'glisse', x0: (e.clientX / ECH), y0: yP, c0: vue.c, oy0: vue.oy };
    // Ruban : la poignée change sa hauteur, le reste le fait défiler sans bouger les familles
    if (dansZoneVies(yP)) {
      if (yP < zoneVies.haut + zoneVies.ph) geste = { mode: 'poignee', y0: yP, t0: performance.now(), part0: partVies(), suivi: [], total: zBas() - zHaut() - (ANNEES_HAUT ? 0 : epH()) };
      else { geste.ruban = true; geste.oyV0 = vue.oyV; }
    }
    trace = [{ t: performance.now(), x: (e.clientX / ECH), y: ((e.clientY - toileHaut) / ECH) }];
    const px = e.clientX / ECH, py = (e.clientY - toileHaut) / ECH;
    minuterieLong = setTimeout(() => { if (!aBouge && pointeurs.size === 1) appuiLong(px, py); }, 480);
  } else if (pointeurs.size === 2) {
    const [a, b] = [...pointeurs.values()];
    geste = { mode: 'pince', d0: Math.max(20, Math.hypot(a.x - b.x, a.y - b.y)), s0: vue.s, ym: anA(VERTICAL ? (a.y + b.y) / 2 : (a.x + b.x) / 2) };
    poserAncre(VERTICAL ? (a.y + b.y) / 2 : (a.x + b.x) / 2, VERTICAL ? (a.x + b.x) / 2 : (a.y + b.y) / 2, false);
    aBouge = true;
  }
});

toile.addEventListener('pointermove', (e) => {
  if (!pointeurs.has(e.pointerId) || !geste) return;
  pointeurs.set(e.pointerId, { x: (e.clientX / ECH), y: ((e.clientY - toileHaut) / ECH) });
  if (geste.mode === 'glisse' && pointeurs.size === 1) {
    const dx = (e.clientX / ECH) - geste.x0, dy = ((e.clientY - toileHaut) / ECH) - geste.y0;
    if (!aBouge && Math.abs(dx) + Math.abs(dy) < 6) return;
    if (!aBouge) cancelAnimationFrame(animZoom);
    aBouge = true;
    clearTimeout(minuterieLong);
    trace.push({ t: performance.now(), x: (e.clientX / ECH), y: ((e.clientY - toileHaut) / ECH) });
    if (trace.length > 6) trace.shift();
    const dAxe = VERTICAL ? dy : dx, dTravers = VERTICAL ? dx : dy;
    if (Math.abs(dTravers) > 3) montrerNoms();
    vue.c = geste.c0 - dAxe / longueurUtile() * vue.s;
    if (geste.ruban) vue.oyV = Math.max(0, Math.min(oyVMax, geste.oyV0 - dTravers));
    else vue.oy = geste.oy0 - dTravers;
    bornerEnSignalant(8, 20);
    demanderDessin();
  } else if (geste.mode === 'poignee' && pointeurs.size === 1) {
    const dy = ((e.clientY - toileHaut) / ECH) - geste.y0;
    if (!aBouge && Math.abs(dy) < 5) return;
    aBouge = true;
    clearTimeout(minuterieLong);
    reglages.partVies = Math.max(0, Math.min(0.85, geste.part0 - dy / Math.max(100, geste.total)));
    geste.suivi.push({ t: performance.now(), y: dy }); if (geste.suivi.length > 6) geste.suivi.shift();
    demanderDessin();
  } else if (pointeurs.size >= 2 && geste.mode === 'pince') {
    const [a, b] = [...pointeurs.values()];
    const mid = VERTICAL ? (a.y + b.y) / 2 : (a.x + b.x) / 2;
    vue.s = geste.s0 * geste.d0 / Math.max(20, Math.hypot(a.x - b.x, a.y - b.y));
    if (!geste.auBout && (vue.s < ZOOM_MIN * 0.8 || vue.s > ZOOM_MAX * 1.25)) { geste.auBout = true; zoomAuBout(vue.s < ZOOM_MIN); }
    borner();
    vue.c = geste.ym - (mid - MARGE) / longueurUtile() * vue.s + vue.s / 2;
    borner();
    const m = performance.now();
    dessiner(m); tenirAncre(m);
  }
});

function finPointeur(e) {
  if (!pointeurs.has(e.pointerId)) return;
  clearTimeout(minuterieLong);
  const etaitGlisse = geste && geste.mode === 'glisse' && pointeurs.size === 1;
  const surRuban = !!(geste && geste.ruban);
  if (geste && geste.mode === 'poignee' && pointeurs.size === 1) {
    pointeurs.delete(e.pointerId);
    // Un appui sur la poignée : traits fins ou noms
    let cible;
    if (!aBouge) cible = e.type === 'pointerup' ? (partVies() >= 0.5 ? 0.3 : 0.7) : partVies();
    else {
      // Trois niveaux : poignée seule, traits fins, noms. Un geste vif passe au suivant, sinon le plus proche.
      const s = geste.suivi, a = s[0], b = s[s.length - 1];
      const v = s.length > 1 && b.t > a.t ? (b.y - a.y) / (b.t - a.t) : 0;
      const depart = NIVEAUX_VIES.reduce((m, n) => Math.abs(n - geste.part0) < Math.abs(m - geste.part0) ? n : m);
      const i = NIVEAUX_VIES.indexOf(depart);
      if (Math.abs(v) > 0.5) cible = NIVEAUX_VIES[Math.max(0, Math.min(NIVEAUX_VIES.length - 1, i + (v > 0 ? -1 : 1)))];
      else cible = NIVEAUX_VIES.reduce((m, n) => Math.abs(n - partVies()) < Math.abs(m - partVies()) ? n : m);
    }
    geste = null; aBouge = false;
    caleVies(cible);
    return;
  }
  pointeurs.delete(e.pointerId);
  if (geste && geste.mode === 'pince') ancre = null;
  if (pointeurs.size === 1 && geste && geste.mode === 'pince') {
    const [p] = [...pointeurs.values()];
    geste = { mode: 'glisse', x0: p.x, y0: p.y, c0: vue.c, oy0: vue.oy };
    trace = [];
    return;
  }
  if (pointeurs.size > 0) return;
  geste = null;
  if (etaitGlisse && aBouge) {
    const maintenant = performance.now();
    if (trace.length > 1 && maintenant - trace[trace.length - 1].t < 90) {
      const a = trace[0], b = trace[trace.length - 1], dt = Math.max(8, b.t - a.t);
      const vx = (b.x - a.x) / dt, vy = (b.y - a.y) / dt;
      if (reglages.sansElan || calme()) { /* pas d'élan */ } else if (VERTICAL) elan(vy, vx); else elan(vx, surRuban ? 0 : vy);
    }
    memoriserVue();
    return;
  }
  if (!aBouge && !appuiLongFait && !arretElan && e.type === 'pointerup') appui((e.clientX / ECH), ((e.clientY - toileHaut) / ECH));
  appuiLongFait = false;
  memoriserVue();
}
toile.addEventListener('pointerup', finPointeur);
toile.addEventListener('pointercancel', finPointeur);

// vx : vitesse le long du temps, vy : vitesse en travers (entre les familles)
// Moment du dernier pas de l'élan : un appui qui arrête la frise n'est pas un appui sur la frise
let elanVu = 0, arretElan = false;
function elan(vx, vy) {
  let avant = performance.now();
  const pas = (maintenant) => {
    elanVu = performance.now();
    const dt = Math.min(40, maintenant - avant); avant = maintenant;
    vue.c -= vx * dt / longueurUtile() * vue.s;
    const oyAvant = vue.oy;
    vue.oy -= vy * dt;
    const bout = bornerEnSignalant(Math.abs(vx) > 0.3 ? 0.5 : 1e9, Math.abs(vy) > 0.3 ? 0.5 : 1e9);
    if (bout.axe) vx = 0;
    if (vue.oy === oyAvant) vy = 0;
    if (Math.abs(vy) > 0.05) montrerNoms();
    const freinage = Math.pow(0.94, dt / 16);
    vx *= freinage; vy *= freinage;
    dessiner(maintenant);
    if (Math.abs(vx) > 0.02 || Math.abs(vy) > 0.02) animElan = requestAnimationFrame(pas);
    else memoriserVue();
  };
  animElan = requestAnimationFrame(pas);
}

// Les appuis zooment jusqu'à cinq ans environ, pas plus : les mois ne s'atteignent qu'en pinçant
// ou avec +, pour ne pas s'y retrouver par des appuis répétés sans le vouloir
const PLANCHER_APPUI = 5;
function zoomParAppui() { return Math.max(Math.min(vue.s, PLANCHER_APPUI), vue.s * 0.4); }

// Zoom en douceur : px est la position sur l'axe du temps qui reste sous le doigt
let animZoom = 0;
function zoomerAnime(px, facteur, versS, versC, travers, preferChoix) {
  cancelAnimationFrame(animZoom);
  poserAncre(px, travers != null ? travers : milieuTravers(), preferChoix);
  const ym = anA(px), s0 = vue.s, c0 = vue.c, t0 = performance.now();
  const s1 = Math.max(0.6, versS || vue.s * facteur);
  if (versC != null) noterSaut(versC, s1);
  const pas = (m) => {
    const k = calme() ? 1 : Math.min(1, (m - t0) / 260), e = 1 - Math.pow(1 - k, 3);
    vue.s = Math.exp(Math.log(s0) + (Math.log(s1) - Math.log(s0)) * e);
    vue.c = versC != null ? c0 + (versC - c0) * e : ym - (px - MARGE) / longueurUtile() * vue.s + vue.s / 2;
    borner();
    dessiner(m);
    tenirAncre(m);
    if (k < 1) animZoom = requestAnimationFrame(pas); else { ancre = null; memoriserVue(); }
  };
  animZoom = requestAnimationFrame(pas);
}

// Toucher une date : on zoome autour de ce moment. Toucher une époque : on la montre en entier.
function appuiSurLeTemps(x, y) {
  const EP = reglages.sansEpoques ? 0 : HAUT_EPOQUES;
  const axe = VERTICAL ? y : x;
  let dansEpoques, dansAnnees;
  if (VERTICAL) {
    dansAnnees = x < RUBAN;
    dansEpoques = x >= RUBAN && x < RUBAN + EP;
  } else {
    const basBande = yBande();
    dansAnnees = y >= basBande && y < basBande + BANDE;
    dansEpoques = ANNEES_HAUT ? y >= BANDE && y < BANDE + EP : y >= basBande - EP && y < basBande;
  }
  if (dansEpoques) {
    const an = anA(axe);
    const liste = vue.s > 900 ? EPOQUES_LARGES : EPOQUES_FINES;
    const e = liste.find((p) => an >= p.a && an < p.b);
    if (e) {
      const debut = Math.max(e.a, MIN_AN), fin = Math.min(e.b, ANNEE_EN_COURS + 1);
      zoomerAnime(axe, 1, (fin - debut) * 1.12, (debut + fin) / 2);
      message(e.n + ' : ' + formatAn(e.a < -50000 ? -100000 : e.a) + ' – ' + (e.b > ANNEE_EN_COURS ? 'aujourd’hui' : formatAn(e.b)));
      return true;
    }
  }
  if (dansAnnees && !VERTICAL && x < 84) { montrerRepere(); return true; }
  if (dansAnnees) { zoomerAnime(axe, 1, zoomParAppui()); return true; }
  return false;
}

// Appui long sur un nom : la frise zoome sur sa période
let minuterieLong = 0, appuiLongFait = false;
function appuiLong(x, y) {
  // Sur une date : le résumé de la décennie, du siècle… sous le doigt
  const dansAnnees = VERTICAL ? x < RUBAN && y < H - hautIcones - 10 : y >= yBande() && y < yBande() + BANDE;
  if (dansAnnees) {
    appuiLongFait = true;
    if (navigator.vibrate) navigator.vibrate(12);
    ouvrirPeriode(VERTICAL ? y : x);
    return;
  }
  // Sur le rail ou le nom d'une famille : on l'épingle au-dessus du ruban, ou on la libère
  if (!VERTICAL && !reglages.melange) {
    const nomFam = zonesNomsFam.find((q) => x >= q.x && x <= q.x + q.w && y >= q.y && y <= q.y + q.h);
    const rail = !nomFam && zonesRail && surRail(x) && zonesRail.find((q) => y >= q.haut && y < q.bas);
    const id = nomFam ? nomFam.id : rail ? rail.id : null;
    if (id) {
      appuiLongFait = true;
      if (navigator.vibrate) navigator.vibrate(12);
      basculerEpingle(id);
      return;
    }
  }
  const dansFrise = VERTICAL ? x > RUBAN && x < W - HAUT_VIE : y > zHaut() && y < zBas();
  const zone = dansFrise && zoneSous(x, y);
  if (!zone || reglages.sansZoomAppui) return;
  const f = donnees.fiches.find((o) => o.id === zone.id);
  if (!f) return;
  appuiLongFait = true;
  if (navigator.vibrate) navigator.vibrate(12);
  vue.choix = f.id; vue.couloir = false;
  viserFiche(f);
}

// Résumé d'une période : ce qui s'y passe de plus important et qui vivait alors
function ouvrirPeriode(axe) {
  const grads = graduations();
  if (!grads.length) return;
  // L'étiquette est centrée sur sa graduation : on prend la plus proche du doigt
  const g = grads.reduce((m, o) => (Math.abs(o.x - axe) < Math.abs(m.x - axe) ? o : m));
  let A = Math.round(g.t), p = unite(g.p);
  if (g.p < 1) A = Math.floor(g.t);
  const B = A + p, fin = Math.min(B, ANNEE_EN_COURS + 1);
  if (A > ANNEE_EN_COURS) return;
  const titre = p === 1 ? formatAn(A) : nomTranche(A, p, false) || formatAn(A) + ' – ' + formatAn(fin - 1);
  const masquees = new Set(reglages.masquees), rubMasquees = new Set(reglages.rubMasquees);
  const vue_ = donnees.fiches.filter((f) => FAM[f.f] && !masquees.has(f.f) && !(f.r && rubMasquees.has(f.r)));
  const parImportance = (x, y) => y.i - x.i || x.a - y.a;
  const evs = vue_.filter((f) => !f.p && (f.b == null || f.b - f.a < 1) && f.a >= A && f.a < B);
  const pers = vue_.filter((f) => !f.p && f.b != null && f.b - f.a >= 1 && f.a < B && f.b > A && f.b - f.a <= Math.max(50, p * 5))
    .sort(parImportance).slice(0, 3).sort((x, y) => x.a - y.a);
  const vies = vue_.filter((f) => f.p && f.b != null && f.a < B && f.b >= A && !reglages.sansPersonnages)
    .sort(parImportance).slice(0, 5).sort((x, y) => x.a - y.a);
  const retenir = evs.slice().sort(parImportance).slice(0, 5).sort((x, y) => x.a - y.a);

  // Époques traversées
  const epoques = EPOQUES_FINES.filter((e) => e.a < fin && e.b > A).map((e) => e.n);
  const sousTitre = (p === 1 ? '' : formatAn(A) + ' – ' + formatAn(fin - 1)) + (epoques.length ? (p === 1 ? '' : ' · ') + epoques.slice(0, 3).join(', ') : '');

  // Répartition des événements par famille
  const parFam = {};
  evs.forEach((f) => { parFam[f.f] = (parFam[f.f] || 0) + 1; });
  const fams = FAMILLES.filter((fam) => parFam[fam.id]).sort((x, y) => parFam[y.id] - parFam[x.id]);
  const barre = fams.map((fam) => '<i style="flex:' + parFam[fam.id] + ';background:' + fam.couleur + '"></i>').join('');
  const surtout = fams.slice(0, 2).map((fam) => fam.nom.toLowerCase()).join(', ');

  // Petit trait de vie, avec la période grisée par-dessus
  const largeur = Math.max(160, p * 3), debutEch = A + p / 2 - largeur / 2;
  const pc = (an) => Math.max(0, Math.min(100, (an - debutEch) / largeur * 100));
  const trait = (f) => '<span class="per-trait" aria-hidden="true"><i class="fen" style="left:' + pc(A) + '%;width:' + (pc(fin) - pc(A)) + '%"></i>' +
    '<i style="left:' + pc(f.a) + '%;width:' + Math.max(1.5, pc(f.b) - pc(f.a)) + '%;background:' + FAM[f.f].couleur + '"></i></span>';
  const infoVie = (f) => {
    if (p > 20) return formatAn(f.a) + '–' + (f.ec ? '' : formatAn(f.b));
    if (f.a >= A) return 'naît en ' + formatAn(f.a);
    if (!f.ec && f.b < B) return '† ' + formatAn(f.b);
    const a0 = A - Math.floor(f.a), a1 = Math.min(fin - 1, f.ec ? ANNEE_EN_COURS : Math.floor(f.b)) - Math.floor(f.a);
    return a0 === a1 ? a0 + ' ans' : a0 + '–' + a1 + ' ans';
  };
  const ligne = (f, droite, avecTrait) => '<button class="per-ligne" data-va="' + f.id + '">' +
    (avecTrait ? '' : '<span class="per-an">' + formatAn(f.a) + '</span><span class="pastille" style="background:' + FAM[f.f].couleur + '"></span>') +
    '<span class="per-nom">' + echapper(f.n) + '</span>' + (droite ? '<span class="per-info">' + droite + '</span>' : '') + (avecTrait ? trait(f) : '') + '</button>';

  ouvrirFeuille('periode', '<div class="periode">' +
    '<h2>' + echapper(titre) + '</h2>' +
    (sousTitre ? '<p class="per-sous">' + echapper(sousTitre) + '</p>' : '') +
    (evs.length ? '<div class="per-barre" aria-hidden="true">' + barre + '</div>' +
      '<p class="per-compte">' + evs.length + (evs.length > 1 ? ' événements' : ' événement') + (surtout ? ' · surtout ' + echapper(surtout) : '') + '</p>' : '') +
    (retenir.length ? '<p class="petit-titre">À retenir</p><div class="per-liste">' + retenir.map((f) => ligne(f, '', false)).join('') + '</div>' : '') +
    (pers.length ? '<p class="petit-titre">Périodes</p><div class="per-liste">' + pers.map((f) => ligne(f, formatAn(f.a) + '–' + (f.ec ? '' : formatAn(f.b)), true)).join('') + '</div>' : '') +
    (vies.length ? '<p class="petit-titre">Ils vivaient</p><div class="per-liste">' + vies.map((f) => ligne(f, infoVie(f), true)).join('') + '</div>' : '') +
    (!evs.length && !pers.length && !vies.length ? '<p class="per-sous">Aucune fiche à cette période.</p>' : '') +
    '<div class="actions"><button class="bouton discret" id="per-zoom">Zoomer sur la période</button>' +
    (evs.length > 1 ? '<button class="bouton plein" id="per-tout">Tout voir (' + evs.length + ')</button>' : '') + '</div></div>');
  contenu.querySelectorAll('[data-va]').forEach((b) => { b.onclick = () => allerAFiche(b.dataset.va); });
  document.getElementById('per-zoom').onclick = () => { fermerFeuille(); zoomerAnime(centreAxe(), 1, (fin - A) * 1.12, (A + fin) / 2); };
  const tout = document.getElementById('per-tout');
  if (tout) tout.onclick = () => {
    const ids = evs.slice().sort((x, y) => x.a - y.a).map((f) => f.id);
    serie = { ids, i: 0 };
    allerAFiche(ids[0]);
  };
}

function appuiJeu() { return false; }
// La fiche monte du bas sous le doigt : un deuxième appui rapide ne doit pas toucher ce qu'elle contient
let feuilleMuetteJusqua = 0;
['pointerdown', 'pointerup', 'click'].forEach((t) => document.addEventListener(t, (e) => {
  if (performance.now() < feuilleMuetteJusqua && (feuille.contains(e.target) || voile.contains(e.target))) { e.preventDefault(); e.stopPropagation(); }
}, true));
// Règle des appuis, la même partout, au doigt comme à la souris :
//  - un appui sur un nom ouvre sa fiche ; la fermer rend la frise entière (plus de nom choisi) ;
//  - deux appuis ailleurs zooment une fois à cet endroit ;
//  - le deuxième appui d'un double appui ne refait jamais l'action d'un appui simple.
// Avant, le premier appui choisissait le nom : les noms se réorganisaient autour de lui et le
// deuxième appui tombait souvent sur un autre nom, sur du vide ou sur la fiche qui montait.
function appui(x, y) {
  if (appuiJeu(x, y)) return;
  const maintenant = performance.now();
  if (maintenant - dernierAppui.t < 320 && Math.hypot(x - dernierAppui.x, y - dernierAppui.y) < 40) {
    const zoomer = dernierAppui.zoom;
    dernierAppui = { t: 0, x, y, zoom: false };
    if (zoomer) zoomerAnime(VERTICAL ? y : x, 1, zoomParAppui(), null, VERTICAL ? x : y, false);
    return;
  }
  // Un deuxième appui juste après zoomera, sauf si le premier a déjà fait quelque chose
  dernierAppui = { t: maintenant, x, y, zoom: false };
  if (!modeLiens && appuiRail(x, y)) return;
  if (appuiSurLeTemps(x, y)) return;
  // Nom d'une épingle, en bas : un appui ouvre Familles, déplié sur sa famille
  const nomEp = !modeLiens && zonesNomsFam.find((q) => q.epingle && x >= q.x && x <= q.x + q.w && y >= q.y && y <= q.y + q.h);
  if (nomEp) { const info = infoEpingle(nomEp.id); ouvrirFamilles(info && info.famId); return; }
  // Bande épinglée vide : un appui réaffiche ses sous-catégories
  const vide = !modeLiens && zonesVides.find((q) => x >= q.x && x <= q.x + q.w && y >= q.y && y <= q.y + q.h);
  if (vide) { afficherRubsDe(vide.id); return; }
  const dansFrise = VERTICAL ? x > RUBAN && x < W - HAUT_VIE : y > zHaut() && y < zBas();
  const zone = dansFrise && zoneSous(x, y);
  // Ligne des points sans nom : un appui zoome à cet endroit, les noms apparaissent
  const pt = !zone && dansFrise && zonesPoints.find((q) => y >= q.y && y <= q.y + q.h && x >= q.x0 && x <= q.x1);
  if (pt) { zoomerAnime(x, 1, zoomParAppui(), null, y, false); return; }
  if (zone) {
    if (modeLiens) { ouvrirDepuisLiens(zone.id); return; }
    ouvrirFiche(zone.id);
    feuilleMuetteJusqua = maintenant + 400;
    return;
  }
  dernierAppui.zoom = true;
  if (vue.couloir) { vue.couloir = false; demanderDessin(); }
  else if (vue.choix && feuilleType !== 'fiche' && !modeLiens) { vue.choix = null; demanderDessin(); }
}

toile.addEventListener('wheel', (e) => {
  e.preventDefault();
  cancelAnimationFrame(animElan);
  if (e.ctrlKey) { zoomerEn(VERTICAL ? ((e.clientY - toileHaut) / ECH) : (e.clientX / ECH), Math.exp(e.deltaY * 0.01)); return; }
  const dAxe = VERTICAL ? e.deltaY : e.deltaX, dTravers = VERTICAL ? e.deltaX : e.deltaY;
  vue.c += dAxe / longueurUtile() * vue.s;
  if (dansZoneVies((e.clientY - toileHaut) / ECH)) vue.oyV = Math.max(0, Math.min(oyVMax, vue.oyV + dTravers));
  else vue.oy += dTravers;
  if (Math.abs(dTravers) > 1) montrerNoms();
  borner();
  demanderDessin();
  memoriserVue();
}, { passive: false });

let attenteVue = 0;
function memoriserVue() {
  clearTimeout(attenteVue);
  attenteVue = setTimeout(() => { donnees.vue = { c: vue.c, s: vue.s, oy: vue.oy }; sauvegarder(); }, 400);
}

/* ---------- Feuille qui monte du bas ---------- */

const feuille = document.getElementById('feuille');
const contenu = document.getElementById('contenu');
const voile = document.getElementById('voile');
let feuilleType = null;
// Niveau de la feuille du bas (voir la poignée plus bas)
const NIVEAUX = ['grand', 'moyen', 'reduit'];
const HAUT_REDUIT = 62;
let niveauFeuille = 'moyen', hautMoyen = 300;

// Les réglages s'ouvrent dans une fenêtre au centre ; le reste monte du bas
let feuilleOuverteA = 0;
function ouvrirFeuille(type, html) {
  feuilleOuverteA = performance.now();
  if (modeLiens) quitterLiens();
  if (type !== 'fiche') finTrajet(false);
  const fenetre = type === 'reglages' || type === 'aide';
  if (feuille.classList.contains('fenetre') !== fenetre) {
    feuille.classList.add('glisse');
    if (feuille.classList.contains('ouvert')) feuille.classList.remove('ouvert');
    feuille.classList.toggle('fenetre', fenetre);
    voile.classList.toggle('fort', fenetre);
    void feuille.offsetHeight;
    feuille.classList.remove('glisse');
  }
  if (type === 'familles' && feuilleType !== 'familles') filtresALOuverture = signatureFiltres();
  const quitteFamilles = feuilleType === 'familles' && type !== 'familles';
  // Le panneau des familles redessiné sur lui-même garde sa position
  const garder = type === 'familles' && feuilleType === 'familles' ? contenu.scrollTop : 0;
  // Une autre feuille, ou une feuille réduite qui reçoit du nouveau : niveau moyen
  if (fenetre || type !== feuilleType || niveauFeuille === 'reduit') poserNiveau('moyen');
  feuilleType = type;
  if (quitteFamilles) apresPanneauFamilles();
  contenu.innerHTML = html;
  contenu.scrollTop = garder;
  void feuille.offsetHeight;
  feuille.classList.add('ouvert'); feuille.setAttribute('aria-hidden', 'false');
  suivreFeuille();
  voile.classList.toggle('ouvert', niveauFeuille !== 'reduit');
  synchroRetour();
}
// Saisie en cours : le premier geste de fermeture prévient, le second abandonne la fiche
let formulaireDepart = '', abandonDemande = 0;
const valeursFormulaire = () => ['f-n', 'f-a', 'f-b', 'f-t'].map((id) => (document.getElementById(id) || {}).value || '').join('|');
function fermerSiPossible() {
  if (feuilleType === 'formulaire' && valeursFormulaire() !== formulaireDepart && performance.now() - abandonDemande > 3000) {
    abandonDemande = performance.now();
    message('Fiche non enregistrée : refaites le geste pour l’abandonner');
    return;
  }
  fermerFeuille();
}
function fermerFeuille() {
  finTrajet(false);
  const quitteFamilles = feuilleType === 'familles';
  // Fiche fermée : plus de nom choisi, la frise redevient entière (ni grisé, ni fils, ni pastille des liens).
  // « Voir l'époque » garde le nom : son couloir en a besoin.
  if (feuilleType === 'fiche' && !vue.couloir && !modeLiens) { vue.choix = null; demanderDessin(); }
  feuilleType = null;
  if (quitteFamilles) apresPanneauFamilles();
  pileFiches.length = 0;
  serie = null;
  synchroRetour();
  feuille.classList.remove('ouvert'); feuille.setAttribute('aria-hidden', 'true');
  voile.classList.remove('ouvert');
  feuille.style.transform = '';
  poserNiveau('moyen');
}
// Bouton Retour du téléphone : il ferme ce qui est ouvert, ou revient à la fiche d'avant,
// au lieu de quitter l'appli. Une seule entrée d'historique tant que quelque chose est ouvert ;
// le délai laisse passer les enchaînements (recherche fermée puis fiche ouverte).
const pileFiches = [];
let pileEpoque = null;
// Série de fiches ouverte depuis la recherche : on passe d'un résultat à l'autre avec ‹ › ou en glissant
let serie = null;
let entreeRetour = false, ignorerRetour = false, attenteRetour = 0;
function quelqueChoseOuvert() { return !!feuilleType || rechercheOuverte || (typeof quiz !== 'undefined' && !!quiz) || !!modeLiens; }
function synchroRetour() {
  clearTimeout(attenteRetour);
  attenteRetour = setTimeout(() => {
    const ouvert = quelqueChoseOuvert();
    if (ouvert && !entreeRetour) { history.pushState({ frise: 1 }, ''); entreeRetour = true; }
    else if (!ouvert && entreeRetour) { entreeRetour = false; ignorerRetour = true; history.back(); }
  }, 80);
}
window.addEventListener('popstate', () => {
  if (ignorerRetour) { ignorerRetour = false; return; }
  entreeRetour = false;
  if (feuilleType === 'fiche' && pileFiches.length) ficheAvant();
  else if (feuilleType) fermerSiPossible();
  else if (rechercheOuverte) basculerRecherche(false);
  else if (typeof quiz !== 'undefined' && quiz) arreterJeu();
  else if (modeLiens) quitterLiens();
  synchroRetour();
});

// Le clic qui suit un appui sur la frise ne doit pas refermer la fiche qu'il vient d'ouvrir
voile.addEventListener('click', () => {
  // Un appui pendant le trajet vers une fiche liée l'arrête et remonte la fiche
  if (trajet) { cancelAnimationFrame(animVisee); finTrajet(false); return; }
  if (performance.now() - feuilleOuverteA > 450) fermerSiPossible();
});
document.getElementById('fermer').addEventListener('click', fermerSiPossible);

// Trois niveaux pour la feuille du bas : grand, moyen, réduit (la ligne du titre seule, la frise reste utilisable).
// On tire la poignée : elle se cale sur le niveau le plus proche ; un geste vif passe au niveau suivant.
// Sous le niveau réduit, la feuille se ferme. Un appui sur la poignée : moyen ↔ grand ; sur une feuille réduite : moyen.
function hautGrand() { return feuille.classList.contains('grand') ? feuille.offsetHeight : Math.round(innerHeight * 0.88); }
function poserNiveau(n) {
  if (feuille.classList.contains('fenetre')) n = 'moyen';
  if (niveauFeuille === 'moyen' && n !== 'moyen' && feuille.classList.contains('ouvert')) hautMoyen = feuille.offsetHeight;
  niveauFeuille = n;
  feuille.classList.toggle('grand', n === 'grand');
  feuille.classList.toggle('reduit', n === 'reduit');
  // Réduite, la feuille laisse la frise libre : pas de voile
  if (feuilleType) voile.classList.toggle('ouvert', n !== 'reduit');
  suivreFeuille();
}
const poignee = document.getElementById('poignee');
let tirage = null;
poignee.addEventListener('pointerdown', (e) => {
  if (feuille.classList.contains('fenetre')) return;
  if (niveauFeuille === 'moyen') hautMoyen = feuille.offsetHeight;
  const h = feuille.offsetHeight;
  tirage = { y0: e.clientY, h, vu0: niveauFeuille === 'reduit' ? HAUT_REDUIT : h, trace: [{ t: performance.now(), y: e.clientY }] };
  poignee.setPointerCapture(e.pointerId); feuille.classList.add('glisse');
});
poignee.addEventListener('pointermove', (e) => {
  if (!tirage) return;
  const dy = e.clientY - tirage.y0;
  tirage.trace.push({ t: performance.now(), y: e.clientY }); if (tirage.trace.length > 6) tirage.trace.shift();
  const vu = Math.max(0, tirage.vu0 - dy);
  // Plus haut que la feuille elle-même : on l'allonge ; plus bas : on la fait descendre
  if (vu > tirage.h && niveauFeuille !== 'grand') { feuille.style.height = Math.min(hautGrand(), vu) + 'px'; feuille.style.maxHeight = 'none'; feuille.style.transform = 'translateY(0)'; }
  else { feuille.style.height = ''; feuille.style.maxHeight = ''; feuille.style.transform = 'translateY(' + Math.max(0, tirage.h - vu) + 'px)'; }
  demanderDessin();
});
function finPoignee(e) {
  if (!tirage) return;
  const t = tirage; tirage = null;
  const dy = e.clientY - t.y0;
  const a = t.trace[0], b = t.trace[t.trace.length - 1];
  const vitesse = b.t - a.t > 0 ? (b.y - a.y) / (b.t - a.t) : 0;
  feuille.classList.remove('glisse');
  feuille.style.transform = ''; feuille.style.height = ''; feuille.style.maxHeight = '';
  const i = NIVEAUX.indexOf(niveauFeuille);
  let cible;
  if (Math.abs(dy) < 8) cible = niveauFeuille === 'moyen' ? 'grand' : 'moyen';
  else if (Math.abs(vitesse) > 0.6) cible = vitesse > 0 ? NIVEAUX[i + 1] || 'ferme' : NIVEAUX[Math.max(0, i - 1)];
  else {
    // Le niveau le plus proche de la hauteur laissée visible
    const vu = t.vu0 - dy;
    const hauteurs = { grand: hautGrand(), moyen: hautMoyen, reduit: HAUT_REDUIT, ferme: 0 };
    cible = Object.keys(hauteurs).reduce((m, k) => Math.abs(hauteurs[k] - vu) < Math.abs(hauteurs[m] - vu) ? k : m, 'moyen');
  }
  if (cible === 'ferme') { fermerSiPossible(); return; }
  poserNiveau(cible);
}
poignee.addEventListener('pointerup', finPoignee);
poignee.addEventListener('pointercancel', finPoignee);
// Feuille réduite : un appui n'importe où dessus (sauf ×) la remonte, sans déclencher ce qu'il y a dessous
feuille.addEventListener('click', (e) => {
  if (niveauFeuille !== 'reduit' || e.target.closest('#fermer') || e.target.closest('#poignee')) return;
  e.preventDefault(); e.stopPropagation();
  poserNiveau('moyen');
}, true);

// Nom du site d'une source (« fr.wikipedia.org »), ou rien si l'adresse n'est pas valable
function hoteSource(s) {
  if (!/^https:\/\//.test(s || '')) return '';
  try { return new URL(s).hostname.replace(/^www\./i, ''); } catch (err) { return ''; }
}
const echapper = (t) => String(t).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

/* ---------- Fiche ---------- */

function ouvrirFiche(id, retour, dansSerie) {
  const f = donnees.fiches.find((x) => x.id === id);
  if (!f) return;
  // Une fiche ouverte hors de la série (Au même moment, Liens…) quitte la série
  if (serie && !dansSerie && serie.ids[serie.i] !== id) serie = null;
  // Après « Voir son époque », une fiche ouverte depuis la frise garde le chemin parcouru :
  // le bouton du haut ramène à la fiche dont on regardait l'époque.
  if (pileEpoque && vue.couloir && feuilleType !== 'fiche' && !retour && !dansSerie) {
    pileFiches.splice(0, pileFiches.length, ...pileEpoque);
    if (pileFiches[pileFiches.length - 1] === id) pileFiches.pop();
  }
  pileEpoque = null;
  if (!retour && !dansSerie && feuilleType === 'fiche' && vue.choix && vue.choix !== id) {
    pileFiches.push(vue.choix);
    if (pileFiches.length > 40) pileFiches.shift();
  }
  const avant = pileFiches.length ? donnees.fiches.find((x) => x.id === pileFiches[pileFiches.length - 1]) : null;
  vue.choix = id;
  vue.couloir = false;
  demanderDessin();
  const fam = FAM[f.f];
  const A = f.a, B = f.b != null ? f.b : f.a;
  const contemporains = donnees.fiches.filter((o) => o.p && o.b != null && o.id !== f.id && o.a <= B && o.b >= A)
    .sort((p, q) => q.i - p.i || p.a - q.a).slice(0, 14);
  const naissance = /^-?\d{1,4}$/.test(reglages.naissance) ? +reglages.naissance : null;
  let age = '';
  if (naissance != null && f.b == null) {
    const d = Math.floor(A) - naissance;
    age = d < 0 ? 'Avant votre naissance' : 'Vous aviez ' + d + ' ans';
  }
  const carres = [1, 2, 3, 4, 5].map((k) => '<i style="' + (k <= f.i ? 'background:' + fam.couleur : '') + '"></i>').join('');
  const puces = contemporains.map((o) => {
    const info = f.b != null ? (o.ec ? formatAn(o.a) + '–' : formatAn(o.a) + '–' + formatAn(o.b)) : Math.floor(A - o.a) + ' ans';
    return '<button class="puce" data-va="' + o.id + '"><b>' + echapper(o.n) + '</b> <span>' + info + '</span></button>';
  }).join('');
  const barreSerie = serie ? '<div class="serie" role="group" aria-label="Résultats de la recherche">' +
    '<button class="serie-bouton precedent" id="serie-avant" aria-label="Résultat précédent"' + (serie.i > 0 ? '' : ' disabled') + '></button>' +
    '<span class="serie-rang">' + (serie.i + 1) + ' / ' + serie.ids.length + '</span>' +
    '<button class="serie-bouton" id="serie-apres" aria-label="Résultat suivant"' + (serie.i < serie.ids.length - 1 ? '' : ' disabled') + '></button></div>' : '';
  ouvrirFeuille('fiche', barreSerie +
    (avant && !serie ? '<button class="fiche-avant" id="fiche-avant">' + echapper(avant.n) + '</button>' : '') +
    '<div class="fiche"><div class="gauche">' +
    '<div class="famille" style="color:' + fam.couleur + '"><span class="carre" style="background:' + fam.couleur + '"></span>' + echapper(fam.nom) + (f.r ? ' · ' + echapper(f.r) : '') + (nomsPays(f) ? '<span class="pays-fiche">' + echapper(nomsPays(f)) + '</span>' : '') + '</div>' +
    carteFiche(f, fam.couleur) + '<h2>' + echapper(f.n) + '</h2>' +
    '<div class="ligne-date">' + echapper(texteDates(f)) + (f.p && f.b != null ? ' <span class="age-vie">' + (f.ec ? ageDe(f) + ' ans aujourd’hui' : ageDe(f) + ' ans à sa mort') + '</span>' : '') +
    (!f.p && f.b != null && f.b > f.a ? ' <span class="age-vie">' + (f.ec ? 'depuis ' : '') + texteDuree(f.a, f.b, auJour(f.at) && auJour(f.bt), f.at, f.bt) + '</span>' : '') + ' <span class="importance" aria-label="Importance ' + f.i + ' sur 5">' + carres + '</span></div>' +
    (f.pl && f.pa != null && f.pb != null ? '<div class="ligne-periode">' + echapper(f.pl) + ' : ' + echapper(f.pat) + ' – ' + echapper(f.pbt) +
      ' <span class="age-vie">' + (f.pec ? 'depuis ' : '') + texteDuree(f.pa, f.pb, auJour(f.pat) && auJour(f.pbt), f.pat, f.pbt) + '</span></div>' : '') +
    (f.t ? '<p class="texte">' + echapper(f.t) + '</p>' : '') +
    '<p class="source">' +
    (hoteSource(f.s) ? '<a href="' + echapper(f.s) + '" target="_blank" rel="noopener">Source : ' + echapper(hoteSource(f.s)) + '</a> · ' : '') +
    '<a href="https://fr.wikipedia.org/w/index.php?go=Go&amp;search=' + encodeURIComponent(f.n) + '" target="_blank" rel="noopener">Wikipédia</a></p>' +
    (age ? '<div class="age">' + age + '</div>' : '') +
    '<div class="actions"><button class="bouton plein" id="voir-epoque">Voir son époque</button>' +
    '<button class="bouton discret" id="modifier">Modifier</button></div>' +
    '<div class="ligne actions-appr">' + blocFicheApprendre(f, 'boutons') + '</div>' +
    '</div><div class="droite">' + blocFicheApprendre(f, 'suite') +
    '<p class="petit-titre" data-i="personnes">' + (contemporains.length ? (f.b != null ? 'Vivaient en même temps' : 'Vivaient à ce moment') : 'Aucune vie enregistrée à cette époque') + '</p>' +
    '<div class="puces">' + puces + '</div></div></div>');
  document.getElementById('voir-epoque').onclick = () => {
    const chemin = pileFiches.concat(f.id).slice(-40);
    vue.couloir = true; fermerFeuille(); pileEpoque = chemin; centrerSur(f, false);
  };
  document.getElementById('modifier').onclick = () => ouvrirFormulaire(f);
  contenu.querySelectorAll('[data-va]').forEach((b) => { b.onclick = () => allerAFiche(b.dataset.va); });
  if (avant && !serie) document.getElementById('fiche-avant').onclick = ficheAvant;
  if (serie) {
    document.getElementById('serie-avant').onclick = () => pasSerie(-1);
    document.getElementById('serie-apres').onclick = () => pasSerie(1);
  }
  brancherFicheApprendre(f);
}

// Ouvre une fiche et amène son nom dans la partie de la frise qui reste visible au-dessus d'elle
function allerAFiche(id, retour) {
  const f = donnees.fiches.find((x) => x.id === id);
  if (!f) return;
  if (reglages.masquees.includes(f.f) || (f.r && reglages.rubMasquees.includes(f.r)) || (f.p && reglages.sansPersonnages)) {
    if (f.p) reglages.sansPersonnages = false;
    reglages.masquees = reglages.masquees.filter((x) => x !== f.f);
    reglages.rubMasquees = reglages.rubMasquees.filter((x) => x !== f.r);
    sauvegarder();
    message('« ' + f.n + ' » était masquée : sa catégorie est de nouveau affichée');
  }
  // D'une fiche à une autre (lien, contemporain, retour) : la fiche descend le temps du trajet
  const voyage = feuilleType === 'fiche' && !calme();
  ouvrirFiche(id, retour);
  if (voyage) debutTrajet(f);
  viserFiche(f, voyage);
}

// Trajet entre deux fiches : la fiche s'efface vers le bas, la frise se déplace, puis la fiche remonte
const mouvementReduit = matchMedia('(prefers-reduced-motion: reduce)');
// Moins d'animations : choisi dans les réglages, ou demandé par le téléphone
function calme() { return !!reglages.calme || mouvementReduit.matches; }
let trajet = null;
function debutTrajet(f) {
  trajet = { id: f.id };
  document.body.classList.add('en-route');
  suivreFeuille();
}
function finTrajet(signaler) {
  if (!trajet) return;
  const id = trajet.id;
  trajet = null;
  document.body.classList.remove('en-route');
  suivreFeuille();
  if (signaler) { eclat = { id, t0: performance.now() }; demanderDessin(); }
}
function pasSerie(sens) {
  if (!serie) return;
  const i = serie.i + sens;
  if (i < 0 || i >= serie.ids.length) return;
  const f = donnees.fiches.find((x) => x.id === serie.ids[i]);
  if (!f) return;
  serie.i = i;
  ouvrirFiche(f.id, false, true);
  viserFiche(f);
}
// Glisser à gauche ou à droite sur une fiche de la série : résultat suivant ou précédent.
// Un geste qui part du bord de l'écran est laissé au geste Retour d'Android.
let departGlisse = null;
contenu.addEventListener('touchstart', (e) => {
  const t = e.touches[0];
  departGlisse = serie && feuilleType === 'fiche' && e.touches.length === 1 && t.clientX > 28 && t.clientX < innerWidth - 28
    ? { x: t.clientX, y: t.clientY, quand: performance.now() } : null;
}, { passive: true });
contenu.addEventListener('touchend', (e) => {
  if (!departGlisse) return;
  const t = e.changedTouches[0], dx = t.clientX - departGlisse.x, dy = t.clientY - departGlisse.y;
  const rapide = performance.now() - departGlisse.quand < 600;
  departGlisse = null;
  if (rapide && Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(dy)) pasSerie(dx < 0 ? 1 : -1);
}, { passive: true });
function ficheAvant() {
  while (pileFiches.length) {
    const id = pileFiches.pop();
    if (donnees.fiches.some((x) => x.id === id)) { allerAFiche(id, true); return; }
  }
  fermerFeuille();
}

function centrerSur(f, ajusterZoom) {
  const debut = f.a, fin = f.b != null ? f.b : f.a;
  if (ajusterZoom) {
    const maxS = ECART_PAR_IMPORTANCE[f.i];
    vue.s = Math.min(vue.s, maxS);
    if (f.b != null) vue.s = Math.min(Math.max(vue.s, (fin - debut) * 1.6), Math.max(maxS, (fin - debut) * 1.6));
  }
  vue.c = (debut + fin) / 2;
  borner();
  // Fait défiler jusqu'au couloir de la famille
  const masquees = new Set(reglages.masquees);
  if (masquees.has(f.f)) { reglages.masquees = reglages.masquees.filter((x) => x !== f.f); sauvegarder(); }
  dessiner(performance.now());
  const zone = zonesTouche.find((z) => z.id === f.id);
  if (VERTICAL) {
    if (zone && (zone.x < RUBAN + 4 || zone.x + zone.w > W - HAUT_VIE - 4)) { vue.oy += zone.x - RUBAN - 20; borner(); }
  } else if (zone && zone.ruban) {
    if (zone.y < zoneVies.haut + zoneVies.ph || zone.y > zoneVies.bas - 20) vue.oyV = Math.max(0, Math.min(oyVMax, vue.oyV + zone.y - (zoneVies.haut + zoneVies.bas) / 2));
  } else if (zone && (zone.y < zHaut() + 10 || zone.y > zBas() - 40)) { vue.oy += zone.y - (zHaut() + zBas()) / 2; borner(); }
  memoriserVue();
  demanderDessin();
}

// Appui sur un nom : la frise zoome en douceur sur la période de la fiche,
// et la garde visible au-dessus de la fiche ouverte en bas de l'écran
let animVisee = 0;
function viserFiche(f, voyage) {
  cancelAnimationFrame(animElan);
  cancelAnimationFrame(animVisee);
  const fini = () => { memoriserVue(); if (voyage) finTrajet(true); };
  const A = f.a, B = f.b != null ? f.b : f.a;
  const duree = B - A;
  // Une durée remplit environ les deux tiers de l'écran ; un événement : une trentaine d'années autour
  let s1 = Math.max(1.5, duree > 0.5 ? duree * 1.5 : Math.min(vue.s, 30));
  // Partie de l'écran encore visible au-dessus de la fiche
  const hautFeuille = feuille.classList.contains('ouvert') ? (niveauFeuille === 'reduit' ? HAUT_REDUIT : feuille.offsetHeight) / ECH : 0;
  const basVisible = Math.max(H * 0.35, H - hautFeuille);
  // En vertical, le temps descend : la période doit tenir dans la partie visible au-dessus de la fiche
  if (VERTICAL && duree > 0.5) s1 = Math.max(s1, duree * longueurUtile() / Math.max(80, basVisible - 50));
  const c0 = vue.c, s0 = vue.s, t0 = performance.now();
  noterSaut((A + B) / 2, s1);
  const cible = (s) => {
    if (!VERTICAL) return (A + B) / 2;
    // Frise verticale : le milieu de la période au milieu de la partie visible
    const p = (basVisible - 10) / 2;
    return (A + B) / 2 + s / 2 - (p - MARGE) / longueurUtile() * s;
  };
  // En trajet, la frise prend de la hauteur pour montrer d'où l'on part et où l'on va
  const bosse = voyage ? Math.max(0, Math.log(Math.abs(cible(s1) - c0) * 1.3) - (Math.log(s0) + Math.log(s1)) / 2) : 0;
  const T = voyage ? Math.min(1100, 520 + 160 * bosse) : 380;
  const pas = (maintenant) => {
    const k = calme() ? 1 : Math.min(1, (maintenant - t0) / T);
    const e = voyage ? (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2) : 1 - Math.pow(1 - k, 3);
    vue.s = Math.exp(Math.log(s0) + (Math.log(s1) - Math.log(s0)) * e + bosse * 4 * e * (1 - e));
    vue.c = c0 + (cible(vue.s) - c0) * e;
    borner();
    dessiner(maintenant);
    if (k < 1) { animVisee = requestAnimationFrame(pas); return; }
    // Puis on fait défiler jusqu'à la ligne ou la colonne de la fiche
    const zone = zonesTouche.find((z) => z.id === f.id);
    if (!zone) { fini(); return; }
    if (zone.ruban) {
      if (zone.y < zoneVies.haut + zoneVies.ph || zone.y > zoneVies.bas - 20) vue.oyV = Math.max(0, Math.min(oyVMax, vue.oyV + zone.y - (zoneVies.haut + zoneVies.bas) / 2));
      dessiner(performance.now()); fini(); return;
    }
    const oy0 = vue.oy;
    const oy1 = VERTICAL
      ? (zone.x < RUBAN + 4 || zone.x + zone.w > W - HAUT_VIE - 4 ? oy0 + zone.x - RUBAN - 30 : oy0)
      : oy0 + zone.y - (zHaut() + Math.min(basVisible, zBas(), zoneVies ? zoneVies.haut : Infinity)) / 2 + 12;
    const t1 = performance.now();
    const defile = (m) => {
      const q = Math.min(1, (m - t1) / 220);
      vue.oy = oy0 + (oy1 - oy0) * (1 - Math.pow(1 - q, 3));
      borner();
      dessiner(m);
      if (q < 1) animVisee = requestAnimationFrame(defile); else fini();
    };
    animVisee = requestAnimationFrame(defile);
  };
  animVisee = requestAnimationFrame(pas);
}

/* ---------- Ajouter ou modifier une fiche ---------- */

function ouvrirFormulaire(f) {
  const nouvelle = !f;
  const etat = f ? { ...f } : { n: '', f: 'rep', at: '', bt: '', i: 3, p: false, t: '' };
  const champsDate = (v) => echapper(v || '');
  ouvrirFeuille('formulaire',
    '<p class="titre-feuille" data-i="' + (nouvelle ? 'plus' : 'crayon') + '">' + (nouvelle ? 'Nouvelle fiche' : 'Modifier la fiche') + '</p>' +
    '<div class="formulaire">' +
    '<label>Titre court<input id="f-n" maxlength="60" value="' + echapper(etat.n) + '" placeholder="Ex. : Naissance de Proust"></label>' +
    '<label>Début<input id="f-a" inputmode="text" value="' + champsDate(etat.at) + '" placeholder="1871 ou 10/07/1871"></label>' +
    '<label>Fin, si durée<input id="f-b" inputmode="text" value="' + champsDate(etat.bt) + '" placeholder="1922"></label>' +
    '<div class="large grille-couleurs" id="f-familles" role="group" aria-label="Famille">' +
    FAMILLES.map((x) => '<button type="button" class="choix-couleur" data-fam="' + x.id + '" aria-pressed="' + (x.id === etat.f) + '"><i style="background:' + x.couleur + '"></i>' + echapper(x.nom) + '</button>').join('') +
    '</div>' +
    '<div class="large ligne"><span class="petit-titre" style="margin:0 6px 0 0">Importance</span><span id="f-imp" class="ligne">' +
    [1, 2, 3, 4, 5].map((k) => '<button class="niveau' + (k <= etat.i ? ' oui' : '') + '" data-imp="' + k + '" aria-label="Importance ' + k + '"><i></i></button>').join('') +
    '</span><label class="coche" style="margin-left:16px"><input type="checkbox" id="f-p"' + (etat.p ? ' checked' : '') + '> C’est une vie (une personne)</label></div>' +
    '<label class="large">Pays<select id="f-pays"><option value="">Aucun</option>' +
    (typeof PAYS_NOMS !== 'undefined' ? Object.entries(PAYS_NOMS).sort((p, q) => p[1].localeCompare(q[1], 'fr')).map(([c, n]) =>
      '<option value="' + c + '"' + (paysDe(etat).split(',')[0] === c ? ' selected' : '') + '>' + drapeau(c) + ' ' + echapper(n) + '</option>').join('') : '') +
    '</select></label>' +
    '<textarea id="f-t" maxlength="600" placeholder="Quelques lignes pour la fiche (facultatif)">' + echapper(etat.t || '') + '</textarea>' +
    '</div>' +
    '<p class="aide">Dates : 1815, 6/1815, 18/06/1815, 18 juin 1815, −3300 ou « vers 1450 » ; « aujourd’hui » pour ce qui dure encore. Plus l’importance est haute, plus la fiche reste visible quand on dézoome.</p>' +
    '<div class="actions"><button class="bouton plein" id="f-ok">' + (nouvelle ? 'Ajouter à la frise' : 'Enregistrer') + '</button>' +
    (nouvelle ? '' : '<button class="bouton danger" id="f-suppr">Supprimer</button>') +
    '<span class="erreur" id="f-erreur"></span></div>' +
    (ficheOrigine(f) ? '<p class="aide">Vous avez modifié cette fiche : elle ne reçoit plus les corrections des mises à jour.</p>' +
      '<div class="actions"><button class="bouton discret" id="f-origine">Revenir à la fiche d’origine</button></div>' : ''));

  formulaireDepart = valeursFormulaire(); abandonDemande = 0;
  contenu.querySelectorAll('[data-fam]').forEach((b) => {
    b.onclick = () => {
      etat.f = b.dataset.fam;
      contenu.querySelectorAll('[data-fam]').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
    };
  });
  contenu.querySelectorAll('[data-imp]').forEach((b) => {
    b.onclick = () => {
      etat.i = +b.dataset.imp;
      contenu.querySelectorAll('[data-imp]').forEach((x) => x.classList.toggle('oui', +x.dataset.imp <= etat.i));
    };
  });
  document.getElementById('f-ok').onclick = () => {
    const erreur = document.getElementById('f-erreur');
    const n = document.getElementById('f-n').value.trim();
    const da = lireDate(document.getElementById('f-a').value);
    const brutB = document.getElementById('f-b').value.trim();
    const db = brutB ? lireDate(brutB) : null;
    if (!n) { erreur.textContent = 'Il manque le titre.'; return; }
    if (!da) { erreur.textContent = 'La date de début n’est pas lisible.'; return; }
    if (brutB && !db) { erreur.textContent = 'La date de fin n’est pas lisible.'; return; }
    if (db && db.a < da.a) { erreur.textContent = 'La fin doit venir après le début.'; return; }
    const fiche = {
      id: f ? f.id : 'u' + Date.now().toString(36), n, f: etat.f, a: da.a, at: da.texte,
      b: db ? db.a : null, bt: db ? db.texte : '', ec: !!(db && db.ec), i: etat.i,
      p: document.getElementById('f-p').checked && !!db, t: document.getElementById('f-t').value.trim(), ex: f ? !!f.ex : false,
    };
    // Une fiche du catalogue modifiée ici n'est plus remplacée par les mises à jour
    if (f && f.k) Object.assign(fiche, { k: f.k, r: f.r, s: f.s || '', perso: true });
    // La période secondaire d'une fiche (règne, construction…) n'est pas dans le formulaire : on la garde
    if (f && f.pl) Object.assign(fiche, { pl: f.pl, pa: f.pa, pat: f.pat, pb: f.pb, pbt: f.pbt, pec: !!f.pec });
    // Pays : on garde les pays secondaires du catalogue si le premier n'a pas changé
    const choixPays = document.getElementById('f-pays').value;
    const avant = f ? paysDe(f) : '';
    fiche.pays = choixPays && avant.split(',')[0] === choixPays ? avant : choixPays;
    if (f) donnees.fiches[donnees.fiches.findIndex((x) => x.id === f.id)] = fiche;
    else donnees.fiches.push(fiche);
    sauvegarder();
    largeurs.clear();
    centrerSur(fiche, true);
    ouvrirFiche(fiche.id);
    message(nouvelle ? 'Fiche ajoutée et enregistrée' : 'Modifications enregistrées');
  };
  const origine = document.getElementById('f-origine');
  if (origine) origine.onclick = () => {
    if (origine.dataset.sur !== 'oui') { origine.dataset.sur = 'oui'; origine.textContent = 'Toucher encore : vos modifications seront perdues'; return; }
    const fiche = depuisCatalogue(ficheOrigine(f));
    donnees.fiches[donnees.fiches.findIndex((x) => x.id === f.id)] = fiche;
    sauvegarder();
    largeurs.clear();
    centrerSur(fiche, true);
    ouvrirFiche(fiche.id);
    message('Fiche d’origine remise');
  };
  const suppr = document.getElementById('f-suppr');
  if (suppr) suppr.onclick = () => {
    if (suppr.dataset.sur !== 'oui') { suppr.dataset.sur = 'oui'; suppr.textContent = 'Toucher encore pour supprimer définitivement'; return; }
    donnees.fiches = donnees.fiches.filter((x) => x.id !== f.id);
    // Une fiche du catalogue supprimée ne revient pas à la mise à jour suivante
    if (f.k) donnees.supprimees = [...new Set([...(donnees.supprimees || []), f.id])];
    vue.choix = null; vue.couloir = false;
    sauvegarder(); fermerFeuille(); demanderDessin();
    message('Fiche supprimée');
  };
}

/* ---------- Familles affichées ---------- */


// Familles dépliées dans le panneau : gardées tant que l'appli reste ouverte
const deplies = new Set();
const SVG_EPINGLE = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M7.5 3h5M8.5 3v5L5.5 11h9l-3-3V3M10 11v6"/></svg>';
const SVG_FLECHE = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5.5 8 10 12.5 14.5 8"/></svg>';
function boutonEpingle(cle, nom) {
  const on = reglages.epinglees.includes(cle);
  return '<button class="lf-epingle" data-epi="' + echapper(cle) + '" aria-pressed="' + on + '" aria-label="' + (on ? 'Retirer l’épingle de ' : 'Épingler en bas ') + echapper(nom) + '">' + SVG_EPINGLE + '</button>';
}
// Rond : met en avant (le reste pâlit), un seul à la fois
function ligneTheme(t, couleur) {
  const on = reglages.themeFiches === t.id;
  const nb = donnees.fiches.filter((f) => dansTheme(t, f)).length;
  return '<div class="ligne-fam' + (couleur ? ' sous' : '') + '"><button class="lf-choix" data-theme="' + t.id + '" aria-pressed="' + on + '">' +
    '<span class="rond" style="--c:' + (couleur || 'var(--encre)') + '"></span><span class="lf-nom">' + echapper(t.nom) + '</span><span class="lf-nb">' + nb + '</span></button>' +
    boutonEpingle('t:' + t.id, t.nom) + '</div>';
}
function ouvrirFamilles(deplier) {
  if (deplier && FAM[deplier]) deplies.add(deplier);
  const masquees = new Set(reglages.masquees), rubMasquees = new Set(reglages.rubMasquees);
  const parFamille = new Map();
  const imp = impChoisie();
  for (const f of donnees.fiches) {
    if (!f.r) continue;
    if (!parFamille.has(f.f)) parFamille.set(f.f, new Map());
    const m = parFamille.get(f.f);
    m.set(f.r, (m.get(f.r) || 0) + (f.i >= imp ? 1 : 0));
  }
  const ligneFamille = (x) => {
    const on = !masquees.has(x.id), ouvert = deplies.has(x.id);
    const nb = donnees.fiches.filter((f) => f.f === x.id && f.i >= imp).length;
    const rubs = parFamille.has(x.id) ? [...parFamille.get(x.id)].sort((p, q) => p[0].localeCompare(q[0], 'fr')) : [];
    const cachees = rubs.filter(([r]) => rubMasquees.has(r)).length;
    return '<div class="ligne-fam"><button class="lf-choix" data-fam="' + x.id + '" aria-pressed="' + on + '">' +
      '<span class="case" style="border-color:' + x.couleur + ';background:' + (on ? x.couleur : 'transparent') + '"></span>' +
      '<span class="lf-nom">' + echapper(x.nom) + (on && cachees ? '<small>' + cachees + ' masquée' + (cachees > 1 ? 's' : '') + '</small>' : '') + '</span><span class="lf-nb">' + nb + '</span></button>' +
      boutonEpingle(x.id, x.nom) +
      (rubs.length ? '<button class="lf-deplier" data-deplier="' + x.id + '" aria-expanded="' + ouvert + '" aria-label="Sous-catégories de ' + echapper(x.nom) + '">' + SVG_FLECHE + '</button>' : '<span class="lf-deplier"></span>') +
      '</div>' +
      (ouvert ? '<div class="sous-fam' + (on ? '' : ' eteinte') + '">' +
        THEMES.filter((t) => t.fam === x.id).map((t) => ligneTheme(t, x.couleur)).join('') +
        rubs.map(([r, n]) => {
          const vu = !rubMasquees.has(r);
          return '<div class="ligne-fam sous"><button class="lf-choix" data-rub="' + echapper(r) + '" aria-pressed="' + vu + '">' +
            '<span class="case petite" style="border-color:' + x.couleur + ';background:' + (vu ? x.couleur : 'transparent') + '"></span>' +
            '<span class="lf-nom">' + echapper(r) + '</span><span class="lf-nb">' + n + '</span></button>' +
            boutonEpingle('r:' + r, r) + '</div>';
        }).join('') + '</div>' : '');
  };
  ouvrirFeuille('familles',
    '<p class="titre-feuille" data-i="couches">Familles</p>' +
    (reglages.panResume ? '<div class="resume-selection" id="resume-sel" aria-live="polite">' + resumeFamilles() + '</div>' : '') +
    (reglages.panPerso ? '<button class="choix-famille seul" id="personnages" aria-pressed="' + !reglages.sansPersonnages + '"><span class="case case-personnes"></span>Personnages <span style="color:var(--gris)">' + donnees.fiches.filter((f) => f.p).length + '</span></button>' : '') +
    '<div class="filtre-imp"><span class="petit-titre">Importance</span><span class="ligne" role="group" aria-label="Importance minimale">' +
      [1, 2, 3, 4, 5].map((k) => '<button class="niveau' + (k <= impChoisie() ? ' oui' : '') + '" data-impmin="' + k + '" aria-pressed="' + (k === impChoisie()) + '" aria-label="' + (k === 1 ? 'Toutes les fiches' : k === 5 ? 'Importance 5 seulement' : 'Importance ' + k + ' et plus') + '"><i></i></button>').join('') +
      '</span><span class="fi-texte">' + texteImp().replace('Importance ', '') + '</span></div>' +
    '<div class="liste-fam">' + FAMILLES.map(ligneFamille).join('') + '</div>' +
    '<p class="petit-titre" style="margin-top:18px">Thèmes</p>' +
    '<p class="aide-panneau">Un seul à la fois : le reste de la frise pâlit</p>' +
    '<div class="liste-fam">' + THEMES.filter((t) => !t.fam).map((t) => ligneTheme(t)).join('') + '</div>' +
    '<div class="barre-familles"><span id="compte-fam">' + texteCompte() + '</span>' +
    (reglages.panRien ? '<button class="bouton discret" id="rien">Tout masquer</button>' : '') +
    '<button class="bouton discret" id="tout">Tout afficher</button></div>');
  const famDe = new Map();
  for (const f of donnees.fiches) if (f.r && !famDe.has(f.r)) famDe.set(f.r, f.f);
  const fini = () => { sauvegarder(); demanderDessin(); ouvrirFamilles(); };
  if (reglages.panResume) brancherResume();
  contenu.querySelectorAll('[data-impmin]').forEach((b) => {
    b.onclick = () => { reglages.impMin = +b.dataset.impmin; fini(); };
  });
  contenu.querySelectorAll('[data-fam]').forEach((b) => {
    b.onclick = () => {
      const id = b.dataset.fam, on = !reglages.masquees.includes(id);
      reglages.masquees = on ? reglages.masquees.concat(id) : reglages.masquees.filter((x) => x !== id);
      // Masquée, une famille épinglée ne s'afficherait plus : l'épingle part avec elle
      if (on) reglages.epinglees = reglages.epinglees.filter((x) => x !== id);
      // Réactiver une famille dont toutes les sous-catégories sont masquées les réactive toutes
      const rubs = parFamille.has(id) ? [...parFamille.get(id).keys()] : [];
      if (!on && rubs.length && rubs.every((r) => reglages.rubMasquees.includes(r))) reglages.rubMasquees = reglages.rubMasquees.filter((r) => !rubs.includes(r));
      fini();
    };
  });
  contenu.querySelectorAll('[data-rub]').forEach((b) => {
    b.onclick = () => {
      const r = b.dataset.rub, on = !reglages.rubMasquees.includes(r);
      reglages.rubMasquees = on ? reglages.rubMasquees.concat(r) : reglages.rubMasquees.filter((x) => x !== r);
      if (on) reglages.epinglees = reglages.epinglees.filter((x) => x !== 'r:' + r);
      // Réactiver une sous-catégorie réactive aussi sa famille, sinon rien n'apparaît
      const id = famDe.get(r);
      if (!on && id) reglages.masquees = reglages.masquees.filter((x) => x !== id);
      fini();
    };
  });
  contenu.querySelectorAll('[data-theme]').forEach((b) => {
    b.onclick = () => {
      const t = THEMES.find((x) => x.id === b.dataset.theme);
      choisirTheme(reglages.themeFiches === t.id ? null : t);
      ouvrirFamilles();
    };
  });
  contenu.querySelectorAll('[data-epi]').forEach((b) => {
    b.onclick = () => { if (basculerEpingle(b.dataset.epi) !== false) ouvrirFamilles(); };
  });
  contenu.querySelectorAll('[data-deplier]').forEach((b) => {
    b.onclick = () => {
      const id = b.dataset.deplier;
      if (deplies.has(id)) deplies.delete(id); else deplies.add(id);
      ouvrirFamilles();
    };
  });
  const perso = document.getElementById('personnages');
  if (perso) perso.onclick = () => { reglages.sansPersonnages = !reglages.sansPersonnages; fini(); };
  document.getElementById('tout').onclick = () => { reglages.masquees = []; reglages.rubMasquees = []; reglages.sansPersonnages = false; reglages.impMin = 1; delete reglages.themeFiches; majTheme(); fini(); };
  const rien = document.getElementById('rien');
  if (rien) rien.onclick = () => {
    reglages.masquees = FAMILLES.map((x) => x.id);
    reglages.rubMasquees = [...famDe.keys()];
    reglages.epinglees = [];
    fini();
  };
}
// Bas du panneau : ce que la frise montre
function texteImp() {
  const n = impChoisie();
  return n === 1 ? 'Toutes' : n === 5 ? 'Importance 5 seulement' : 'Importance ' + n + ' et plus';
}
function texteCompte() {
  const n = fichesSelection().length, e = reglages.epinglees.length;
  return n.toLocaleString('fr-FR') + ' fiche' + (n > 1 ? 's' : '') + (e ? ' · ' + e + ' épingle' + (e > 1 ? 's' : '') : '');
}

// Ce qui est choisi, résumé en haut du panneau ; reste visible quand on fait défiler
function resumeFamilles() {
  const morceaux = [];
  const t = themeActif();
  if (t) morceaux.push('<button class="puce-sel theme" id="sel-theme" aria-label="Thème ' + echapper(t.nom) + ', toucher pour le retirer">' + echapper(t.nom) + '<b aria-hidden="true">×</b></button>');
  const vues = FAMILLES.filter((x) => !reglages.masquees.includes(x.id));
  if (vues.length === FAMILLES.length) morceaux.push('<span class="puce-sel">Toutes les familles</span>');
  else if (!vues.length) morceaux.push('<span class="puce-sel vide">Aucune famille</span>');
  else if (vues.length <= 4) vues.forEach((x) => morceaux.push('<button class="puce-sel" data-sel-fam="' + x.id + '" aria-label="' + echapper(x.nom) + ', toucher pour la masquer"><i style="background:' + x.couleur + '"></i>' + echapper(x.nom) + '<b aria-hidden="true">×</b></button>'));
  else morceaux.push('<span class="puce-sel">' + vues.length + ' familles sur ' + FAMILLES.length + '</span>');
  // Seules comptent les sous-catégories cachées dans une famille affichée
  const cachees = new Set(donnees.fiches.filter((f) => f.r && reglages.rubMasquees.includes(f.r) && !reglages.masquees.includes(f.f)).map((f) => f.r)).size;
  if (cachees && vues.length) morceaux.push('<button class="puce-sel" id="sel-rubs" aria-label="Toucher pour réafficher les sous-catégories masquées">' + cachees + ' sous-catégorie' + (cachees > 1 ? 's' : '') + ' masquée' + (cachees > 1 ? 's' : '') + '<b aria-hidden="true">×</b></button>');
  if (reglages.sansPersonnages) morceaux.push('<button class="puce-sel" id="sel-perso" aria-label="Toucher pour réafficher les personnages">Sans personnages<b aria-hidden="true">×</b></button>');
  return morceaux.join('');
}
function brancherResume() {
  const b = document.getElementById('sel-theme');
  if (b) b.onclick = () => { choisirTheme(null); ouvrirFamilles(); };
  // Une famille affichée en haut : un appui sur la pastille la masque
  document.querySelectorAll('[data-sel-fam]').forEach((x) => {
    x.onclick = () => {
      const id = x.dataset.selFam;
      if (!reglages.masquees.includes(id)) reglages.masquees = reglages.masquees.concat(id);
      sauvegarder(); demanderDessin(); ouvrirFamilles();
    };
  });
  // Sous-catégories des familles affichées : un appui les réaffiche
  const r = document.getElementById('sel-rubs');
  if (r) r.onclick = () => {
    const fams = new Set(FAMILLES.filter((x) => !reglages.masquees.includes(x.id)).map((x) => x.id));
    const rubs = new Set(donnees.fiches.filter((f) => f.r && fams.has(f.f)).map((f) => f.r));
    reglages.rubMasquees = reglages.rubMasquees.filter((x) => !rubs.has(x));
    sauvegarder(); demanderDessin(); ouvrirFamilles();
  };
  const p = document.getElementById('sel-perso');
  if (p) p.onclick = () => { reglages.sansPersonnages = false; sauvegarder(); demanderDessin(); ouvrirFamilles(); };
}

function choisirTheme(t) {
  if (t) {
    reglages.themeFiches = t.id;
    const dedans = donnees.fiches.filter((f) => dansTheme(t, f));
    const rubs = new Set(dedans.map((f) => f.r));
    reglages.rubMasquees = reglages.rubMasquees.filter((r) => !rubs.has(r));
    const fams = new Set(dedans.map((f) => f.f));
    reglages.masquees = reglages.masquees.filter((id) => !fams.has(id));
  } else delete reglages.themeFiches;
  sauvegarder(); majTheme(); demanderDessin();
  if (t && feuilleType !== 'familles') amenerTheme(t);
}
// Si aucune fiche du thème n'est à l'écran, la frise glisse jusqu'à la plus importante de l'époque affichée
function amenerTheme(t) {
  dessiner(performance.now());
  const dans = (f) => dansTheme(t, f);
  const ids = new Set(donnees.fiches.filter(dans).map((f) => f.id));
  if (zonesTouche.some((z) => ids.has(z.id) && z.y + z.h > 0 && z.y < H && z.x + z.w > 0 && z.x < W)) return;
  const cible = donnees.fiches.filter((f) => dans(f) && X(f.b != null ? f.b : f.a) > 0 && X(f.a) < W).sort((p, q) => q.i - p.i)[0];
  if (cible) centrerSur(cible);
}
// Pastille du thème choisi, en haut : la toucher le retire
function majTheme() {
  const el = document.getElementById('theme-actif');
  if (!el) return;
  const t = themeActif();
  el.hidden = !t;
  if (t) { el.querySelector('span').textContent = t.nom; el.setAttribute('aria-label', 'Thème ' + t.nom + ', toucher pour le retirer'); }
}
document.getElementById('theme-actif').onclick = () => choisirTheme(null);
majTheme();

// Raccourcis en haut de la frise, seulement quand ils servent :
//  - familles filtrées : un appui réaffiche tout (on ne reste pas perdu avec une frise à moitié vide)
//  - nom choisi qui a des liens : un appui lance le mode Liens (seul accès depuis la frise)
const filtreEl = document.getElementById('filtre-actif'), liensChoixEl = document.getElementById('liens-choix');
let signaturePastilles = '';
function texteFiltre() {
  const vues = FAMILLES.filter((x) => !reglages.masquees.includes(x.id));
  const epi = epingleesActives();
  const vuesLibres = vues.filter((x) => !epi.includes(x.id));
  const morceaux = [];
  if (vues.length === 1) morceaux.push(vues[0].nom + ' seulement');
  else if (vuesLibres.length === 1 && vues.length === vuesLibres.length + epi.length) morceaux.push(vuesLibres[0].nom + ' et les épinglées');
  else if (vues.length < FAMILLES.length) morceaux.push(vues.length + ' familles sur ' + FAMILLES.length);
  else if (reglages.rubMasquees.length) morceaux.push('Sous-catégories masquées');
  if (reglages.sansPersonnages) morceaux.push('sans personnages');
  if (impChoisie() > 1) morceaux.push(texteImp());
  return morceaux.join(' · ').replace(/^./, (c) => c.toUpperCase());
}
function majPastilles() {
  const filtre = themeActif() || modeLiens || reglages.sansRappelFiltre ? '' : texteFiltre();
  // Seul accès aux liens depuis la frise : loin des noms, il ne se touche pas par erreur
  const f = vue.choix && !feuilleType && !modeLiens ? donnees.fiches.find((x) => x.id === vue.choix) : null;
  const nb = f ? nbLiensChoix() : 0;
  const sig = filtre + '|' + (nb ? f.id + ':' + nb : '');
  if (sig === signaturePastilles) return;
  signaturePastilles = sig;
  filtreEl.hidden = !filtre;
  if (filtre) { filtreEl.querySelector('span').textContent = filtre; filtreEl.setAttribute('aria-label', filtre + ', toucher pour tout réafficher'); }
  liensChoixEl.hidden = !nb;
  if (document.getElementById('message').classList.contains('visible')) placerMessage();
  if (nb) {
    liensChoixEl.querySelector('span').textContent = nb + (nb > 1 ? ' liens' : ' lien') + ' · ' + f.n;
    liensChoixEl.setAttribute('aria-label', 'Voir sur la frise les ' + nb + ' fiches liées à ' + f.n);
  }
}
filtreEl.onclick = () => {
  const imp = impChoisie() > 1;
  reglages.masquees = []; reglages.rubMasquees = []; reglages.sansPersonnages = false; reglages.impMin = 1; delete reglages.avantSeule;
  sauvegarder(); demanderDessin();
  message(imp ? 'Toutes les fiches sont réaffichées' : 'Toutes les familles sont réaffichées');
};
liensChoixEl.onclick = () => {
  const f = donnees.fiches.find((x) => x.id === vue.choix);
  if (f && typeof entrerLiens === 'function') entrerLiens(f);
};

/* ---------- Recherche ---------- */

const zoneRecherche = document.getElementById('recherche');
const champ = document.getElementById('champ-recherche');
const resultats = document.getElementById('resultats');
const btRecherche = document.getElementById('bt-recherche');
let rechercheOuverte = false;
const normaliser = (t) => t.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');

function basculerRecherche(ouvrir) {
  rechercheOuverte = ouvrir;
  zoneRecherche.hidden = !ouvrir;
  btRecherche.setAttribute('aria-pressed', String(ouvrir));
  document.body.classList.toggle('recherche-ouverte', ouvrir);
  champ.value = ''; resultats.innerHTML = '';
  if (ouvrir) { fermerFeuille(); setTimeout(() => champ.focus(), 30); }
  demanderDessin();
  synchroRetour();
}
champ.addEventListener('input', () => {
  const q = normaliser(champ.value.trim());
  if (!q) { resultats.innerHTML = ''; return; }
  // Le nom passe avant les dates et le texte : « louis » montre Louis XIV avant Blériot
  const rang = (f) => { const n = normaliser(f.n); return n.startsWith(q) ? 0 : n.includes(q) ? 1 : normaliser(texteDates(f)).includes(q) ? 2 : normaliser(f.t || '').includes(q) ? 3 : 9; };
  const trouves = donnees.fiches.map((f) => [rang(f), f]).filter(([k]) => k < 9)
    .sort((p, r) => p[0] - r[0] || r[1].i - p[1].i || p[1].a - r[1].a).slice(0, 12).map(([, f]) => f);
  resultats.innerHTML = trouves.length
    ? trouves.map((f) => '<button data-va="' + f.id + '"><span class="pastille" style="background:' + FAM[f.f].couleur + '"></span><span class="nom">' + echapper(f.n) + '</span><span class="date">' + echapper(f.b != null && f.b !== f.a ? formatAn(f.a) + '–' + (f.ec ? '' : formatAn(f.b)) : formatAn(f.a)) + '</span></button>').join('')
    : '<button disabled><span class="nom" style="font-weight:500">Rien trouvé</span></button>';
  resultats.querySelectorAll('[data-va]').forEach((b) => {
    b.onclick = () => {
      const f = donnees.fiches.find((x) => x.id === b.dataset.va);
      const ids = trouves.map((x) => x.id);
      basculerRecherche(false);
      // La série s'installe avant l'ouverture pour que la fiche affiche tout de suite ‹ 3 / 12 ›
      serie = ids.length > 1 ? { ids, i: ids.indexOf(f.id) } : null;
      allerAFiche(f.id);
    };
  });
});
champ.addEventListener('keydown', (e) => { if (e.key === 'Escape') basculerRecherche(false); });

/* ---------- Réglages, sauvegarde et import ---------- */

// Petits morceaux réutilisés dans les réglages
function choixSegments(id, titre, options, actuel) {
  return '<div class="ligne" id="' + id + '" role="group" aria-label="' + titre + '"><span class="etiquette">' + titre + '</span>' +
    options.map(([v, n]) => '<button class="segment" data-v="' + v + '" aria-pressed="' + (actuel === v) + '">' + n + '</button>').join('') + '</div>';
}
function interrupteur(id, texte, actif) {
  return '<button class="interrupteur" id="' + id + '" aria-pressed="' + !!actif + '"><b></b>' + texte + '</button>';
}
function brancherSegments(id, action) {
  contenu.querySelectorAll('#' + id + ' [data-v]').forEach((b) => {
    b.onclick = () => {
      contenu.querySelectorAll('#' + id + ' [data-v]').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      action(b.dataset.v);
      sauvegarder(); demanderDessin(); majResumes();
    };
  });
}
function brancherInterrupteur(id, action) {
  document.getElementById(id).onclick = (e) => {
    const on = e.currentTarget.getAttribute('aria-pressed') !== 'true';
    e.currentTarget.setAttribute('aria-pressed', String(on));
    action(on);
    sauvegarder(); demanderDessin(); majResumes();
  };
}

// Une section des réglages ouverte à la fois ; elle reste ouverte quand la fenêtre est redessinée après un choix
let reglagesOuvert = '';
function section(id, icone, titre, corps) {
  return '<details class="groupe" name="reglages" data-g="' + id + '"' + (reglagesOuvert === id ? ' open' : '') + '>' +
    '<summary><span class="g-titre" data-i="' + icone + '">' + titre + '</span><span class="g-resume" id="res-' + id + '"></span></summary>' +
    '<div class="g-corps">' + corps + '</div></details>';
}
// Ce que montre chaque section repliée : l'état actuel en quelques mots
function resumesReglages() {
  const nbPerso = donnees.fiches.filter((f) => !f.ex).length;
  const nbEx = donnees.fiches.filter((f) => f.ex).length;
  const nbFam = FAMILLES.filter((x) => !reglages.masquees.includes(x.id)).length;
  const actifs = (liste) => liste.filter(([on]) => on).map(([, t]) => t);
  const phrase = (mots) => mots.length ? mots.join(', ').replace(/^./, (c) => c.toUpperCase()) : '';
  const aCote = actifs([[!reglages.sansDates, 'années'], [reglages.ages, 'âge'], [!reglages.sansDrapeaux, 'drapeaux'], [!reglages.sansPictos, 'pictogrammes']]);
  const gestes = actifs([[!reglages.sansElan, 'élan'], [!reglages.sansZoomAppui, 'appui long'], [!reglages.sansBoutonsZoom, 'boutons + −']]);
  return {
    ecran: 'Apparence ' + ({ clair: 'claire', sombre: 'sombre' }[reglages.theme] || 'auto') + ' · Frise ' +
      ({ bas: 'droite', vertical: 'temps qui descend', horizontal: 'couchée' }[reglages.sens] || 'auto') + (reglages.annees === 'haut' ? ' · années en haut' : '') + ' · Texte ' + ({ petit: 'petit', grand: 'grand' }[reglages.taille] || 'normal'),
    frise: 'Familles ' + (reglages.melange ? 'mêlées' : 'séparées') + ' · ' + nbFam + ' sur ' + FAMILLES.length + ' affichées' + (reglages.sansPersonnages ? ' · sans personnages' : '') + (reglages.epinglees.length ? ' · ' + reglages.epinglees.length + ' épinglée' + (reglages.epinglees.length > 1 ? 's' : '') : '') + (themeActif() ? ' · thème ' + themeActif().nom : ''),
    noms: [{ moins: 'L’essentiel', plus: 'Plus de noms' }[reglages.densite], phrase(aCote) || 'Noms seuls'].filter(Boolean).join(' · '),
    gestes: phrase(gestes) || 'Tout désactivé',
    vie: /^-?\d{1,4}$/.test(reglages.naissance) ? 'Naissance en ' + reglages.naissance : 'Année de naissance non indiquée',
    fiches: nbPerso.toLocaleString('fr-FR') + ' à vous · ' + (nbEx ? nbEx.toLocaleString('fr-FR') + ' du catalogue' : 'catalogue retiré'),
    appli: 'Aide, guide, affichage par défaut',
  };
}
function majResumes() {
  for (const [id, t] of Object.entries(resumesReglages())) { const e = document.getElementById('res-' + id); if (e) e.textContent = t; }
}
function ouvrirReglages() {
  const nbPerso = donnees.fiches.filter((f) => !f.ex).length;
  const nbEx = donnees.fiches.filter((f) => f.ex).length;
  let taille = 0;
  try { taille = (localStorage.getItem(CLE) || '').length; } catch (err) { /* rien */ }
  const ko = Math.max(1, Math.round(taille * 2 / 1024));
  ouvrirFeuille('reglages',
    '<p class="titre-feuille" data-i="curseurs">Réglages</p><div class="reglages">' +

    section('ecran', 'oeil', 'Écran',
      choixSegments('r-theme', 'Apparence', [['', 'Auto'], ['clair', 'Clair'], ['sombre', 'Sombre']], reglages.theme || '') +
      choixSegments('r-sens', 'Sens de la frise', [['auto', 'Auto'], ['bas', 'Droit'], ['horizontal', 'Couché'], ['vertical', 'Temps qui descend']], reglages.sens) +
      '<p class="aide">« Auto » suit le téléphone, tenu droit ou couché. « Temps qui descend » range les années de haut en bas, à gauche.</p>' +
      choixSegments('r-annees', 'Années, téléphone droit', [['', 'En bas'], ['haut', 'En haut']], reglages.annees || '') +
      '<p class="aide">En haut, les boutons passent en bas de l’écran, sous le pouce.</p>' +
      choixSegments('r-libelles', 'Noms sous les icônes', [['', 'Au début'], ['oui', 'Toujours'], ['non', 'Jamais']], reglages.libelles || '') +
      choixSegments('r-taille', 'Taille du texte', [['petit', 'Petit'], ['normal', 'Normal'], ['grand', 'Grand']], reglages.taille || 'normal') +
      '<span class="etiquette">Confort de lecture</span>' +
      choixSegments('r-espacement', 'Espacement des lignes', [['serre', 'Serré'], ['normal', 'Normal'], ['aere', 'Aéré']], reglages.espacement || 'normal') +
      choixSegments('r-palette', 'Couleurs des familles', [['', 'Habituelles'], ['daltonien', 'Pour daltoniens']], reglages.palette || '') +
      interrupteur('r-contraste', 'Fort contraste', reglages.contraste) +
      interrupteur('r-gaucher', 'Gaucher : boutons + et − à gauche, rail des familles à droite', reglages.gaucher) +
      interrupteur('r-calme', 'Moins d’animations', reglages.calme)) +

    section('frise', 'couches', 'Frise',
      choixSegments('r-melange', 'Familles', [['', 'Séparées'], ['1', 'Mêlées']], reglages.melange ? '1' : '') +
      '<span class="etiquette">Fond</span>' +
      interrupteur('r-bandes', 'Une bande grisée sur deux', !reglages.sansBandes) +
      interrupteur('r-epoques', 'Bande des grandes époques', !reglages.sansEpoques) +
      interrupteur('r-noms', 'Noms des familles toujours visibles', reglages.nomsToujours) +
      interrupteur('r-ruban', 'Vies et longues périodes dans un ruban', !reglages.sansRuban) +
      '<p class="aide">Téléphone droit ou couché : les personnes et ce qui dure un an ou plus passent dans un ruban, en bas de la frise ; au-dessus, seulement des points. Tirez sa poignée pour lire les noms.</p>' +
      interrupteur('r-perso', 'Personnages affichés', !reglages.sansPersonnages) +
      '<p class="aide">Épingles : dans Familles, l’épingle d’une famille, d’une sous-catégorie ou d’un thème le garde en bas, au-dessus des vies, ' + MAX_EPINGLEES + ' au plus.</p>' +
      '<span class="etiquette">Panneau Familles</span>' +
      interrupteur('r-rappel', 'Rappel du filtre en haut de la frise', !reglages.sansRappelFiltre) +
      interrupteur('r-pan-perso', 'Interrupteur Personnages', reglages.panPerso) +
      interrupteur('r-pan-resume', 'Résumé en haut du panneau', reglages.panResume) +
      interrupteur('r-pan-rien', 'Bouton Tout masquer', reglages.panRien)) +

    section('noms', 'etiquette', 'Noms',
      choixSegments('r-densite', 'Noms visibles en dézoomant', [['moins', 'L’essentiel'], ['normal', 'Normal'], ['plus', 'Plus']], reglages.densite || 'normal') +
      choixSegments('r-etiq', 'Étiquettes', [['trait', 'Trait'], ['teinte', 'Teintées'], ['plein', 'Pleines']], reglages.etiquette || 'trait') +
      '<span class="etiquette">À côté des noms</span>' +
      interrupteur('r-dates', 'Années de vie', !reglages.sansDates) +
      interrupteur('r-ages', 'Âge', reglages.ages) +
      interrupteur('r-drapeaux', 'Drapeaux des pays', !reglages.sansDrapeaux) +
      interrupteur('r-pictos', 'Pictogrammes des rubriques', !reglages.sansPictos) +
      '<span class="etiquette">Dans les fiches</span>' +
      interrupteur('r-carte', 'Carte du monde', !reglages.sansCarte) +
      '<span class="etiquette">Révision</span>' +
      interrupteur('r-attenuer', 'Atténuer les fiches que je connais', !reglages.sansAttenuer)) +

    section('gestes', 'deplacer', 'Gestes',
      interrupteur('r-elan', 'La frise continue sur son élan après un glissement', !reglages.sansElan) +
      interrupteur('r-zoom-appui', 'Appui long sur un nom : zoomer sur sa période', !reglages.sansZoomAppui) +
      interrupteur('r-boutons-zoom', 'Boutons + et − sur la frise', !reglages.sansBoutonsZoom)) +

    section('vie', 'personne', 'Ma vie',
      '<label class="coche">Année de naissance <input class="champ-court" id="r-naissance" inputmode="numeric" maxlength="4" value="' + echapper(reglages.naissance) + '" placeholder="année"></label>' +
      '<p class="aide">Ajoute une bande de votre vie le long de la frise, et votre âge dans les fiches.</p>') +

    section('fiches', 'cartes', 'Mes fiches',
      '<p class="aide" style="margin:0">' + nbPerso + ' fiches à vous, ' + nbEx + ' fiches du catalogue, environ ' + ko + ' Ko dans ce téléphone. Rien n’est envoyé ailleurs : exportez de temps en temps pour ne rien perdre.</p>' +
      '<div class="ligne"><button class="bouton" id="r-export">Exporter mes fiches</button>' +
      '<label class="bouton" style="display:inline-flex;align-items:center">Importer<input type="file" id="r-import" accept=".json,application/json" hidden></label></div>' +
      '<p class="aide" style="margin:0">Importer ajoute les fiches, vos liens et vos révisions. L’affichage de ce téléphone ne change pas.</p>' +
      '<span class="etiquette">Catalogue</span>' +
      (nbEx
        ? '<button class="bouton danger" id="r-ex">Retirer les fiches du catalogue</button>'
        : '<button class="bouton" id="r-remettre">Remettre les fiches du catalogue</button>')) +

    section('appli', 'info', 'Application',
      '<button class="bouton discret" id="r-aide">Aide : toutes les fonctions</button>' +
      '<button class="bouton discret" id="r-guide">Revoir le guide</button>' +
      '<button class="bouton discret" id="r-defaut">Remettre l’affichage par défaut</button>' +
      '<p class="aide" style="margin:0">Remet l’écran, la frise, les noms et les gestes comme au premier jour, sans familles épinglées ni thème. Vos fiches ne changent pas.</p>') +

    '<div class="ligne pied"><button class="bouton discret" id="r-maj">Actualiser l’application</button><span class="aide" style="margin:0">Version ' + VERSION_APPLI + '</span></div>' +
    '<p class="aide">Carte du monde : Natural Earth (domaine public) ; position des pays : world-countries (licence ODbL).</p>' +
    '</div>');
  majResumes();
  // Une seule section ouverte : le navigateur s'en charge avec name="reglages", ceci couvre les plus anciens
  contenu.querySelectorAll('details.groupe').forEach((d) => {
    d.ontoggle = () => {
      if (d.open) {
        reglagesOuvert = d.dataset.g;
        contenu.querySelectorAll('details.groupe[open]').forEach((x) => { if (x !== d) x.open = false; });
        // La section ouverte reste à l'écran
        requestAnimationFrame(() => d.scrollIntoView({ block: 'nearest', behavior: 'smooth' }));
      } else if (reglagesOuvert === d.dataset.g) reglagesOuvert = '';
    };
  });

  brancherSegments('r-theme', (v) => { reglages.theme = v; appliquerTheme(); lireCouleurs(); });
  brancherSegments('r-sens', (v) => { reglages.sens = v; vue.oy = 0; appliquerSens(); borner(); memoriserVue(); });
  brancherSegments('r-annees', (v) => { reglages.annees = v; vue.oy = 0; yBoutonsZoom = undefined; redimensionner(); borner(); memoriserVue(); });
  brancherSegments('r-espacement', (v) => { reglages.espacement = v; vue.oy = 0; });
  brancherSegments('r-palette', (v) => { reglages.palette = v; appliquerPalette(); });
  brancherInterrupteur('r-contraste', (on) => { reglages.contraste = on; appliquerConfort(); largeurs.clear(); coupes.clear(); lireCouleurs(); });
  brancherInterrupteur('r-gaucher', (on) => { reglages.gaucher = on; appliquerConfort(); yBoutonsZoom = undefined; });
  brancherInterrupteur('r-calme', (on) => { reglages.calme = on; appliquerConfort(); });
  brancherSegments('r-libelles', (v) => { reglages.libelles = v; appliquerLibelles(); });
  brancherSegments('r-taille', (v) => { reglages.taille = v; largeurs.clear(); coupes.clear(); redimensionner(); });
  brancherSegments('r-densite', (v) => { reglages.densite = v; });
  brancherSegments('r-melange', (v) => { reglages.melange = v === '1'; vue.oy = 0; });
  brancherSegments('r-etiq', (v) => { reglages.etiquette = v; });
  brancherInterrupteur('r-dates', (on) => { reglages.sansDates = !on; });
  brancherInterrupteur('r-ages', (on) => { reglages.ages = on; });
  brancherInterrupteur('r-bandes', (on) => { reglages.sansBandes = !on; });
  brancherInterrupteur('r-epoques', (on) => { reglages.sansEpoques = !on; });
  brancherInterrupteur('r-pictos', (on) => { reglages.sansPictos = !on; largeurs.clear(); });
  brancherInterrupteur('r-carte', (on) => { reglages.sansCarte = !on; });
  brancherInterrupteur('r-drapeaux', (on) => { reglages.sansDrapeaux = !on; coupes.clear(); });
  brancherInterrupteur('r-attenuer', (on) => { reglages.sansAttenuer = !on; });
  brancherInterrupteur('r-noms', (on) => { reglages.nomsToujours = on; });
  brancherInterrupteur('r-ruban', (on) => { reglages.sansRuban = !on; vue.oy = 0; vue.oyV = 0; });
  brancherInterrupteur('r-elan', (on) => { reglages.sansElan = !on; });
  brancherInterrupteur('r-zoom-appui', (on) => { reglages.sansZoomAppui = !on; });
  brancherInterrupteur('r-boutons-zoom', (on) => { reglages.sansBoutonsZoom = !on; appliquerBoutonsZoom(); });
  document.getElementById('r-naissance').oninput = (e) => {
    const v = e.target.value.replace(/[^\d]/g, '').slice(0, 4);
    e.target.value = v;
    reglages.naissance = v.length === 4 ? v : '';
    sauvegarder(); demanderDessin(); majResumes();
  };
  document.getElementById('r-guide').onclick = () => ouvrirGuide(0);
  document.getElementById('r-aide').onclick = () => ouvrirAide();
  brancherInterrupteur('r-perso', (on) => { reglages.sansPersonnages = !on; });
  brancherInterrupteur('r-rappel', (on) => { reglages.sansRappelFiltre = !on; });
  brancherInterrupteur('r-pan-perso', (on) => { reglages.panPerso = on; });
  brancherInterrupteur('r-pan-resume', (on) => { reglages.panResume = on; });
  brancherInterrupteur('r-pan-rien', (on) => { reglages.panRien = on; });
  document.getElementById('r-export').onclick = exporter;
  document.getElementById('r-maj').onclick = actualiser;
  document.getElementById('r-import').onchange = (e) => importer(e.target.files[0]);
  const btEx = document.getElementById('r-ex');
  if (btEx) btEx.onclick = () => {
    if (btEx.dataset.sur !== 'oui') { btEx.dataset.sur = 'oui'; btEx.textContent = 'Toucher encore pour confirmer'; return; }
    donnees.fiches = donnees.fiches.filter((f) => !f.ex);
    reglages.sansCatalogue = true;
    vue.choix = null; sauvegarder(); demanderDessin(); ouvrirReglages();
    message('Fiches du catalogue retirées');
  };
  const btRemettre = document.getElementById('r-remettre');
  if (btRemettre) btRemettre.onclick = () => {
    reglages.sansCatalogue = false;
    donnees.catalogue = null;
    donnees.supprimees = [];
    synchroniserCatalogue();
    largeurs.clear(); sauvegarder(); demanderDessin(); ouvrirReglages();
    message('Fiches du catalogue remises');
  };
  const btDefaut = document.getElementById('r-defaut');
  btDefaut.onclick = () => {
    if (btDefaut.dataset.sur !== 'oui') { btDefaut.dataset.sur = 'oui'; btDefaut.textContent = 'Toucher encore : vos fiches ne changent pas'; return; }
    Object.assign(reglages, { theme: '', sens: 'auto', taille: 'normal', densite: 'normal', melange: false, etiquette: 'trait', sansDates: false, ages: false, sansBandes: false, sansEpoques: false, sansPictos: false, sansDrapeaux: false, sansAttenuer: false, sansElan: false, sansZoomAppui: false, sansBoutonsZoom: false, nomsToujours: true, masquees: [], rubMasquees: [], impMin: 1, sansPersonnages: false, sansRuban: false, partVies: 0, epinglees: [], sansRappelFiltre: false, panPerso: false, panResume: false, panRien: false, annees: '', espacement: 'normal', palette: '', contraste: false, gaucher: false, calme: false });
    appliquerPalette(); appliquerConfort();
    delete reglages.themeFiches; majTheme();
    // Comme au premier jour : les noms sous les icônes reviennent pour les prochaines ouvertures
    delete reglages.libelles; reglages.ouvertures = 1; appliquerLibelles();
    vue.oy = 0;
    appliquerTheme(); lireCouleurs(); largeurs.clear(); coupes.clear(); redimensionner(); borner(); appliquerBoutonsZoom();
    sauvegarder(); ouvrirReglages();
    message('Affichage par défaut remis');
  };
}

// Recharge la dernière version publiée ; les fiches restent dans le téléphone
async function actualiser() {
  message('Mise à jour…');
  donnees.vue = { c: vue.c, s: vue.s, oy: vue.oy };
  try { ecrire(); } catch (err) { /* rien */ }
  let reseau = false;
  try {
    // On retélécharge chaque fichier depuis le site, sans passer par le cache du navigateur
    const fichiers = ['./', 'index.html', 'style.css', 'icones.css', 'app.js', 'apprendre.js', 'catalogue.js', 'pays.js', 'liens.js', 'sw.js', 'manifest.webmanifest'];
    const reponses = await Promise.all(fichiers.map((f) => fetch(f, { cache: 'reload' }).catch(() => null)));
    reseau = reponses.every((r) => r && r.ok);
    // Sans réseau, on garde l'appli en mémoire telle quelle
    if (!reseau) { message('Pas de connexion : rien n’a changé'); return; }
    if ('serviceWorker' in navigator) {
      const inscrits = await navigator.serviceWorker.getRegistrations();
      await Promise.all(inscrits.map((r) => r.update().catch(() => {})));
    }
    if (window.caches) { const cles = await caches.keys(); await Promise.all(cles.map((k) => caches.delete(k))); }
  } catch (err) { /* hors ligne : on recharge quand même */ }
  try {
    sessionStorage.setItem('frise-rouvrir', 'reglages');
    sessionStorage.setItem('frise-avant', JSON.stringify({ v: VERSION_APPLI, cat: typeof CATALOGUE === 'undefined' ? '' : CATALOGUE.version, nb: nbFichesCatalogue() }));
  } catch (err) { /* rien */ }
  location.reload();
}

async function exporter() {
  const images = typeof toutesLesImages === 'function' ? await toutesLesImages() : {};
  const contenuFichier = JSON.stringify({ application: 'Frise du temps', version: 2, exporte: new Date().toISOString(), fiches: donnees.fiches.filter((f) => !f.k || f.perso), reglages,
    apprentissage: donnees.appr || {}, liens: donnees.liens || [], supprimees: donnees.supprimees || [], images }, null, 1);
  const lien = document.createElement('a');
  lien.href = URL.createObjectURL(new Blob([contenuFichier], { type: 'application/json' }));
  lien.download = 'frise-sauvegarde-' + new Date().toISOString().slice(0, 10) + '.json';
  document.body.appendChild(lien); lien.click(); lien.remove();
  setTimeout(() => URL.revokeObjectURL(lien.href), 2000);
  message('Fichier de sauvegarde créé');
}

function importer(fichier) {
  if (!fichier) return;
  const lecteur = new FileReader();
  lecteur.onload = () => {
    try {
      const d = JSON.parse(lecteur.result);
      if (!Array.isArray(d.fiches)) throw new Error('format');
      // Les fiches du catalogue non modifiées (anciennes sauvegardes) sont déjà dans l'appli, à jour
      const valides = d.fiches.filter((f) => f && typeof f.n === 'string' && typeof f.a === 'number' && isFinite(f.a) && FAM[f.f] && f.i >= 1 && f.i <= 5 &&
        !(typeof f.k === 'number' && !f.perso));
      const existants = new Set(donnees.fiches.map((f) => f.id));
      let ajoutees = 0;
      for (const f of valides) {
        const propre = { id: String(f.id || 'u' + Math.random().toString(36).slice(2)), n: f.n.slice(0, 60), f: f.f, a: f.a, at: String(f.at || formatAn(f.a)),
          b: typeof f.b === 'number' && f.b >= f.a ? f.b : null, bt: String(f.bt || ''), i: Math.round(f.i), p: !!f.p, t: String(f.t || '').slice(0, 600), ex: !!f.ex };
        if (typeof f.r === 'string') propre.r = f.r.slice(0, 60);
        if (typeof f.pays === 'string' && /^([A-Z]{2})(,[A-Z]{2})*$|^$/.test(f.pays)) propre.pays = f.pays;
        if (typeof f.s === 'string' && /^https:\/\//.test(f.s)) propre.s = f.s;
        if (typeof f.k === 'number') propre.k = f.k;
        if (f.ec) { propre.ec = true; propre.b = ANNEE_EN_COURS; }
        if (f.perso) propre.perso = true;
        // Période secondaire (règne, construction…)
        if (typeof f.pl === 'string' && typeof f.pa === 'number' && typeof f.pb === 'number') {
          Object.assign(propre, { pl: f.pl.slice(0, 60), pa: f.pa, pat: String(f.pat || ''), pb: f.pb, pbt: String(f.pbt || ''), pec: !!f.pec });
        }
        if (existants.has(propre.id)) donnees.fiches[donnees.fiches.findIndex((x) => x.id === propre.id)] = propre;
        else { donnees.fiches.push(propre); ajoutees++; }
      }
      // Fiches du catalogue supprimées : elles restent supprimées
      if (Array.isArray(d.supprimees)) {
        const ids = d.supprimees.filter((id) => typeof id === 'string' && /^c\d+$/.test(id));
        donnees.supprimees = [...new Set([...(donnees.supprimees || []), ...ids])];
        donnees.fiches = donnees.fiches.filter((f) => !(f.k && !f.perso && ids.includes(f.id)));
      }
      // Apprentissage, liens et images de la sauvegarde
      if (d.apprentissage && typeof d.apprentissage === 'object') {
        for (const [id, e] of Object.entries(d.apprentissage)) {
          if (e && typeof e === 'object') donnees.appr[String(id)] = { r: !!e.r, k: !!e.k, e: Math.max(0, Math.min(9, +e.e || 0)), p: +e.p || 0 };
        }
      }
      if (Array.isArray(d.liens)) {
        for (const l of d.liens) {
          if (l && typeof l.a === 'string' && typeof l.b === 'string' && !donnees.liens.some((x) => x.a === l.a && x.b === l.b))
            donnees.liens.push({ a: l.a, b: l.b, t: typeof TYPES_LIENS !== 'undefined' && Object.prototype.hasOwnProperty.call(TYPES_LIENS, l.t) ? l.t : 'lie' });
        }
      }
      if (d.images && typeof d.images === 'object' && typeof ecrireImage === 'function') {
        for (const [id, src] of Object.entries(d.images)) {
          if (typeof src === 'string' && /^data:image\/(jpeg|png|webp);base64,/.test(src)) ecrireImage(String(id), src).catch(() => {});
        }
      }
      sauvegarder(); largeurs.clear(); demanderDessin(); ouvrirReglages();
      message(valides.length ? valides.length + (valides.length > 1 ? ' fiches importées, dont ' : ' fiche importée, dont ') + ajoutees + (ajoutees > 1 ? ' nouvelles' : ' nouvelle') : 'Sauvegarde importée');
    } catch (err) {
      message('Ce fichier n’est pas une sauvegarde de la frise.');
    }
  };
  lecteur.readAsText(fichier);
}

/* ---------- Message bref ---------- */

const boiteMessage = document.getElementById('message');
let attenteMessage = 0;
// Sous les pastilles du haut quand il y en a : le message ne les recouvre pas
function placerMessage() {
  const b = document.getElementById('pastilles').getBoundingClientRect();
  boiteMessage.style.top = b.height > 0 ? Math.round(b.bottom + 8) + 'px' : '';
}
function message(txt) {
  boiteMessage.textContent = txt;
  placerMessage();
  requestAnimationFrame(placerMessage);
  boiteMessage.classList.add('visible');
  clearTimeout(attenteMessage);
  attenteMessage = setTimeout(() => boiteMessage.classList.remove('visible'), 2200);
}

/* ---------- Icônes ---------- */

document.getElementById('bt-familles').onclick = () => { basculerRecherche(false); feuilleType === 'familles' ? fermerFeuille() : ouvrirFamilles(); };
btRecherche.onclick = () => basculerRecherche(!rechercheOuverte);
document.getElementById('bt-ajouter').onclick = () => { basculerRecherche(false); feuilleType === 'formulaire' ? fermerSiPossible() : ouvrirFormulaire(null); };
document.getElementById('bt-reglages').onclick = () => { basculerRecherche(false); feuilleType === 'reglages' ? fermerFeuille() : ouvrirReglages(); };

document.addEventListener('keydown', (e) => {
  if (e.target.matches('input, textarea')) return;
  if (e.key === 'Escape') { if (modeLiens) quitterLiens(); fermerFeuille(); basculerRecherche(false); }
  const temps = VERTICAL ? { ArrowUp: -1, ArrowDown: 1 } : { ArrowLeft: -1, ArrowRight: 1 };
  const travers = VERTICAL ? { ArrowLeft: -1, ArrowRight: 1 } : { ArrowUp: -1, ArrowDown: 1 };
  if (temps[e.key]) { vue.c += temps[e.key] * vue.s * 0.15; bornerEnSignalant(1, 1); demanderDessin(); memoriserVue(); }
  if (travers[e.key]) { vue.oy += travers[e.key] * 60; bornerEnSignalant(1, 1); montrerNoms(); demanderDessin(); }
  if (e.key === '+' || e.key === '=') { if (vue.s <= ZOOM_MIN * 1.01) zoomAuBout(true); else zoomerEn(centreAxe(), 0.6); }
  if (e.key === '-') { if (vue.s >= ZOOM_MAX / 1.01) zoomAuBout(false); else zoomerEn(centreAxe(), 1.6); }
});

/* ---------- Frise vide : dire pourquoi et proposer une sortie ---------- */

const videEl = document.getElementById('vide');
let attenteVide = 0;
function apresDessin() {
  majPastilles();
  const vide = zonesTouche.length === 0 && !rechercheOuverte && !(typeof quiz !== 'undefined' && quiz);
  if (!vide) { clearTimeout(attenteVide); attenteVide = 0; if (!videEl.hidden) videEl.hidden = true; return; }
  if (!videEl.hidden || attenteVide) return;
  // Un court délai : pendant un glissement, la frise peut être vide un instant
  attenteVide = setTimeout(() => { attenteVide = 0; if (zonesTouche.length === 0) montrerVide(); }, 500);
}
function montrerVide() {
  const masquees = new Set(reglages.masquees), rubMasquees = new Set(reglages.rubMasquees);
  const visibles = donnees.fiches.filter((f) => FAM[f.f] && !masquees.has(f.f) && !(f.p && reglages.sansPersonnages) && !(f.r && rubMasquees.has(f.r)));
  if (!visibles.length) {
    videEl.innerHTML = '<p>Aucune famille affichée</p><button class="bouton discret" id="vide-tout">Tout afficher</button>';
    document.getElementById('vide-tout').onclick = () => { reglages.masquees = []; reglages.rubMasquees = []; reglages.sansPersonnages = false; sauvegarder(); videEl.hidden = true; demanderDessin(); };
  } else {
    const ecart = (f) => { const b = f.b != null ? f.b : f.a; return vue.c < f.a ? f.a - vue.c : vue.c > b ? vue.c - b : 0; };
    const proche = visibles.reduce((m, f) => (ecart(f) < ecart(m) || (ecart(f) === ecart(m) && f.i > m.i) ? f : m));
    videEl.innerHTML = '<p>Aucune fiche à cette époque</p><button class="bouton discret" id="vide-proche">Aller à « ' + echapper(proche.n) + ' »</button>';
    document.getElementById('vide-proche').onclick = () => { videEl.hidden = true; vue.choix = proche.id; vue.couloir = false; viserFiche(proche); };
  }
  videEl.hidden = false;
}

/* ---------- Se repérer : période affichée, zoom et retour à aujourd'hui ---------- */

const repereEl = document.getElementById('repere');
const btAujourdhui = document.getElementById('bt-aujourdhui');
let repereC = null, repereS = null, attenteRepere = 0;
// Aperçu du temps entier sous la période : une échelle qui resserre le lointain
// (logarithme des années écoulées, + 100 pour ne pas étirer les dernières décennies)
const posApercu = (an) => {
  const loin = Math.log10(ANNEE_EN_COURS + 1 - MIN_AN + 100), pres = Math.log10(100);
  return Math.max(0, Math.min(1, (loin - Math.log10(Math.max(0, ANNEE_EN_COURS + 1 - an) + 100)) / (loin - pres)));
};
repereEl.innerHTML = '<span class="rep-texte"></span><span class="rep-droite"><span class="apercu">' +
  EPOQUES_LARGES.map((e, i) => '<i class="' + (i % 2 ? 'impaire' : '') + '" style="left:' + (posApercu(e.a) * 100).toFixed(2) + '%;width:' + ((posApercu(Math.min(e.b, ANNEE_EN_COURS + 1)) - posApercu(e.a)) * 100).toFixed(2) + '%"></i>').join('') +
  '<b class="fenetre"></b></span><span class="rep-bornes"><span>−100 000</span><span>0</span><span>aujourd’hui</span></span></span>';
repereEl.querySelector('.rep-bornes span:nth-child(2)').style.left = (posApercu(0) * 100).toFixed(2) + '%';
const repereTexte = repereEl.querySelector('.rep-texte'), repereFenetre = repereEl.querySelector('.fenetre');
const repereApercu = repereEl.querySelector('.apercu');
function cacherRepereDans(ms) {
  clearTimeout(attenteRepere);
  attenteRepere = setTimeout(() => repereEl.classList.remove('visible'), ms);
}
// Toucher l'aperçu montre en entier la grande époque touchée ; l'encadré reste le temps de choisir
// Seule la barre se touche : ailleurs, l'encadré laisse passer le doigt vers la frise
repereApercu.addEventListener('pointerdown', (e) => {
  e.preventDefault();
  const r = repereApercu.getBoundingClientRect();
  const p = Math.max(0, Math.min(0.999, (e.clientX - r.left) / r.width));
  const ep = EPOQUES_LARGES.find((x) => p >= posApercu(x.a) && p < posApercu(Math.min(x.b, ANNEE_EN_COURS + 1))) || EPOQUES_LARGES[EPOQUES_LARGES.length - 1];
  const debut = Math.max(ep.a, MIN_AN), fin = Math.min(ep.b, ANNEE_EN_COURS + 1);
  // La Préhistoire couvre presque toute la frise : sans plafond, la marge la ferait déborder jusqu'à aujourd'hui
  zoomerAnime(centreAxe(), 1, Math.min((fin - debut) * 1.12, (ANNEE_EN_COURS + 1 - MIN_AN) * 0.95), (debut + fin) / 2);
  repereEl.classList.add('visible');
  cacherRepereDans(3000);
});
// La période et l'échelle s'affichent un instant chaque fois que la frise bouge
function majRepere() {
  if (vue.c === repereC && vue.s === repereS) return;
  const premier = repereC === null;
  repereC = vue.c; repereS = vue.s;
  majBoutonsZoom();
  const debut = anA(MARGE), fin = Math.min(anA(MARGE + longueurUtile()), ANNEE_EN_COURS);
  btAujourdhui.hidden = anA(MARGE + longueurUtile()) >= ANNEE_EN_COURS;
  if (premier || feuilleType || rechercheOuverte || (typeof quiz !== 'undefined' && quiz)) return;
  repereTexte.innerHTML = '<b>' + formatAn(debut) + ' – ' + formatAn(fin) + '</b><span class="rep-niveau">' + nomNiveau() + '</span>';
  const g = posApercu(debut), d = posApercu(fin);
  repereFenetre.style.left = (g * 100) + '%';
  repereFenetre.style.width = Math.max(0, (d - g) * 100) + '%';
  // La période est écrite dans la bande du temps : l'encadré ne s'ouvre plus à chaque mouvement
  if (VERTICAL) { repereEl.classList.add('visible'); cacherRepereDans(2500); }
}
// Appui sur la période, en bas à gauche : sa place dans le temps entier, à toucher pour changer d'époque
function montrerRepere() {
  repereC = undefined; majRepere();
  repereTexte.innerHTML = '<b>' + formatAn(anA(MARGE)) + ' – ' + formatAn(Math.min(anA(MARGE + longueurUtile()), ANNEE_EN_COURS)) + '</b><span class="rep-niveau">' + nomNiveau() + '</span>';
  repereEl.classList.add('visible');
  cacherRepereDans(4000);
}
// + et − zooment autour du nom choisi, qui reste à sa place
var btPlus = document.getElementById('bt-plus'), btMoins = document.getElementById('bt-moins');
btPlus.onclick = () => { if (vue.s <= ZOOM_MIN * 1.01) zoomAuBout(true); else zoomerAnime(axeDuChoix(), 0.5, null, null, null, true); };
btMoins.onclick = () => { if (vue.s >= ZOOM_MAX / 1.01) zoomAuBout(false); else zoomerAnime(axeDuChoix(), 2, null, null, null, true); };
// Au bout du zoom : le bouton pâlit ; si on insiste, il tremble et un message dit pourquoi
function majBoutonsZoom() {
  if (!btPlus) return;
  const auPlusPres = vue.s <= ZOOM_MIN * 1.01, auPlusLoin = vue.s >= ZOOM_MAX / 1.01;
  btPlus.classList.toggle('au-bout', auPlusPres); btPlus.setAttribute('aria-disabled', auPlusPres);
  btMoins.classList.toggle('au-bout', auPlusLoin); btMoins.setAttribute('aria-disabled', auPlusLoin);
}
function zoomAuBout(plus) {
  const bt = plus ? btPlus : btMoins;
  bt.classList.remove('secoue'); void bt.offsetWidth; bt.classList.add('secoue');
  message(plus ? 'Zoom au plus près : le mois' : 'Toute la frise est affichée');
}
// Aujourd’hui et Ce jour restent, même sans les boutons + et −
function appliquerBoutonsZoom() { document.body.classList.toggle('sans-zoom', !!reglages.sansBoutonsZoom); }
appliquerBoutonsZoom();
// Noms sous les icônes du haut : pendant les 5 premières ouvertures, puis les icônes seules (réglable)
reglages.ouvertures = (reglages.ouvertures || 0) + 1;
sauvegarder();
function appliquerLibelles() {
  const oui = reglages.libelles === 'oui' || (reglages.libelles !== 'non' && reglages.ouvertures <= 5);
  if (document.body.classList.contains('libelles') === oui) return;
  document.body.classList.toggle('libelles', oui);
  appliquerSens();
}
appliquerLibelles();
// Le résumé de l'époque au centre de l'écran, sans avoir à connaître l'appui long sur une date
document.getElementById('bt-epoque').onclick = () => {
  // La tranche (décennie, siècle…) qui contient le milieu de l'écran
  const an = anA(centreAxe());
  const g = graduations().find((o) => o.t <= an && an < o.t + o.p);
  ouvrirPeriode(g ? g.x : centreAxe());
};
/* ---------- Ce jour : les fiches dont la date de début ou de fin tombe le même jour et le même mois ---------- */

const MOIS_NOMS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
// « 6 décembre 1877 », « 1er janvier 1921 » → [jour, mois 0-11] ; rien pour une date sans jour
function jourMois(texte) {
  const m = /^(\d{1,2})(?:er)?\s+([a-zéû]+)/i.exec(String(texte || '').trim());
  if (!m) return null;
  const mo = MOIS_NOMS.indexOf(m[2].toLowerCase());
  return mo < 0 ? null : [+m[1], mo];
}
function majNumeroJour() {
  const n = document.getElementById('cejour-num');
  if (n) n.textContent = new Date().getDate();
}
majNumeroJour();
document.addEventListener('visibilitychange', () => { if (!document.hidden) majNumeroJour(); });
function ouvrirCeJour(date) {
  const j = date.getDate(), mo = date.getMonth();
  const meme = (t) => { const d = jourMois(t); return d && d[0] === j && d[1] === mo; };
  const lignes = [];
  for (const f of donnees.fiches) {
    if (!FAM[f.f]) continue;
    if (meme(f.at)) lignes.push({ f, an: f.a, quoi: f.p ? 'naissance' : (f.b != null && f.b > f.a && !f.ec ? 'début' : '') });
    if (!f.ec && f.b != null && meme(f.bt) && !(meme(f.at) && Math.floor(f.b) === Math.floor(f.a))) lignes.push({ f, an: f.b, quoi: f.p ? 'mort' : 'fin' });
  }
  lignes.sort((x, y) => x.an - y.an);
  const veille = new Date(date); veille.setDate(j - 1);
  const lendemain = new Date(date); lendemain.setDate(j + 1);
  const ABR = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'];
  const court = (d) => d.getDate() + (d.getDate() === 1 ? 'er' : '') + ' ' + ABR[d.getMonth()];
  const auj = new Date(), estAuj = j === auj.getDate() && mo === auj.getMonth();
  ouvrirFeuille('cejour', '<div class="periode">' +
    '<h2>' + j + (j === 1 ? 'er' : '') + ' ' + MOIS_NOMS[mo] + '</h2>' +
    '<p class="per-sous">' + (estAuj ? 'Ce jour-là dans l’histoire · ' : '') + (lignes.length ? lignes.length + (lignes.length > 1 ? ' fiches' : ' fiche') : 'Aucune fiche') + '</p>' +
    (lignes.length ? '<div class="per-liste">' + lignes.map((l) => '<button class="per-ligne" data-va="' + l.f.id + '">' +
      '<span class="per-an">' + formatAn(l.an) + '</span><span class="pastille" style="background:' + FAM[l.f.f].couleur + '"></span>' +
      '<span class="per-nom">' + echapper(l.f.n) + '</span>' + (l.quoi ? '<span class="per-info">' + l.quoi + '</span>' : '') + '</button>').join('') + '</div>' : '') +
    '<div class="cj-nav"><button id="cj-avant">‹ ' + court(veille) + '</button><button id="cj-apres">' + court(lendemain) + ' ›</button></div>' +
    (lignes.length > 1 ? '<div class="actions"><button class="bouton plein" id="cj-tout">Les voir une à une</button></div>' : '') + '</div>');
  contenu.querySelectorAll('[data-va]').forEach((b) => { b.onclick = () => allerAFiche(b.dataset.va); });
  document.getElementById('cj-avant').onclick = () => ouvrirCeJour(veille);
  document.getElementById('cj-apres').onclick = () => ouvrirCeJour(lendemain);
  const tout = document.getElementById('cj-tout');
  if (tout) tout.onclick = () => {
    const ids = [...new Set(lignes.map((l) => l.f.id))];
    serie = { ids, i: 0 };
    allerAFiche(ids[0]);
  };
}
document.getElementById('bt-cejour').onclick = () => ouvrirCeJour(new Date());
btAujourdhui.onclick = () => zoomerAnime(centreAxe(), 1, vue.s, ANNEE_EN_COURS - vue.s * 0.3);

/* ---------- Revenir : après un grand saut, une flèche ramène à la vue d'avant pendant quelques secondes ---------- */

const DUREE_REVENIR = 12000;
function proposerRetour(av) {
  if (!av) return;
  retourVue = av;
  btRevenir.hidden = false;
  clearTimeout(attenteRevenir);
  attenteRevenir = setTimeout(cacherRevenir, DUREE_REVENIR);
}
function cacherRevenir() { clearTimeout(attenteRevenir); retourVue = null; btRevenir.hidden = true; }
// Un saut compte quand on change franchement d'époque ou d'échelle ; les petits zooms et glissements n'en sont pas
function noterSaut(c1, s1) {
  if (modeLiens) return;
  const loin = Math.abs(c1 - vue.c) > vue.s * 0.75 || Math.abs(Math.log(s1 / vue.s)) > Math.log(3);
  if (loin) proposerRetour({ c: vue.c, s: vue.s, oy: vue.oy });
}
btRevenir.onclick = () => {
  const av = retourVue;
  if (!av) return;
  cacherRevenir();
  allerVers(av.c, av.s, () => { vue.oy = av.oy; borner(); demanderDessin(); }, true);
};

/* ---------- Guide des gestes, à la première ouverture ---------- */

const ETAPES_GUIDE = [
  ['deplacer', 'Se déplacer', 'Glissez la frise le long des années pour changer d’époque, et en travers pour passer d’une famille à l’autre.', 'Pincez ou touchez deux fois pour zoomer. Les boutons + et − font la même chose.'],
  ['cible', 'Les noms', 'Un appui sur un nom ouvre sa fiche. Un appui long zoome sur sa période.', 'Touchez une date sur la bande des années pour zoomer sur ce moment.'],
  ['couches', 'Les familles', 'Chaque couleur est une famille : Arts, Sciences, Conflits… À gauche, touchez une couleur pour ne voir qu’elle ; touchez-la encore pour tout revoir.', 'Au-dessus des années, « Vies et périodes » range les personnes. Tirez sa poignée vers le haut pour lire leurs noms.'],
  ['retour', 'Revenir', 'La flèche en haut d’une fiche ramène à la fiche d’avant. Le bouton Retour du téléphone fait la même chose.', 'Après un grand saut, une flèche à droite ramène à la vue d’avant. Quand vous êtes loin, la flèche vers un trait ramène à aujourd’hui. Ce guide reste dans les réglages.'],
];
function ouvrirGuide(etape) {
  reglages.guideVu = true; sauvegarder();
  const [icone, titre, l1, l2] = ETAPES_GUIDE[etape];
  const derniere = etape === ETAPES_GUIDE.length - 1;
  ouvrirFeuille('guide',
    '<p class="compteur">' + (etape + 1) + ' / ' + ETAPES_GUIDE.length + '</p>' +
    '<p class="titre-feuille" data-i="' + icone + '">' + titre + '</p>' +
    '<p class="texte">' + l1 + '</p><p class="texte">' + l2 + '</p>' +
    '<div class="actions"><button class="bouton plein" id="g-suite">' + (derniere ? 'Commencer' : 'Suivant') + '</button>' +
    (derniere ? '' : '<button class="bouton discret" id="g-passer">Passer</button>') + '</div>');
  document.getElementById('g-suite').onclick = () => (derniere ? fermerFeuille() : ouvrirGuide(etape + 1));
  if (!derniere) document.getElementById('g-passer').onclick = fermerFeuille;
}

/* ---------- Aide : toutes les fonctions, rangées comme les réglages ---------- */

const RUBRIQUES_AIDE = [
  ['deplacer', 'Se déplacer', 'Glisser, zoomer, revenir à aujourd’hui', [
    'Glissez le long des années pour changer d’époque, et en travers pour passer d’une famille à l’autre. La frise continue un peu sur son élan.',
    'Pincez ou touchez deux fois pour zoomer, du mois jusqu’à 100 000 ans. Les boutons + et − font la même chose ; au bout du zoom, ils pâlissent.',
    'Touchez une date sur la bande des années pour zoomer sur ce moment. La flèche vers un trait, à côté de + et −, ramène à aujourd’hui. Le petit calendrier qui porte le numéro du jour montre ce qui s’est passé un jour comme aujourd’hui.',
    'Un bord qui s’éclaire veut dire qu’on ne peut pas aller plus loin.']],
  ['cible', 'Les noms et les fiches', 'Un appui, appui long', [
    'Un appui sur un nom ouvre sa fiche. Quand on la ferme, le nom reste souligné : ses fiches liées restent nettes, le reste pâlit, et un fil les relie. Un appui long zoome sur sa période.',
    'La fiche montre les dates, le texte, la source, les liens et qui vivait au même moment. « Voir son époque » referme la fiche et place la frise sur elle.',
    'Toucher un lien fait voyager la frise jusqu’à la fiche liée. Un appui arrête le trajet.',
    'Le bouton Retour du téléphone, ou la flèche en haut de la fiche, ramène à la fiche d’avant.',
    'Une fiche ou un panneau qui monte du bas a trois hauteurs : tirez sa poignée vers le haut pour l’agrandir, vers le bas pour ne garder que son titre et retrouver la frise. Touchez le titre pour la faire remonter ; tirez encore vers le bas pour la fermer.']],
  ['horloge', 'Se repérer dans le temps', 'Bande des années, période affichée, résumé', [
    'Sous les années, la bande du temps nomme la décennie, le siècle ou le millénaire.',
    'En bas à gauche, la période affichée reste écrite. Touchez-la pour voir sa place dans le temps entier et choisir une autre époque.',
    'Le sablier, à droite de « Vies et périodes », ouvre le résumé de l’époque affichée : les grands événements, les longues périodes en cours et les personnes qui vivaient alors. Un appui long sur une date fait la même chose pour ce moment-là.']],
  ['personnes', 'Le ruban des vies', 'Personnes et longues périodes en bas de la frise', [
    'Téléphone droit ou couché, les personnes et ce qui dure un an ou plus (empires, courants, guerres, procès) sont rangés en traits fins dans un ruban en bas de la frise : les périodes par famille, puis les vies par date de naissance. Au-dessus, seulement des points.',
    'Tirez la poignée du ruban : il se cale sur trois hauteurs, poignée seule, traits fins ou noms. Un appui passe des traits aux noms.',
    'Toucher un événement allume les vies qui le traversent.',
    'Les entreprises, journaux, BD, groupes et modèles de voitures restent dans leur famille. Réglages › Frise pour retirer le ruban.']],
  ['couches', 'Les familles', 'Rail de gauche, filtres, épingles', [
    'À gauche, le rail aux couleurs des familles montre où vous êtes. Touchez une couleur pour n’afficher que cette famille, et la frise se place sur sa période ; touchez-la encore pour retrouver ce que vous aviez avant.',
    'L’icône Familles montre une ligne par famille : la case l’affiche ou la masque, la flèche déplie ses sous-catégories. Un rond met un thème en avant : le reste pâlit.',
    'L’épingle garde une famille, une sous-catégorie ou un thème en bas, au-dessus des vies, quoi qu’on fasse défiler, trois au plus. Elle se pose dans Familles, ou par appui long sur la couleur du rail ou le nom d’une famille. Touchez le nom d’une épingle pour ouvrir Familles ; appui long pour la retirer.',
    'Quand des familles sont cachées, une pastille en haut le rappelle (« Arts seulement ») : la toucher réaffiche tout.',
    'Le rail et les épingles ne servent qu’avec le temps en bas et les familles séparées.']],
  ['lien', 'Thèmes et liens', 'Ce qui traverse les familles', [
    'Un thème (Guerre et paix, Santé, Procès et accusés…) met en avant ses fiches dans toutes les familles ; le reste pâlit sans disparaître, et la frise se place sur sa période. La pastille en haut de l’écran retire le thème.',
    'Les liens relient une personne à ses œuvres, son courant ou ses inventions. Ils sont dans « Liens » de la fiche ; « Ajouter un lien » crée les vôtres.',
    'Après avoir fermé une fiche qui a des liens, une pastille ronde apparaît juste après son nom : la toucher montre ses liens sur la frise.',
    '« Voir sur la frise », dans les liens, ne montre plus que la fiche et ses fiches liées, rapprochées. Le bouton lecture les parcourt une à une ; la croix revient à la frise entière.',
    'Le courant d’une personne choisie s’affiche en bande pâle derrière la frise.']],
  ['loupe', 'Rechercher', 'Trouver une fiche et passer à la suivante', [
    'La loupe cherche dans les noms. Une fiche ouverte depuis la recherche affiche « ‹ 2 / 12 › » : les flèches, ou un glissement sur la fiche, passent au résultat suivant.']],
  ['chapeau', 'Apprendre', 'Révisions et jeu', [
    'Dans une fiche, « À revoir » la fait revenir dans Apprendre à intervalles de plus en plus longs ; après 5 réussites de suite, elle devient connue.',
    '« Je connais » la marque connue ; les fiches connues pâlissent sur la frise (Réglages › Noms pour l’enlever).',
    '« Place-la sur la frise » cache une fiche : glissez la frise pour mettre le repère sur sa date. Série de 5.']],
  ['plus', 'Mes fiches', 'Ajouter, modifier, sauvegarder', [
    'L’icône Ajouter crée une fiche ; « Modifier » dans une fiche la change. « Image » ajoute une photo, gardée dans le téléphone.',
    'Vos fiches restent dans ce téléphone, rien n’est envoyé. Réglages › Mes fiches › « Exporter » crée une sauvegarde à garder de côté ; « Importer » la remet.',
    'Les fiches du catalogue arrivent avec les mises à jour sans toucher aux vôtres. « Actualiser l’application », en bas des réglages, charge la dernière version.']],
  ['curseurs', 'Les réglages', 'Ce que change chaque section', [
    'Écran : clair ou sombre, sens de la frise, années en haut ou en bas, noms sous les icônes, taille du texte, et le confort de lecture (espacement des lignes, couleurs pour daltoniens, fort contraste, gaucher, moins d’animations). Frise : familles séparées ou mêlées, fond, époques, noms des familles, ruban. Noms : combien de noms, leur style, années, âge, drapeaux, pictogrammes.',
    'Gestes : élan, appui long, boutons + et −. Ma vie : votre année de naissance ajoute une bande de votre vie et votre âge dans les fiches.',
    '« Remettre l’affichage par défaut » revient aux réglages du premier jour, pensés pour découvrir l’appli, sans toucher à vos fiches.']],
];
let aideOuverte = '';
function ouvrirAide() {
  ouvrirFeuille('aide',
    '<p class="titre-feuille" data-i="info">Aide</p><div class="reglages">' +
    RUBRIQUES_AIDE.map(([id, titre, resume, textes]) =>
      '<details class="groupe" name="aide" data-g="' + id + '"' + (aideOuverte === id ? ' open' : '') + '>' +
      '<summary><span class="g-titre" data-i="' + id + '">' + titre + '</span><span class="g-resume">' + resume + '</span></summary>' +
      '<div class="g-corps">' + textes.map((t) => '<p class="aide" style="margin:0">' + t + '</p>').join('') + '</div></details>').join('') +
    '<div class="ligne pied"><button class="bouton discret" id="aide-retour">Retour aux réglages</button></div></div>');
  contenu.querySelectorAll('details.groupe').forEach((d) => {
    d.ontoggle = () => {
      if (d.open) {
        aideOuverte = d.dataset.g;
        contenu.querySelectorAll('details.groupe[open]').forEach((x) => { if (x !== d) x.open = false; });
        requestAnimationFrame(() => d.scrollIntoView({ block: 'nearest', behavior: 'smooth' }));
      } else if (aideOuverte === d.dataset.g) aideOuverte = '';
    };
  });
  document.getElementById('aide-retour').onclick = ouvrirReglages;
}

/* ---------- Démarrage ---------- */

let redimPrevu = false;
function redimensionnerBientot() {
  if (redimPrevu) return;
  redimPrevu = true;
  requestAnimationFrame(() => { redimPrevu = false; redimensionner(); });
}
window.addEventListener('resize', redimensionnerBientot);
window.addEventListener('orientationchange', () => setTimeout(redimensionner, 300));
window.addEventListener('pageshow', redimensionnerBientot);
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') redimensionnerBientot(); });
if (window.visualViewport) window.visualViewport.addEventListener('resize', redimensionnerBientot);
if (window.ResizeObserver) { const ro = new ResizeObserver(redimensionnerBientot); ro.observe(toile); ro.observe(iconesEl); }
window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => { appliquerTheme(); lireCouleurs(); demanderDessin(); });
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') { donnees.vue = { c: vue.c, s: vue.s, oy: vue.oy }; try { ecrire(); } catch (err) { /* rien */ } } });
redimensionner();
if (!localStorage.getItem(CLE)) sauvegarder();
// L'appli installée au tout début était bloquée à l'horizontale : on demande au téléphone de la libérer
try { if (screen.orientation && screen.orientation.lock) screen.orientation.lock('any').catch(() => {}); } catch (err) { /* rien */ }

// Compare l'appli d'avant et d'après « Actualiser » pour dire ce qui a vraiment changé
function bilanMiseAJour() {
  let avant = null;
  try { avant = JSON.parse(sessionStorage.getItem('frise-avant') || 'null'); sessionStorage.removeItem('frise-avant'); } catch (err) { /* rien */ }
  const court = (v) => String(v).split(' ')[0];
  if (!avant) return 'Version ' + court(VERSION_APPLI);
  const cat = typeof CATALOGUE === 'undefined' ? '' : CATALOGUE.version;
  if (avant.v === VERSION_APPLI && avant.cat === cat) return 'Déjà à jour : version ' + court(VERSION_APPLI);
  const ecart = nbFichesCatalogue() - avant.nb;
  const fiches = ecart > 0 ? ecart + (ecart > 1 ? ' fiches ajoutées' : ' fiche ajoutée')
    : ecart < 0 ? -ecart + (ecart < -1 ? ' fiches retirées' : ' fiche retirée')
    : avant.cat !== cat ? 'fiches corrigées' : '';
  return 'Mise à jour : ' + court(avant.v) + ' → ' + court(VERSION_APPLI) + (fiches ? ' · ' + fiches : '');
}

// Après « Actualiser l'application », on revient sur les réglages
let rouvrirReglages = false;
try {
  if (sessionStorage.getItem('frise-rouvrir') === 'reglages') {
    sessionStorage.removeItem('frise-rouvrir');
    rouvrirReglages = true;
    ouvrirReglages();
    message(bilanMiseAJour());
  }
} catch (err) { /* rien */ }
if (!rouvrirReglages && !reglages.guideVu) setTimeout(() => { if (!feuilleType) ouvrirGuide(0); }, 700);

if ('serviceWorker' in navigator && location.protocol === 'https:') {
  navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }).catch(() => {});
}
